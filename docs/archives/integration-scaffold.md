# 🔀 Branche d'intégration `dev/integration-scaffold`

> Document de suivi de l'intégration contrôlée de la version la plus avancée du code.
> Branche **non destinée à un merge direct dans `main`** (voir §1). Rédigé le 8 juin 2026.

---

## 1. Contexte : deux bases de code parallèles

Le dépôt contenait **deux lignées git sans ancêtre commun** (`git merge-base` vide) :

| Lignée | Contenu | Particularités |
|---|---|---|
| **`main`** | POC officiel, le plus récent en date (14/04/2026) | Auth aboutie, seed auto depuis `/uploads`, `original_filename`, éditeur Markdown intégré (`/creer`), UI très soignée |
| **`dev/jerem/scaffold`** | POC parallèle plus **riche en features** (mars 2026) | Admin, likes, commentaires, vues, dossiers favoris + partage public, pagination, tri, fiches similaires, dark mode, page 404, page `/tags` |

Décision (validée) : **adopter `scaffold` comme socle** (« version la plus avancée ») sur
une branche d'intégration contrôlée, puis y appliquer des corrections — sans toucher à `main`.

> ⚠️ Les deux histoires étant non liées et les **modèles de données incompatibles**
> (favoris à plat côté main vs `favoris_dossiers` côté scaffold), un `git merge` classique
> est impraticable. La réconciliation avec `main` devra être **manuelle** (re-port ciblé).

## 2. Construction de la branche (traçabilité)

Branche créée par plomberie git pour **normaliser l'arborescence** (scaffold imbriquait tout
sous `init/`, ce qui créait un double niveau `init/init/…` sur le disque) :

```
# arbre = sous-dossier init/ de scaffold, promu à la racine, sans .claude
git read-tree origin/dev/jerem/scaffold:init   # (index temporaire)
git rm -r --cached -f .claude                   # retrait settings locaux
git commit-tree <tree> -p origin/dev/jerem/scaffold -m "…"
git branch dev/integration-scaffold <commit>
```

Résultat : projet à la racine (`Dev/`, `Docs/`, `Scrum/`, `README.md`) comme sur `main`.
`.context/` (workflow IA) et le `README.md` court de la racine ont été retirés.

> Note env : un dossier `init/` **possédé par `root`** subsiste sur le disque (résidu) ;
> il est sans impact (non suivi par git) mais ne peut être supprimé sans `sudo`.

## 3. Delta fonctionnel scaffold ↔ main

**Gagné** (présent sur cette branche, absent de main) : rôle admin + dashboard `/admin`,
likes, commentaires, compteur de vues, dossiers favoris **+ partage public par lien**,
pagination + tri (`?page&limit&sort`), fiches similaires, autocomplete tags / page `/tags`,
mode sombre, page 404, header `X-Total-Count`.

**Perdu vs main** (à re-porter — voir §5) : **seed auto depuis `/uploads`**,
**éditeur Markdown intégré** (`/creer`), auth historisée plus aboutie. *(`original_filename`
a été restauré, cf. §4.)*

## 4. Corrections fonctionnelles appliquées — Lot 1

Commit `fix(poc): corrections fonctionnelles — sécurité upload, recherche, XSS, boot`.

| # | Correctif | Fichier | Détail |
|---|---|---|---|
| 1 | **Boot sur base vierge** | [main.py](https://github.com/PabloCio/babus/blob/main/app/backend/main.py) | `create_all()` exécuté **avant** les `ALTER TABLE` (sinon crash au 1er démarrage : les tables n'existent pas encore) |
| 2 | **Recherche robuste** | [search.py](https://github.com/PabloCio/babus/blob/main/app/backend/app/routers/search.py) | `to_tsquery` → `websearch_to_tsquery` : plus de **500** sur `: ! & \| ( )`, gère casse/accents/syntaxe naturelle |
| 3 | **Upload sécurisé** | [fiches.py](https://github.com/PabloCio/babus/blob/main/app/backend/app/routers/fiches.py) | Nom de stockage **UUID** + `os.path.basename` : corrige l'**écrasement** de fiches (collision de noms) et neutralise le **path traversal** |
| 4 | **Nom d'origine** | [models.py](https://github.com/PabloCio/babus/blob/main/app/backend/app/models.py) · [schemas.py](https://github.com/PabloCio/babus/blob/main/app/backend/app/schemas.py) · [main.py](https://github.com/PabloCio/babus/blob/main/app/backend/main.py) | Restauration de `original_filename` (colonne + schéma + migration idempotente) → nom de téléchargement lisible |
| 5 | **Anti-XSS** | [Fiche.vue](https://github.com/PabloCio/babus/blob/main/app/frontend/src/views/Fiche.vue) · [package.json](https://github.com/PabloCio/babus/blob/main/app/frontend/package.json) | `DOMPurify.sanitize(marked(...))` sur le Markdown rendu (XSS stocké) + dépendance `dompurify` |

> ⚙️ **Action requise** : le front a une nouvelle dépendance → reconstruire l'image
> (`docker compose up --build`) ou `npm install` dans `app/frontend`.

## 5. Reste à faire (lots suivants)

**Fonctionnel / sécurité**
- Re-porter le **seed `/uploads`** depuis main (sinon plateforme vide à la démo).
- Re-porter l'**éditeur Markdown** (`/creer`) — et y appliquer le même DOMPurify.
- Décider de l'**auth sur l'upload** (aujourd'hui public) + validations (taille, MIME, mot de passe, `EmailStr`).
- Front : **gardes de navigation** (routes `/admin`, `/favoris`, `/profil`) + wrapper `apiFetch` (auto-logout 401).
- Sortir `SECRET_KEY` du défaut (via `.env`).

**Projet / doc**
- **Recalibrer** [00_PRD.md](../produit/prd.md) et [06_REVIEW_TECHNIQUE.md](../technique/revue-technique.md) sur le code de cette branche (ils décrivent la lignée `main`).
- Décider de la **stratégie de réconciliation** avec `main` (cette branche devient-elle la nouvelle référence ?).
- Mettre à jour le backlog Scrum (features réellement livrées ici).

---

*Maintenu sur la branche `dev/integration-scaffold`. Local uniquement à ce stade — non poussé.*
