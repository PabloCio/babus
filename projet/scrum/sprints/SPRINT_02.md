# 🚀 Sprint 2 — Déploiement & Finitions (14 Avril → Juin 2026)

**Statut :** 🔜 À venir  
**Début :** 14 Avril 2026  
**Fin / Review :** Forum Public — Juin 2026 *(date exacte à confirmer avec l'équipe)*  
**Objectif :** Déployer Babbus sur une infrastructure réelle (Proxmox) et finaliser l'expérience utilisateur pour la présentation publique.

---

## 🎯 Sprint Goal

> *"À la fin de ce sprint, Babbus est accessible en ligne depuis n'importe quel navigateur via une URL propre. L'expérience utilisateur est complète (mobile, 404, recherche robuste). On peut faire une démo live depuis l'URL de production devant un jury élargi lors du Forum Public de Juin 2026."*

---

## 📋 Sprint Backlog

### 🔴 Must Have — Bloquants pour le Forum Public

| ID | User Story | Responsable | Points | Statut |
|---|---|---|---|---|
| US-020 | En tant qu'admin infra, je veux une VM Proxmox provisionnée afin d'héberger l'application | Adil | 5 | 🔜 To Do |
| US-021 | En tant qu'admin infra, je veux un Nginx en reverse proxy afin d'exposer le site sur le port 80 avec des URLs propres | Adil | 3 | 🔜 To Do |
| US-022 | En tant que dev, je veux un fichier `compose.prod.yaml` séparé du dev afin de déployer sans bind-mounts | Adil / Pablo | 3 | 🔜 To Do |
| US-023 | En tant que dev, je veux que les secrets (BDD, etc.) soient dans un `.env` afin de ne pas les commiter | Adil | 2 | 🔜 To Do |
| US-013 | En tant qu'utilisateur, je veux que la recherche soit robuste (accents, casse) afin d'obtenir des résultats pertinents | Pablo | 3 | ✅ **Done** (14/06) — accents/casse/substring/synonymes/domaines, voir [BILAN](SPRINT_02_BILAN_DEMO.md) |
| US-016 | En tant qu'utilisateur, je veux une page 404 personnalisée afin d'avoir une expérience cohérente | Jeremy | 1 | 🔜 To Do |

### 🟡 Should Have — Importants pour la qualité de la présentation

| ID | User Story | Responsable | Points | Statut |
|---|---|---|---|---|
| US-024 | En tant qu'admin, je veux un `LISEZMOI_DEPLOIEMENT.md` afin que toute l'équipe puisse déployer | Adil | 3 | 🔜 To Do |
| US-025 | En tant que dev, je veux un script de migration initiale de la BDD afin de déployer proprement | Pablo | 3 | 🔜 To Do |
| US-017 | En tant qu'utilisateur, je veux naviguer sur mobile (design responsive) afin d'accéder au site depuis mon téléphone | Jeremy | 3 | 🔜 To Do |

**Total Sprint :** ~26 points / Capacité estimée : 22-28 points (2 journées de ~8h)

---

## 📅 Planning des Journées de Travail

| Date (approx.) | Contenu | Participants |
|---|---|---|
| ~Fin Avril 2026 | Kickoff Sprint 2 — Setup Proxmox + compose.prod.yaml | Adil + Pablo |
| ~Mi-Mai 2026 | Dev — Nginx, .env, recherche robuste, 404, responsive | Jeremy + Pablo + Adil |
| ~Fin Mai 2026 | Répétition démo sur l'URL de production | Toute l'équipe |
| Juin 2026 | 🎯 **Forum Public — Jury élargi** | Toute l'équipe |

---

## ✅ Critères d'Acceptation — Sprint 2

Pour que le Sprint 2 soit **Done** :

- [ ] L'application est accessible en ligne via URL publique (ex: `babbus.epsi.local` ou IP fixe)
- [ ] Le site s'affiche correctement sur mobile (navbar responsive, pas de débordement)
- [ ] La recherche fonctionne avec les accents (ex: "réseau" trouve les fiches avec "réseau")
- [ ] La recherche est insensible à la casse (ex: "LINUX" trouve "linux")
- [ ] Une page 404 s'affiche pour toute URL inconnue
- [ ] Les secrets (.env) ne sont pas dans le repo
- [ ] Un fichier `LISEZMOI_DEPLOIEMENT.md` permet à n'importe quel membre de déployer
- [ ] Une démo live depuis la prod a été répétée au moins une fois

---

## 🏗️ Architecture Cible Sprint 2

```
Internet
    ↓
[VM Proxmox]
    ↓
Nginx (port 80/443)
    ↓ reverse proxy
Docker Compose (compose.prod.yaml)
    ├── PostgreSQL 16 (volume persistant)
    ├── FastAPI backend (port 8000, interne)
    └── Vue.js frontend (servi par Nginx ou port 5173)
```

**Différences prod vs dev :**
- Pas de bind-mounts (code copié dans l'image)
- Variables dans `.env` (pas en dur dans compose.yaml)
- Rebuild obligatoire pour déployer un changement
- Logs accessibles via `docker compose logs`

---

## 🔧 Tâches Techniques Détaillées

### US-013 — Robustesse de la recherche

**Problème :** Le moteur `tsvector/tsquery` PostgreSQL (French) est sensible aux accents et à la casse dans certains cas.

**Solution recommandée :** Activer l'extension `unaccent` PostgreSQL et l'utiliser dans la configuration du dictionnaire de recherche :

```sql
-- Activer l'extension
CREATE EXTENSION IF NOT EXISTS unaccent;

-- Créer un dictionnaire custom
CREATE TEXT SEARCH CONFIGURATION french_unaccent (COPY = french);
ALTER TEXT SEARCH CONFIGURATION french_unaccent
  ALTER MAPPING FOR hword, hword_part, word WITH unaccent, french_stem;
```

Et mettre à jour la colonne `search_vector` pour utiliser ce dictionnaire.

**Fichiers à modifier :**
- `app/backend/app/models.py` — trigger ou colonne generée
- `app/backend/app/routers/search.py` — requête `to_tsquery`

### US-016 — Page 404

**Solution :** Ajouter une route catch-all dans Vue Router + créer `NotFound.vue`.

**Fichiers à modifier :**
- `app/frontend/src/main.js` — `{ path: '/:pathMatch(.*)*', name: 'NotFound', component: NotFound }`
- `app/frontend/src/views/NotFound.vue` — composant 404 (simple, stylé selon la charte)

### US-017 — Responsive mobile

**Problème principal :** `Navbar.vue` n'a pas de menu hamburger pour mobile.

**Solution :** Ajouter un menu burger `md:hidden` avec toggle `v-if` dans `Navbar.vue`.

### US-022 — compose.prod.yaml

**À créer :** `Dev/compose.prod.yaml` (sans bind-mounts, avec build des images, variables via `.env`).

---

## 🎭 Scénario de Démo (Forum Public — Juin 2026)

> **Format estimé : 15-20 minutes** (démo + présentation projet + Q&A)

### Parcours à démontrer

1. **Introduction** (2min) — Rappel du projet, équipe, stack
2. **Architecture** (2min) — Montrer le schéma infra + Docker Compose prod sur Proxmox
3. **Démo live depuis l'URL de prod** (8min)
   - Upload d'une fiche depuis un mobile (responsive)
   - Recherche avec accents → résultats pertinents
   - Connexion, sauvegarde en favoris, page profil
   - Visualisation PDF et Markdown
4. **Gestion de projet** (3min) — Roadmap, vélocité Sprint 1 vs Sprint 2
5. **Vision** (2min) — V1 (2027), Forum Final (2028)

---

## ⚡ Daily (asynchrone)

Format habituel :
- **Ce que j'ai fait**
- **Ce que je vais faire**
- **Mes blocages**

---

## 📊 Suivi d'Avancement

### Burndown estimé

```
Points restants
26 |████████████████████████████  (Début Sprint)
20 |
15 |
10 |
 5 |
 0 |                              (Juin - Fin Sprint)
     Avril                        Juin
```

*(À mettre à jour à chaque journée de travail)*

---

## 🔜 Prévu pour Sprint 3 (Post Forum Juin — Été/Automne 2026)

En attente de confirmation avec l'équipe. Pistes :
- Documentation complète (onboarding, API, déploiement)
- Décision sur les branches Jérémy (features Icebox)
- Préparation architecture V1 (rôles, workflow de validation)

→ Voir [ROADMAP.md](../ROADMAP.md) pour le planning complet.

---

## 📝 Notes & Décisions du Sprint

*(À compléter au fil du sprint)*

| Date | Décision | Impact |
|---|---|---|
| 14/04/2026 | Ouverture Sprint 2 après présentation jury Sprint 1 | Focus infra + finitions |
| 14/06/2026 | `US-013` recherche : `unaccent` + `LIKE` (substring) retenu plutôt que dico `tsvector` french_unaccent | Plus simple + tolère la saisie partielle ; livré avec synonymes + filtres par domaine |
| 14/06/2026 | Ajout (hors backlog) : 6 domaines macro, données de démo vivantes, logo SVG | Démo Forum Public crédible et lisible — voir [BILAN_DEMO](SPRINT_02_BILAN_DEMO.md) |

---

## 🔁 Rétrospective Sprint 2

*(À compléter après le Forum Public de Juin 2026)*

### ✅ Ce qui a bien marché
-

### 🔧 Ce qui doit s'améliorer
-

### 💡 Actions pour le prochain sprint
-

---

*Sprint animé par Pablo (Scrum Master) — Ouvert le 14 Avril 2026*
