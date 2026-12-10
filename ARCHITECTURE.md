# ARCHITECTURE

**Carte du code.** Détail des composants, du modèle de données et des flux : [docs/technique/architecture.md](docs/technique/architecture.md) ; API : [docs/technique/api.md](docs/technique/api.md).

```
navigateur ──HTTPS──> Caddy ──> frontend (Vue 3, fichiers statiques)
                         └────> backend (FastAPI) ──> PostgreSQL 16
                                      └──> /uploads (fichiers déposés)
```

## Où est quoi

| Chemin | Rôle |
|---|---|
| `app/backend/main.py` | démarrage, CORS, application des migrations, comptes de démo |
| `app/backend/migrations/` | versions du schéma de la base (Alembic) |
| `app/backend/app/routers/` | routes de l'API : `auth`, `fiches`, `comments`, `favoris`… |
| `app/backend/app/models.py`, `schemas.py` | tables SQLAlchemy, validation Pydantic |
| `app/backend/app/auth.py`, `captcha.py`, `ratelimit.py` | JWT et bcrypt, captcha, limiteur de tentatives |
| `app/frontend/src/views/`, `components/` | écrans et composants Vue |
| `app/frontend/src/markdown.js` | rendu Markdown nettoyé par DOMPurify |
| `app/demo-content/` | fiches de démonstration écrites par l'équipe |
| `app/compose.yaml`, `compose.prod.yaml`, `Caddyfile.prod` | lancement local et production |
| `projet/plan.toml`, `scripts/plan.py` | suivi du projet et son outil |
| `docs/` | site de documentation (MkDocs) et tableau de bord |

## Configuration

| Variable | Rôle | Production |
|---|---|---|
| `DATABASE_URL` | connexion PostgreSQL | depuis `POSTGRES_PASSWORD` |
| `APP_ENV` | `development` autorise les valeurs par défaut | absente (le backend refuse alors une configuration faible) |
| `SECRET_KEY` | signature des JWT et du captcha | obligatoire, longue et aléatoire |
| `ALLOWED_ORIGINS` | origines CORS, séparées par des virgules | le domaine public, jamais `*` |
| `UPLOADS_DIR` | dossier des fichiers déposés | volume sauvegardé |
| `DEMO_PASSWORD` | mot de passe des comptes de démo | vide : aucun compte créé |

## Décisions

Les choix d'architecture du POC (monorepo, recherche PostgreSQL, FastAPI, stockage local, noms UUID) sont dans [docs/technique/architecture.md](docs/technique/architecture.md), section 5. Les suivants vont dans [docs/decisions/](docs/decisions/README.md).
