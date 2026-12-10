# Application Babus

Plateforme EdTech permettant à une promotion d'uploader, rechercher, commenter et partager des fiches de cours (PDF, Markdown, TXT).

---

## Stack technique

| Couche | Technologie |
|--------|-------------|
| Backend | FastAPI (Python 3.11) + SQLAlchemy |
| Base de données | PostgreSQL 16 (full-text search `tsvector`, ARRAY pour les tags) |
| Frontend | Vue.js 3 (Composition API) + Vite + TailwindCSS |
| Auth | JWT (python-jose) + bcrypt (passlib) |
| Infra | Docker Compose (3 services : db, backend, frontend) |

---

## Architecture

```
app/
├── backend/
│   ├── app/
│   │   ├── routers/        # fiches, search, auth, favoris, comments, admin
│   │   ├── models.py       # SQLAlchemy ORM
│   │   ├── schemas.py      # Pydantic validation
│   │   ├── auth.py         # JWT + password hashing
│   │   └── database.py     # Engine SQLAlchemy
│   ├── migrations/         # versions du schéma (Alembic)
│   └── main.py             # FastAPI app, applique les migrations au démarrage
├── frontend/
│   └── src/
│       ├── views/          # Home, Search, Upload, Fiche, Favoris, Admin, Profile…
│       ├── components/     # FicheCard, Sidebar, Pagination, Toast
│       └── composables/    # useAuth, useToast, useSidebar
└── compose.yaml
```

---

## Lancer le projet

```bash
cd app
docker compose up --build
```

| Service | URL |
|---------|-----|
| Frontend | http://localhost:5173 |
| Backend API | http://localhost:8000 |
| Swagger docs | http://localhost:8000/docs |

---

## Migrations de la base

Le backend applique les migrations en attente à chaque démarrage. Après une modification de `app/models.py` (stack lancée, depuis `app/`) :

```bash
docker compose exec backend alembic revision --autogenerate -m "ajoute ..."
docker compose exec backend alembic check   # le modèle et la base concordent
```

Relire le fichier généré dans `backend/migrations/versions/` avant de le committer.

## Comptes de démo

En local, `compose.yaml` crée cinq comptes de démo avec le mot de passe `demo-local`, dont `admin@babus.fr` (admin). Ils n'existent que si `DEMO_PASSWORD` est défini : en production, laisser la variable vide.

---

## Endpoints API principaux

### Fiches
| Méthode | Route | Description |
|---------|-------|-------------|
| `GET` | `/fiches` | Liste paginée (params: page, limit, tag, type, sort) |
| `GET` | `/fiches/{id}` | Détail d'une fiche |
| `GET` | `/fiches/{id}/similar` | Fiches similaires par overlap de tags |
| `GET` | `/fiches/tags` | Tags existants avec compteurs |
| `POST` | `/fiches/upload` | Upload multipart (titre, description, tags, file) |
| `PATCH` | `/fiches/{id}` | Modifier une fiche *(admin)* |
| `DELETE` | `/fiches/{id}` | Supprimer une fiche *(admin)* |

### Recherche
| Méthode | Route | Description |
|---------|-------|-------------|
| `GET` | `/search?q=...` | Recherche full-text PostgreSQL (tsvector français) |

### Auth
| Méthode | Route | Description |
|---------|-------|-------------|
| `POST` | `/auth/register` | Inscription → JWT |
| `POST` | `/auth/login` | Connexion → JWT |
| `GET` | `/auth/me` | Profil utilisateur connecté |
| `PATCH` | `/auth/me` | Modifier username / mot de passe |

### Commentaires & Likes
| Méthode | Route | Description |
|---------|-------|-------------|
| `GET` | `/fiches/{id}/comments` | Liste des commentaires |
| `POST` | `/fiches/{id}/comments` | Ajouter un commentaire *(auth)* |
| `DELETE` | `/fiches/{id}/comments/{cid}` | Supprimer *(auteur ou admin)* |
| `GET` | `/fiches/{id}/like` | État du like *(auth)* |
| `POST` | `/fiches/{id}/like` | Toggle like/unlike *(auth)* |

### Favoris
| Méthode | Route | Description |
|---------|-------|-------------|
| `GET` | `/favoris/dossiers` | Mes dossiers *(auth)* |
| `POST` | `/favoris/dossiers` | Créer un dossier *(auth)* |
| `PATCH` | `/favoris/dossiers/{id}/visibility` | Toggle public/privé *(auth)* |
| `GET` | `/favoris/public/{token}` | Vue lecture seule d'un dossier partagé |

### Admin
| Méthode | Route | Description |
|---------|-------|-------------|
| `GET` | `/admin/stats` | Statistiques globales *(admin)* |

---

## Variables d'environnement

| Variable | Défaut | Description |
|----------|--------|-------------|
| `DATABASE_URL` | — | URL PostgreSQL |
| `UPLOADS_DIR` | `/uploads` | Dossier de stockage des fichiers |
| `APP_ENV` | vide (production) | `development` autorise la clé et les origines par défaut |
| `ALLOWED_ORIGINS` | `*` en développement | Origines CORS ; obligatoire en production, `*` refusé |
| `SECRET_KEY` | clé de test en développement | Signature des JWT ; en production, 32 caractères minimum |
| `DEMO_PASSWORD` | vide | Mot de passe des comptes de démo ; vide = aucun compte créé |

---

## Fonctionnalités

- **Upload** de fiches PDF, Markdown, TXT avec drag & drop et barre de progression XHR
- **Recherche full-text** en français (PostgreSQL `tsvector` + index GIN) avec debounce
- **Filtres** par type de fichier et par tag, **tri** par date ou popularité (likes)
- **Visionneuse inline** : PDF (iframe), Markdown (rendu HTML via marked.js), TXT
- **Fiches similaires** par overlap de tags (opérateur PostgreSQL `&&`)
- **Likes** toggle par utilisateur (index `UNIQUE` en base)
- **Commentaires** avec suppression par auteur ou admin
- **Favoris** organisés en dossiers, partageables via lien public (token UUID)
- **Profil utilisateur** : changement de nom et de mot de passe
- **Dashboard admin** : KPIs, répartition par type (barres CSS), top 5 fiches aimées
- **Pagination** côté serveur avec header `X-Total-Count`
- **JWT** stocké en localStorage, rôles `standard` / `admin`
- **Tags autocomplete** à l'upload (suggestions depuis les tags existants en base)
