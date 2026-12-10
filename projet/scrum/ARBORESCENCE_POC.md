# Arborescence réelle - BABUS POC (état actuel)

Structure à jour après le Sprint 2 (pagination, rôles, toast, 404, lazy routing).

```text
init/
├── Dev/
│   ├── compose.yaml             # Orchestration Docker (db, backend, frontend)
│   ├── uploads/                 # Volume local — fichiers uploadés (PDF, MD, TXT)
│   │
│   ├── Backend/                 # API FastAPI
│   │   ├── Dockerfile.dev
│   │   ├── requirements.txt
│   │   ├── main.py              # Entrée FastAPI + migration idempotente au démarrage
│   │   └── app/
│   │       ├── database.py      # Connexion PostgreSQL (SQLAlchemy)
│   │       ├── models.py        # Fiche, User (+ role), FavoriDossier, FavoriDossierFiche
│   │       ├── schemas.py       # FicheOut, UserOut (+ role), TokenOut, DossierOut, FicheAjoutBody
│   │       ├── auth.py          # JWT + bcrypt + get_current_user + get_current_admin
│   │       └── routers/
│   │           ├── fiches.py    # GET /fiches (paginé), GET /fiches/{id}, POST /fiches/upload
│   │           ├── search.py    # GET /search (full-text tsvector)
│   │           ├── auth.py      # register, login, me, admin-only
│   │           └── favoris.py   # CRUD dossiers + fiches (guard 409 doublon)
│   │
│   └── Frontend/                # Vue.js 3 + TailwindCSS + Vite
│       ├── Dockerfile.dev
│       ├── package.json
│       ├── tailwind.config.js
│       └── src/
│           ├── main.js          # Router lazy — toutes routes + catch-all 404
│           ├── App.vue          # Navbar + Sidebar + Toast global
│           ├── style.css
│           ├── composables/
│           │   ├── useAuth.js
│           │   ├── useSidebar.js
│           │   └── useToast.js  # Singleton toast — success/error, auto-remove 3s
│           ├── components/
│           │   ├── Navbar.vue
│           │   ├── Sidebar.vue  # + toast sur createDossier, deleteDossier, logout
│           │   ├── FicheCard.vue
│           │   └── Toast.vue    # TransitionGroup bottom-right, styles success/error
│           └── views/
│               ├── Home.vue
│               ├── Search.vue
│               ├── Upload.vue
│               ├── Fiche.vue    # Bouton favoris + dropdown + toast erreur 409
│               ├── Favoris.vue  # + toast sur retirer fiche
│               ├── Login.vue    # + toast sur erreur
│               ├── Register.vue # + toast sur erreur
│               └── NotFound.vue # Page 404 charte Navy/Teal/Coral
│
├── Infra/
│   └── LISEZMOI_DEPLOIEMENT.md
│
└── Scrum/
    ├── NOTES_STRATEGIE.md
    ├── PLAN_DEV_FRONTEND.md
    ├── PLAN_DEV_BACKEND.md
    ├── PLAN_INFRA.md
    └── ARBORESCENCE_POC.md
```

---

## Fonctionnalités implémentées

| Feature | Backend | Frontend |
|---|---|---|
| Upload de fiches (PDF/MD/TXT) | ✅ `POST /fiches/upload` | ✅ Upload.vue |
| Liste paginée | ✅ `GET /fiches?page=1&limit=20` | — |
| Recherche full-text (tsvector) | ✅ `GET /search` | ✅ Search.vue |
| Visualisation fiche | ✅ `GET /fiches/{id}` | ✅ Fiche.vue |
| Authentification JWT | ✅ `/auth/*` | ✅ Login.vue / Register.vue |
| Rôles admin / standard | ✅ `get_current_admin` | — |
| Favoris — dossiers CRUD | ✅ `/favoris/dossiers` | ✅ Sidebar + Favoris.vue |
| Favoris — ajout/retrait fiche | ✅ guard 409 doublon | ✅ Fiche.vue (dropdown) |
| Feedback toast | — | ✅ useToast.js + Toast.vue |
| Page 404 | — | ✅ NotFound.vue |
| Lazy routing | — | ✅ import() dynamique |
| Session persistante | — | ✅ useAuth.js (localStorage) |
| Charte graphique BABUS | — | ✅ tailwind.config.js + style.css |
