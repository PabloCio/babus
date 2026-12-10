# Architecture Technique — Babbus

> ⚠️ **Cadrage branche** — Ce document décrit l'architecture de la lignée **`main`**
> (modèle favoris à plat, pas d'admin/likes/commentaires). Sur la branche d'intégration
> `dev/integration-scaffold`, le modèle de données et les endpoints diffèrent
> (dossiers favoris, rôles, likes, commentaires, vues) — voir
> [INTEGRATION_SCAFFOLD.md](../archives/integration-scaffold.md). Recalibration à prévoir.

> Ce document décrit l'architecture de la plateforme Babbus : les composants, leurs interactions, et les choix techniques qui ont été faits.

---

## 1. Vue d'Ensemble

```
┌─────────────────────────────────────────────────────────────┐
│                        UTILISATEUR                          │
│              (Navigateur Web / Futur : App Mobile)          │
└───────────────────────────┬─────────────────────────────────┘
                            │ HTTP
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                    FRONTEND  (Port 5173)                     │
│              Vue.js 3 + TailwindCSS + Vite                  │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌───────────────┐  │
│  │  Home    │ │ Search   │ │ Upload   │ │  Fiche/:id    │  │
│  └──────────┘ └──────────┘ └──────────┘ └───────────────┘  │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌───────────────┐  │
│  │  Login   │ │ Profil   │ │ Favoris  │ │  CreateFiche  │  │
│  └──────────┘ └──────────┘ └──────────┘ └───────────────┘  │
└───────────────────────────┬─────────────────────────────────┘
                            │ HTTP REST (JSON / multipart)
                            │ Authorization: Bearer <JWT>
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                 BACKEND API  (Port hôte : 9000)             │
│                   FastAPI (Python 3.11)                     │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────┐   │
│  │  /auth      │ │  /fiches    │ │  /search            │   │
│  │  register   │ │  GET / POST │ │  GET ?q=&tags=      │   │
│  │  login / me │ │  PUT        │ └─────────────────────┘   │
│  └─────────────┘ └─────────────┘                           │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────┐   │
│  │  /favoris   │ │  /stats     │ │  /uploads (static)  │   │
│  │  GET/POST   │ │  GET        │ │  Fichiers uploadés  │   │
│  │  DELETE     │ └─────────────┘ └─────────────────────┘   │
│  └─────────────┘                                            │
└──────────┬─────────────────────────────┬────────────────────┘
           │ SQLAlchemy (ORM)            │ Système de fichiers
           ▼                            ▼
┌──────────────────────┐   ┌─────────────────────────────────┐
│  PostgreSQL 16       │   │  Volume Docker : /uploads       │
│  (Port 5432)         │   │  Fichiers : PDF, .md, .txt      │
│  ┌────────────────┐  │   │  Nommés par UUID (collision-safe)│
│  │ Table: fiches  │  │   └─────────────────────────────────┘
│  │ Table: users   │  │
│  │ Table: favoris │  │
│  │ + tsvector     │  │
│  └────────────────┘  │
└──────────────────────┘
```

---

## 2. Composants Détaillés

### 2.1 Frontend — Vue.js 3 + TailwindCSS

| Aspect | Choix | Justification |
|---|---|---|
| Framework | Vue.js 3 (Composition API) | Consensuel dans l'équipe, bon équilibre simplicité/puissance |
| Build tool | Vite | Rebuild ultra-rapide, idéal pour le dev |
| CSS | TailwindCSS | Utilitaire first, cohérence design sans CSS custom |
| Routing | Vue Router 4 | Standard Vue.js, SPA routing |
| Rendu Markdown | vue-markdown | Rendu natif des fiches .md |

**Pages & Routes :**

| Route | Composant | Accès |
|---|---|---|
| `/` | `Home.vue` | Public |
| `/recherche` | `Search.vue` | Public |
| `/fiche/:id` | `Fiche.vue` | Public |
| `/login` | `Login.vue` | Public |
| `/upload` | `Upload.vue` | Protégé (JWT requis) |
| `/creer` | `CreateFiche.vue` | Protégé (JWT requis) |
| `/fiche/:id/modifier` | `CreateFiche.vue` | Protégé (JWT requis) |
| `/profil` | `Profil.vue` | Protégé (JWT requis) |
| `/favoris` | `Favoris.vue` | Protégé (JWT requis) |

**Composants réutilisables :**

| Composant | Rôle |
|---|---|
| `Navbar.vue` | Barre de navigation (masquée sur `/`) |
| `Sidebar.vue` | Panneau latéral de navigation |
| `SearchModal.vue` | Modal de recherche rapide (Ctrl+K) |
| `FicheCard.vue` | Carte d'affichage d'une fiche |
| `ToastContainer.vue` | Notifications toast globales |

**Composables (logique réutilisable) :**

| Composable | Rôle |
|---|---|
| `useAuth.js` | Gestion de la session JWT (login, logout, fetchMe, isAuthenticated) |
| `useToast.js` | Système de notifications toast |
| `useSidebar.js` | État ouvert/fermé de la sidebar |
| `useSearchModal.js` | État ouvert/fermé du modal de recherche |

**Garde de navigation :** Vue Router vérifie `meta.requiresAuth` avant chaque navigation. Si l'utilisateur n'est pas authentifié, il est redirigé vers `/login?redirect=<destination>`.

### 2.2 Backend — FastAPI (Python 3.11)

| Aspect | Choix | Justification |
|---|---|---|
| Framework | FastAPI | Async natif, doc Swagger auto, Pydantic intégré |
| ORM | SQLAlchemy 2.x | Standard Python, support PostgreSQL excellent |
| Validation | Pydantic v2 | Schémas I/O stricts, intégré avec FastAPI |
| Authentification | JWT (python-jose) + bcrypt | Standard industry, tokens 7 jours |
| Serveur | Uvicorn (dev) + Gunicorn (prod) | ASGI performant |
| Fichiers statiques | StaticFiles (FastAPI) | Servir /uploads sans Nginx en dev |

**Structure Backend :**

```
Backend/
├── main.py              → Point d'entrée : FastAPI app, CORS, StaticFiles,
│                          inclusion des routers, seed au démarrage
└── app/
    ├── database.py      → Moteur SQLAlchemy + session + Base déclarative
    ├── dependencies.py  → Auth JWT : get_current_user / require_current_user
    ├── models.py        → Modèles ORM : Fiche, User, Favori
    ├── schemas.py       → Schémas Pydantic : FicheOut, UserCreate, UserOut,
    │                      TokenOut, FavoriOut, UserProfile
    └── routers/
        ├── auth.py      → POST /auth/register, /auth/login — GET /auth/me
        ├── favoris.py   → GET/POST/DELETE /favoris/{fiche_id} (JWT requis)
        ├── fiches.py    → GET /fiches, GET /fiches/{id},
        │                  POST /fiches/upload (JWT requis),
        │                  PATCH, DELETE /fiches/{id} (auteur ou modérateur)
        ├── search.py    → GET /search (full-text + filtrage tags)
        └── stats.py     → GET /stats (nb_fiches, nb_tags)
```

**Mécanisme de seed au démarrage :**  
Au lancement, `main.py` scanne le dossier `/uploads` et importe automatiquement dans la BDD tout fichier `.pdf`, `.md` ou `.txt` qui n'a pas encore d'entrée en base. Utile pour le POC : il suffit de déposer des fichiers dans `Dev/uploads/` et de redémarrer le backend.

### 2.3 Base de Données — PostgreSQL 16

**Table `reports` :** signalements (`fiche_id`, `user_id`, `motif`, `created_at`, `resolved_at`).

**Table `fiches` :**

```sql
CREATE TABLE fiches (
    id                SERIAL PRIMARY KEY,
    titre             VARCHAR(255) NOT NULL,
    description       TEXT         NOT NULL,
    tags              VARCHAR[]    NOT NULL DEFAULT '{}',
    filename          VARCHAR(255) NOT NULL,   -- UUID généré (ex: a3f2c1...pdf)
    original_filename VARCHAR(255),            -- Nom original du fichier uploadé
    filetype          VARCHAR(10)  NOT NULL,   -- 'pdf', 'md', 'txt'
    created_at        TIMESTAMP    DEFAULT NOW(),
    search_vector     TSVECTOR,
    user_id           INTEGER REFERENCES users(id) ON DELETE SET NULL  -- auteur
);

CREATE INDEX idx_fiches_search ON fiches USING gin(search_vector);
CREATE INDEX idx_fiches_tags   ON fiches USING gin(tags);
```

**Table `users` :**

```sql
CREATE TABLE users (
    id               SERIAL PRIMARY KEY,
    email            VARCHAR(255) UNIQUE NOT NULL,
    username         VARCHAR(100) UNIQUE NOT NULL,
    hashed_password  VARCHAR(255) NOT NULL,
    is_active        BOOLEAN      NOT NULL DEFAULT TRUE,
    created_at       TIMESTAMP    DEFAULT NOW()
);
```

**Table `favoris` :**

```sql
CREATE TABLE favoris (
    id        SERIAL PRIMARY KEY,
    user_id   INTEGER REFERENCES users(id)  ON DELETE CASCADE,
    fiche_id  INTEGER REFERENCES fiches(id) ON DELETE CASCADE,
    added_at  TIMESTAMP DEFAULT NOW(),
    UNIQUE (user_id, fiche_id)
);
```

**Stratégie Full-Text Search :**
- Dictionnaire `french` pour la normalisation des mots (lemmatisation)
- `tsvector` calculé sur `titre || ' ' || description` après chaque INSERT/UPDATE
- Recherche via `to_tsquery('french', ...)` avec opérateur `AND` entre les mots

### 2.4 Stockage des Fichiers

- **Volume Docker bind-mount** : `./Dev/uploads` ↔ `/uploads` (conteneur backend)
- Les fichiers sont sauvegardés avec un **nom UUID** (`{uuid4}.{ext}`) pour éviter les collisions — le nom original est conservé dans `original_filename`
- FastAPI monte ce dossier en `StaticFiles` accessible sur `/uploads/{uuid_filename}`
- Le frontend construit l'URL : `http://localhost:9000/uploads/{fiche.filename}`
- **En production** : Nginx servira directement `/uploads` (plus performant que Python)

---

## 3. Flux de Données

### Upload d'une Fiche

```
Frontend (Upload.vue)
  └─→ POST /fiches/upload (multipart/form-data)
        Authorization: Bearer <JWT>
        ├─ titre, description, tags (Form fields)
        └─ file (UploadFile)
            ↓
Backend (fiches.py)
  ├─ Vérification JWT (require_current_user)
  ├─ Validation extension (pdf/md/txt)
  ├─ Génération UUID → unique_filename
  ├─ Sauvegarde physique → /uploads/{uuid_filename}
  ├─ INSERT INTO fiches (original_filename conservé)
  └─ UPDATE search_vector (to_tsvector)
            ↓
Réponse: 201 Created + FicheOut (JSON)
```

### Recherche de Fiches

```
Frontend (Search.vue / SearchModal.vue)
  └─→ GET /search?q=linux&tags=Réseau,DevOps
            ↓
Backend (search.py)
  ├─ Construction dynamique de la requête SQL
  ├─ search_vector @@ to_tsquery('french', 'linux')
  ├─ tags && CAST(['Réseau','DevOps'] AS varchar[])
  └─ ORDER BY created_at DESC
            ↓
Réponse: 200 OK + List[FicheOut] (JSON)
```

### Authentification

```
Frontend (Login.vue)
  └─→ POST /auth/login { email, password }
            ↓
Backend (auth.py)
  ├─ Vérification email + bcrypt
  ├─ Génération JWT (exp: 7 jours)
  └─ TokenOut { access_token, token_type: "bearer" }
            ↓
Frontend : stocke le token (localStorage)
  ├─ Toutes les requêtes protégées : Authorization: Bearer <token>
  └─ useAuth.fetchMe() → GET /auth/me pour restaurer la session
```

---

## 4. Infrastructure Docker

### Environnement de Développement (`compose.yaml`)

```yaml
services:
  db:       # PostgreSQL 16 — port 5432 (interne uniquement)
  backend:  # FastAPI — port 9000 hôte → 8000 conteneur
  frontend: # Vue.js/Vite — port 5173 hôte → 5173 conteneur

volumes:
  pgdata:   # Persistance BDD entre les restarts

# Variables d'environnement backend :
#   DATABASE_URL: postgresql://babus:babus@db:5432/babus
#   UPLOADS_DIR:  /uploads
#   SECRET_KEY:   (à remplacer en production)
```

**Ordre de démarrage :**
1. `db` démarre avec healthcheck (`pg_isready -U babus`)
2. `backend` démarre uniquement quand `db` est `healthy`
3. `frontend` démarre après `backend`

### Environnement de Production (Proxmox — Prévu Juin 2026)

```
VM Proxmox (Debian/Ubuntu)
  └─ Docker Engine + Compose V2
      ├─ compose.prod.yaml (sans bind-mounts, .env pour les secrets)
      ├─ Nginx (reverse proxy → port 80/443)
      │   ├─ / → frontend:5173
      │   ├─ /api/ → backend:8000
      │   └─ /uploads/ → servi directement par Nginx
      └─ .env (SECRET_KEY, DATABASE_URL — non commité)
```

---

## 5. Décisions Architecturales Clés

### ADR-001 : Monorepo vs Multi-repo
**Décision :** Monorepo  
**Contexte :** Équipe de 5, rythme de 8h/mois, phase POC → V1  
**Raison :** Simplicité maximale (`git clone` + `docker compose up`). Réévaluation en 2027.

### ADR-002 : PostgreSQL Full-Text vs ElasticSearch
**Décision :** PostgreSQL natif (tsvector/tsquery)  
**Contexte :** POC, volume de données faible (< 1000 fiches prévisibles)  
**Raison :** Zero infrastructure supplémentaire, suffisant pour le volume cible.

### ADR-003 : FastAPI vs Django REST
**Décision :** FastAPI  
**Contexte :** API REST pure, pas de rendu serveur, équipe backend familière Python  
**Raison :** Plus léger, async natif, doc Swagger automatique parfaite pour collaborer.

### ADR-004 : Stockage fichiers local vs S3/MinIO
**Décision :** Volume Docker local  
**Contexte :** POC, hébergement Proxmox auto-géré  
**Raison :** Zero dépendance externe. Migration vers MinIO (compatible S3) prévue si le volume dépasse la capacité disque de la VM.

### ADR-005 : Filenames UUID
**Décision :** Les fichiers uploadés sont stockés avec un nom UUID (`{uuid4}.{ext}`)  
**Contexte :** Collisions potentielles si deux utilisateurs uploadent un fichier de même nom  
**Raison :** Garantit l'unicité sans contrainte côté utilisateur. Le nom original est conservé dans `original_filename` pour l'affichage.

---

*Document maintenu par Pablo (Lead Backend / Scrum Master) — Avril 2026*
