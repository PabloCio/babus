# 🔬 Revue Technique — Babbus

> ⚠️ **Cadrage branche** — Cette revue a été rédigée sur la lignée **`main`**. Sur la branche
> d'intégration `dev/integration-scaffold` (socle = scaffold), plusieurs findings sont **déjà
> résolus** (recherche `websearch_to_tsquery`, upload UUID + path traversal, XSS Markdown,
> ajout de favoris via dossiers) — détail dans [INTEGRATION_SCAFFOLD.md](../archives/integration-scaffold.md) §4.
> Une recalibration complète de cette revue sur le code scaffold reste à faire.

> Audit de l'existant (code + infra + doc) au **8 juin 2026**, réalisé par lecture directe du code.
> Complète le [PRD](../produit/prd.md).
> Objectif : état des lieux honnête, forces, dette technique et priorités avant le Forum Public (Juin 2026).

**Verdict en une ligne :** POC **sain, lisible et bien structuré** pour son niveau d'ambition,
avec quelques **écarts doc ↔ code** et **2 points de sécurité bloquants** à traiter avant tout
déploiement public.

---

## 1. Stack & solutions retenues

| Couche | Technologie | Version | Appréciation |
|---|---|---|---|
| Frontend | Vue.js 3 (Composition API) + Vite | `^3.4` / `^5.2` | ✅ Adapté, moderne, build rapide |
| Styling | TailwindCSS (+ CSS scoped ponctuel) | `^3.4` | ✅ Cohérent ; beaucoup de styles inline/`<style>` à harmoniser |
| Routing | Vue Router 4 | `^4.3` | ✅ Standard, gardes d'auth propres |
| Rendu Markdown | `marked` | `^12.0` | ⚠️ **Sans sanitizer** → risque XSS (cf. §4) |
| Backend | FastAPI (Python 3.11) | `0.135` | ✅ Excellent choix : async, Swagger auto, Pydantic |
| ORM | SQLAlchemy 2.x | `2.0.49` | ✅ Standard ; mais SQL brut utilisé par endroits |
| Validation | Pydantic v2 | (via FastAPI) | 🟡 Sous-exploité (pas d'`EmailStr`, pas de contraintes) |
| Auth | python-jose (JWT) + bcrypt | `3.5` / `5.0` | ✅ Standard industrie |
| BDD | PostgreSQL 16 + FTS natif (`tsvector`) | `16-alpine` | ✅ Très bon choix pour le volume cible |
| Stockage fichiers | Volume Docker + `StaticFiles` | — | ✅ Suffisant POC ; Nginx en prod prévu |
| Infra | Docker Compose | V2 | ✅ Un seul `up` lance tout |

**Solutions globalement bien dimensionnées** : pas de sur-ingénierie (ni Elastic, ni K8s, ni S3),
ce qui est cohérent avec un POC à faible volume et un rythme de 8 h/mois.

---

## 2. Architecture du code

### Backend — `app/backend/`
Découpage **clair et idiomatique** FastAPI :

```
main.py            → app, CORS, StaticFiles, lifespan (create_all + schéma + seed)
app/database.py    → engine + SessionLocal + Base + get_db
app/dependencies.py→ JWT : get_current_user (souple) / require_current_user (strict)
app/models.py      → Fiche · User · Favori
app/schemas.py     → Pydantic I/O
app/routers/       → auth · fiches · favoris · search · stats
```

**Points forts :**
- Séparation routers / modèles / schémas / dépendances nette.
- Deux niveaux d'auth bien pensés (`get_` vs `require_`), `auto_error=False` pour les routes mixtes.
- `sub` JWT encodé en `str` (conforme RFC 7519) — détail souvent raté.
- Seed idempotent depuis `/uploads` avec manifeste `seed.json` optionnel et inférence de tags par préfixe.
- Index GIN sur `search_vector` et `tags` (documentés dans l'archi).

### Frontend — `app/frontend/src/`
Architecture Vue **propre** : `views/` (8 pages), `components/` (5), `composables/` (4, pattern
singleton module-level pour `useAuth`/`useSidebar`), `utils/apiFetch.js` (injection auto du Bearer +
auto-logout sur 401). Bonne UX : SearchModal Ctrl+K, toasts, gardes de nav, restauration de session.

---

## 3. Ce qui est bien fait (forces à conserver)

1. **Lisibilité** : code commenté avec justesse (uniquement le non-évident), nommage clair, FR cohérent.
2. **DX irréprochable** : `docker compose up` unique, hot-reload back & front via bind-mounts.
3. **Recherche FTS native** bien intégrée (dictionnaire `french`, AND entre termes, filtre tags `&&`).
4. **Auth JWT** complète et correcte (hash bcrypt, expiration, restauration de session, gardes).
5. **`apiFetch` centralisé** : un seul point pour le token et la gestion du 401.
6. **Documentation déjà riche** (Vision, Archi, API, Onboarding, Charte, Scrum) — rare à ce stade.

---

## 4. Findings — dette technique & sécurité

Sévérité : 🔴 bloquant (avant prod) · 🟠 important · 🟡 moyen · 🔵 mineur.

| # | Sév. | Finding | Emplacement | Recommandation |
|---|:---:|---|---|---|
| T-01 | 🔴 | **XSS stocké** : Markdown rendu via `marked` + `v-html` **sans assainissement**. Une fiche `.md` malveillante (`<img onerror>`, `<script>`) s'exécute chez le lecteur. | [Fiche.vue:106](https://github.com/PabloCio/babus/blob/main/app/frontend/src/views/Fiche.vue) · [CreateFiche.vue:150](https://github.com/PabloCio/babus/blob/main/app/frontend/src/views/CreateFiche.vue) | Sanitizer (DOMPurify) sur la sortie de `marked`, ou `marked` + allowlist. |
| T-02 | 🔴 | **Secret commité** : `SECRET_KEY` JWT en clair dans le dépôt. | [compose.yaml:28](https://github.com/PabloCio/babus/blob/main/app/compose.yaml) | `.env` non commité dès le `compose.prod`, rotation du secret. |
| T-03 | 🟠 | **Recherche fragile** : `to_tsquery('french', q)` avec entrée brute (split espaces + `&`). Caractères `: ! & \| ( )` → **erreur 500**. Accents/casse non robustes (US-013). | [search.py:23-24](https://github.com/PabloCio/babus/blob/main/app/backend/app/routers/search.py) | `websearch_to_tsquery` (ou `plainto_tsquery`) + `unaccent`. |
| T-04 | 🟠 | **Pas d'attribution auteur** : `Fiche` n'a pas de `user_id`. Conséquence : US-032 marquée *Done* mais inexistante ; pas de « Mes fiches », pas d'ownership. | [models.py:11-23](https://github.com/PabloCio/babus/blob/main/app/backend/app/models.py) | Ajouter FK `user_id` + relation + filtres. |
| T-05 | 🟠 | **Édition sans contrôle de propriété** : tout utilisateur connecté peut modifier **n'importe quelle** fiche. | [fiches.py:80-125](https://github.com/PabloCio/babus/blob/main/app/backend/app/routers/fiches.py) | Vérifier `fiche.user_id == current_user.id` (dépend de T-04). |
| T-06 | 🟠 | **Ajout de favoris non branché** : `POST /favoris/{id}` existe mais **aucun appel front** → favoris non remplissables. | [favoris.py:38](https://github.com/PabloCio/babus/blob/main/app/backend/app/routers/favoris.py) (back OK) · absent du front | Bouton ❤️ sur [Fiche.vue](https://github.com/PabloCio/babus/blob/main/app/frontend/src/views/Fiche.vue) / [FicheCard.vue](https://github.com/PabloCio/babus/blob/main/app/frontend/src/components/FicheCard.vue). |
| T-07 | 🟠 | **Upload front avale les erreurs** : `await apiFetch(...)` sans vérifier `res.ok` → message « succès » même en cas d'échec. | [Upload.vue:153-156](https://github.com/PabloCio/babus/blob/main/app/frontend/src/views/Upload.vue) | Tester `res.ok`, afficher l'erreur (toast déjà dispo). |
| T-08 | 🟡 | **Pas de suppression de fiche** : CRUD incomplet, fichiers orphelins s'accumulent. | [fiches.py](https://github.com/PabloCio/babus/blob/main/app/backend/app/routers/fiches.py) | Endpoint `DELETE` + suppression fichier disque. |
| T-09 | 🟡 | **Migrations artisanales** : `create_all` + `ALTER TABLE … IF NOT EXISTS` au boot ; `search_vector` mis à jour en Python à 2 endroits alors que le modèle dit « par trigger ». | [main.py:66-78,170](https://github.com/PabloCio/babus/blob/main/app/backend/main.py) · [fiches.py:70-74](https://github.com/PabloCio/babus/blob/main/app/backend/app/routers/fiches.py) | Alembic + colonne `GENERATED` (ou trigger) pour le tsvector. |
| T-10 | 🟡 | **Validation d'entrée faible** : `email: str` (pas `EmailStr`), pas de longueur min mot de passe, upload validé par **extension** seulement (pas de MIME ni de taille max). | [schemas.py:30-40](https://github.com/PabloCio/babus/blob/main/app/backend/app/schemas.py) · [fiches.py:42-44](https://github.com/PabloCio/babus/blob/main/app/backend/app/routers/fiches.py) | `EmailStr`, contraintes Pydantic, limite taille + vérif type réel. |
| T-11 | 🟡 | **CORS `allow_origins=["*"]`** — acceptable en dev, à restreindre en prod. | [main.py:195-200](https://github.com/PabloCio/babus/blob/main/app/backend/main.py) | Liste blanche d'origines en prod. |
| T-12 | 🟡 | **JWT en `localStorage`** : accessible au JS → exploitable combiné à T-01. Pas de révocation possible (stateless). | [useAuth.js:15](https://github.com/PabloCio/babus/blob/main/app/frontend/src/composables/useAuth.js) | Acceptable POC ; envisager cookie `HttpOnly` en V1. |
| T-13 | 🔵 | **`PREDEFINED_TAGS` dupliqué 3×** (et divergent du mapping de seed). | [Upload.vue](https://github.com/PabloCio/babus/blob/main/app/frontend/src/views/Upload.vue) · [Search.vue](https://github.com/PabloCio/babus/blob/main/app/frontend/src/views/Search.vue) · [CreateFiche.vue](https://github.com/PabloCio/babus/blob/main/app/frontend/src/views/CreateFiche.vue) | Constante partagée unique. |
| T-14 | 🔵 | **Aucun test** (ni pytest, ni vitest) ni CI. | — | Tests d'API critiques + CI minimale. |
| T-15 | 🔵 | **Pas de pagination** : `GET /fiches` renvoie tout. | [fiches.py:20-22](https://github.com/PabloCio/babus/blob/main/app/backend/app/routers/fiches.py) | `limit`/`offset` quand le volume grandira. |
| T-16 | 🔵 | **`Infra/` vide** alors que le README annonce des scripts ; **dossier `init/` parasite** (ne contient qu'un `uploads/` vide). | [Infra/](https://github.com/PabloCio/babus/tree/main/app) · `init/` | Remplir `Infra/` ou ajuster la doc ; supprimer `init/`. |

---

## 5. Recommandations priorisées

### 🚦 Avant le Forum Public (Juin 2026) — bloquants & cœur
1. **T-01** Sanitizer le Markdown (DOMPurify) — *sécurité, non négociable*.
2. **T-02** Sortir `SECRET_KEY` du dépôt (`.env` + compose.prod).
3. **T-03** Recherche robuste (`websearch_to_tsquery` + `unaccent`).
4. **T-04 → T-05** Attribution auteur + contrôle de propriété sur édition/suppression.
5. **T-06** Brancher l'ajout de favoris (bouclage de la feature).
6. **T-07** Corriger le faux « succès » d'upload.
7. **Infra** Déploiement Proxmox : `compose.prod.yaml`, Nginx, HTTPS (US-020→025).

### 🛠️ Court terme (V1 — 2027)
- **T-08** Suppression de fiche · **T-09** Alembic + tsvector généré · **T-10** validations Pydantic.
- **T-14** Premiers tests d'API + CI · **T-15** pagination/tri.
- **T-11** CORS restreint en prod.

### 🧹 Hygiène (quand l'occasion se présente)
- **T-13** Constante de tags partagée · **T-16** nettoyer `init/`, remplir/aligner `Infra/`.
- Réaligner **backlog ↔ code** : marquer l'éditeur Markdown comme livré, corriger le statut d'US-032,
  d'US-034/035 (favoris partiels).

---

## 6. Synthèse

| Axe | Note | Commentaire |
|---|:---:|---|
| Structure & lisibilité | 🟢 Très bon | Découpage clair, code commenté avec justesse |
| Choix techniques | 🟢 Très bon | Stack bien dimensionnée, zéro sur-ingénierie |
| Fonctionnel livré | 🟡 Bon | Solide, mais favoris/ownership incomplets |
| Sécurité | 🟠 À renforcer | XSS (T-01) et secret commité (T-02) bloquants |
| Robustesse / qualité | 🟠 À renforcer | Pas de tests, validations faibles, recherche fragile |
| Cohérence doc ↔ code | 🟡 À réaligner | Quelques écarts de statut au backlog |
| Déployabilité | 🟡 En cours | Dev nickel ; prod (Proxmox/Nginx) à construire |

> **En résumé** : une base **propre et bien pensée** pour un POC. Trois chantiers ouvrent la voie au
> Forum Public : **sécuriser** (T-01/T-02), **boucler les fonctionnalités cœur** (favoris + ownership),
> et **déployer** (Proxmox). Le reste relève d'une montée en qualité progressive en V1.

---

*Revue maintenue par Pablo. À actualiser après chaque sprint de remédiation.*
