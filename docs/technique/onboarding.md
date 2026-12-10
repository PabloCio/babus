# Guide d'Onboarding — Babbus

> Ce guide permet à **n'importe quel membre de l'équipe** (ou futur contributeur) de prendre en main le projet en moins de 15 minutes.

---

## TL;DR (Pour les pressés)

```bash
# 1. Cloner le repo
git clone <url-du-repo>
cd init/Dev

# 2. Tout lancer
docker compose up --build

# 3. Ouvrir le navigateur
# Frontend : http://localhost:5173
# API Swagger : http://localhost:9000/docs
```

C'est tout. Docker s'occupe du reste.

---

## 1. Prérequis

### Obligatoires

| Outil | Version minimale | Vérification |
|---|---|---|
| Docker Engine | 24+ | `docker --version` |
| Docker Compose | V2 (intégré à Docker Desktop) | `docker compose version` |

**Rien d'autre n'est nécessaire.** Pas de Node.js, pas de Python, pas de PostgreSQL. Tout tourne dans Docker.

### Optionnels (confort de dev)

| Outil | Usage |
|---|---|
| VS Code | IDE recommandé |
| Extension VS Code : Docker | Gestion des conteneurs dans l'IDE |
| Extension VS Code : Python | Auto-complétion backend (avec .venv local) |
| Extension VS Code : Volar | Support Vue.js |
| Python 3.11 + .venv local | Auto-complétion backend dans l'IDE uniquement — ne PAS exécuter en dehors de Docker |

---

## 2. Installation Initiale

### Étape 1 — Cloner le dépôt

```bash
git clone <url-du-repo>
cd init
```

### Étape 2 — Configurer le .gitignore (déjà fait)

Vérifier que `.gitignore` contient bien :
- `Dev/uploads/` (données de test locales)
- `__pycache__/`, `.venv/`, `node_modules/`

### Étape 3 — Lancer l'environnement de développement

```bash
cd Dev
docker compose up --build
```

> **Première fois :** Le build prend 2-5 minutes (téléchargement des images Docker).  
> **Fois suivantes :** `docker compose up` (sans `--build`) suffit si les dépendances n'ont pas changé.

### Étape 4 — Vérifier que tout fonctionne

| Vérification | URL | Résultat attendu |
|---|---|---|
| Frontend | http://localhost:5173 | Page d'accueil Babbus |
| Backend | http://localhost:9000 | `{"message": "BABBUS API is running"}` |
| Swagger | http://localhost:9000/docs | Interface Swagger UI |

> **Note :** Le backend est exposé sur le **port 9000** de la machine hôte (mapping `9000:8000` dans `compose.yaml`).

---

## 3. Créer un Compte et s'Authentifier

L'upload de fiches et les favoris nécessitent un compte utilisateur.

### Via Swagger UI

1. Ouvrir http://localhost:9000/docs
2. `POST /auth/register` → remplir email, username, password → Execute
3. `POST /auth/login` → remplir email, password → copier `access_token`
4. Cliquer sur **Authorize** (cadenas en haut) → coller le token

### Via cURL

```bash
# Inscription
curl -X POST http://localhost:9000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "vous@epsi.fr", "username": "vous", "password": "secret"}'

# Connexion → récupérer access_token
curl -X POST http://localhost:9000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "vous@epsi.fr", "password": "secret"}'
```

---

## 4. Seed Automatique de Fiches (POC)

Au démarrage, le backend scanne le dossier `/uploads` et importe automatiquement tout fichier `.pdf`, `.md` ou `.txt` qui n'a pas encore d'entrée en base.

**Workflow seed :**
1. Déposer des fichiers dans `Dev/uploads/`
2. (Re)démarrer le backend : `docker compose restart backend`
3. Les fiches apparaissent immédiatement dans l'interface

> Les fichiers seedés reçoivent un titre généré depuis leur nom de fichier et la description "Import automatique (POC)".

---

## 5. Workflow de Développement

### Commandes Docker Compose

> **Toutes ces commandes se lancent depuis le dossier `Dev/`**

```bash
# Lancer tous les services en arrière-plan
docker compose up -d

# Voir les logs en temps réel
docker compose logs -f

# Voir les logs d'un service spécifique
docker compose logs -f backend
docker compose logs -f frontend
docker compose logs -f db

# Arrêter sans perdre les données
docker compose down

# Arrêter ET supprimer les données BDD (reset complet)
docker compose down -v

# Reconstruire après avoir modifié requirements.txt ou package.json
docker compose up --build
```

### Développement Backend (FastAPI)

Le code backend bénéficie du **hot reload** automatique grâce au bind mount + uvicorn `--reload`.

```bash
# Modifier un fichier backend
# Ex: app/backend/app/routers/fiches.py
# → Le serveur se recharge automatiquement en < 1 seconde
```

**Pour installer une nouvelle dépendance Python :**
```bash
# 1. Ajouter dans app/backend/requirements.txt
# 2. Reconstruire le conteneur
docker compose up --build backend
```

### Développement Frontend (Vue.js)

Le code frontend bénéficie du **Hot Module Replacement (HMR)** via Vite.

```bash
# Modifier un fichier frontend
# Ex: app/frontend/src/views/Home.vue
# → La page se met à jour instantanément dans le navigateur
```

**Pour installer un nouveau package npm :**
```bash
# Modifier package.json puis reconstruire
docker compose up --build frontend
```

---

## 6. Structure du Code — Où Trouver Quoi

```
Dev/
├── compose.yaml             ← Orchestration Docker (ports, volumes, env)
├── uploads/                 ← Fichiers uploadés (bind-mount dans le backend)
│
├── Backend/
│   ├── main.py              ← Point d'entrée API : CORS, StaticFiles, routers, seed
│   ├── requirements.txt     ← Dépendances Python
│   ├── Dockerfile.dev
│   └── app/
│       ├── database.py      ← Connexion PostgreSQL (moteur SQLAlchemy)
│       ├── dependencies.py  ← Auth JWT : get_current_user / require_current_user
│       ├── models.py        ← Modèles ORM : Fiche, User, Favori
│       ├── schemas.py       ← Schémas Pydantic (validation I/O)
│       └── routers/
│           ├── auth.py      ← POST /auth/register, /auth/login — GET /auth/me
│           ├── favoris.py   ← GET/POST/DELETE /favoris (JWT requis)
│           ├── fiches.py    ← GET /fiches, GET /fiches/{id},
│           │                  POST /fiches/upload (JWT), PUT /fiches/{id} (JWT)
│           ├── search.py    ← GET /search (full-text + tags)
│           └── stats.py     ← GET /stats
│
└── Frontend/
    ├── Dockerfile.dev
    ├── index.html
    ├── vite.config.js
    └── src/
        ├── main.js          ← Initialisation Vue + Router + Guards de navigation
        ├── App.vue          ← Layout racine (Navbar, Sidebar, SearchModal, Toast)
        ├── style.css
        ├── views/           ← Pages (une par route)
        │   ├── Home.vue         → /
        │   ├── Search.vue       → /recherche
        │   ├── Fiche.vue        → /fiche/:id
        │   ├── Login.vue        → /login
        │   ├── Upload.vue       → /upload (protégé)
        │   ├── CreateFiche.vue  → /creer et /fiche/:id/modifier (protégé)
        │   ├── Favoris.vue      → /favoris (protégé)
        │   └── Profil.vue       → /profil (protégé)
        ├── components/      ← Composants réutilisables
        │   ├── Navbar.vue       (masquée sur la Home)
        │   ├── Sidebar.vue
        │   ├── SearchModal.vue  (Ctrl+K pour ouvrir)
        │   ├── FicheCard.vue
        │   └── ToastContainer.vue
        └── composables/     ← Logique réutilisable (Composition API)
            ├── useAuth.js       (session JWT, login/logout, isAuthenticated)
            ├── useToast.js      (notifications toast)
            ├── useSidebar.js    (état sidebar)
            └── useSearchModal.js (état modal recherche)
```

---

## 7. Ajouter une Nouvelle Fonctionnalité

### Backend — Nouvel Endpoint

1. Créer (ou modifier) un fichier dans `app/backend/app/routers/`
2. Si nouveau fichier : l'importer dans `main.py` (`app.include_router(...)`)
3. Le backend se recharge automatiquement
4. Tester sur http://localhost:9000/docs
5. Documenter dans `Docs/03_API_REFERENCE.md`

### Backend — Route Protégée (JWT)

```python
from app.dependencies import require_current_user
from app.models import User

@router.post("/ma-route")
def ma_route(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_current_user),  # Lève 401 si non auth
):
    ...
```

### Frontend — Nouvelle Page

1. Créer `app/frontend/src/views/NouvelleVue.vue`
2. Ajouter la route dans `app/frontend/src/main.js` :
   ```javascript
   // Route publique
   { path: '/nouvelle-page', component: NouvelleVue }
   // Route protégée
   { path: '/nouvelle-page', component: NouvelleVue, meta: { requiresAuth: true } }
   ```
3. La page est immédiatement accessible via le navigateur

### Frontend — Nouveau Composant

1. Créer `app/frontend/src/components/MonComposant.vue`
2. L'importer dans la vue qui en a besoin :
   ```javascript
   import MonComposant from '@/components/MonComposant.vue'
   ```

---

## 8. Conventions à Respecter

→ Voir le document complet : [CONVENTIONS.md](https://github.com/PabloCio/babus/blob/main/projet/scrum/CONVENTIONS.md)

**Résumé :**
- Branches : `feat/nom-court`, `fix/nom-bug`, `docs/nom-doc`
- Commits : `feat(scope): description` (Conventional Commits)
- Ne jamais pusher sur `main` directement
- Ne jamais commiter de secrets (`.env`, mots de passe, `SECRET_KEY`)

---

## 9. Problèmes Courants

### `docker compose up` échoue avec "port already in use"

```bash
# Vérifier qui utilise les ports
sudo lsof -i :9000   # backend
sudo lsof -i :5173   # frontend
sudo lsof -i :5432   # PostgreSQL

# Arrêter le processus concerné ou changer les ports dans compose.yaml
```

### Le backend démarre mais la BDD n'est pas prête

```bash
# Le healthcheck PostgreSQL gère ça automatiquement
# Si ça échoue quand même, relancer manuellement :
docker compose restart backend
```

### Les modifications du backend ne rechargent pas

```bash
# Vérifier que uvicorn tourne avec --reload
docker compose logs backend | grep "reload"
# Si absent : vérifier le Dockerfile.dev Backend
```

### Remettre la base de données à zéro

```bash
cd Dev
docker compose down -v  # -v supprime les volumes (données BDD)
docker compose up --build
```

### "401 Unauthorized" sur l'upload

Le POST `/fiches/upload` nécessite un token JWT. Créer un compte via `/auth/register` puis se connecter via `/auth/login` pour obtenir un token.

---

## 10. Contact & Ressources

| Ressource | Lien |
|---|---|
| Documentation API | http://localhost:9000/docs |
| FastAPI docs | https://fastapi.tiangolo.com |
| Vue.js docs | https://vuejs.org/guide |
| TailwindCSS docs | https://tailwindcss.com/docs |
| PostgreSQL FTS | https://www.postgresql.org/docs/current/textsearch.html |
| Architecture | [02_ARCHITECTURE.md](02_ARCHITECTURE.md) |
| API Reference | [03_API_REFERENCE.md](03_API_REFERENCE.md) |
| Backlog | [../Scrum/BACKLOG.md](https://github.com/PabloCio/babus/blob/main/projet/scrum/BACKLOG.md) |

**Équipe :**
- Backend / Scrum Master : Pablo
- Frontend : Jérémy
- Infrastructure : Adil, Khalid, Rayane

---

*Guide maintenu par Pablo — Avril 2026*
