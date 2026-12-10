# Plan Dev Backend — BABUS POC

## État d'avancement

### ✅ Sprint 0 — Socle (complété)
- Initialisation FastAPI + SQLAlchemy + PostgreSQL
- `Dockerfile.dev` + intégration `compose.yaml`
- Modèle `Fiche` avec tsvector pour la recherche full-text
- Router `fiches.py` : `POST /fiches` (upload multipart + extraction texte)
- Router `search.py` : `GET /search?q=` (recherche full-text PostgreSQL)
- Servir les fichiers uploadés en statique via `/uploads`

### ✅ Sprint 1 — Auth + Favoris (complété)

#### Nouveaux modèles (`app/models.py`)
```python
User                  # id, username, email, hashed_password, created_at
FavoriDossier         # id, user_id (FK→users), nom, created_at
FavoriDossierFiche    # id, dossier_id, fiche_id, created_at
```

#### `app/auth.py`
- `hash_password` / `verify_password` (bcrypt)
- `create_access_token` (JWT, expiry 7 jours)
- `get_current_user` (dependency FastAPI — HTTPBearer)

#### Routers auth + favoris
Voir ARBORESCENCE_POC.md pour le détail des routes.

### ✅ Sprint 2 — Pagination + Rôles (complété)

- [x] Endpoint `GET /fiches` paginé (`?page=1&limit=20`)
- [x] Guard 409 sur `POST /favoris/dossiers/{id}/fiches` (doublon)
- [x] Champ `role` (admin / standard) sur `User`
- [x] Migration idempotente au démarrage (`ALTER TABLE IF NOT EXISTS`)
- [x] Dependency `get_current_admin` (403 si role != admin)
- [x] Route `GET /auth/admin-only` pour validation

### ✅ Sprint 3 — Admin CRUD + Filtres (complété)

- [x] `DELETE /fiches/{id}` — suppression d'une fiche (admin, cascade FK + fichier physique)
- [x] `PATCH /fiches/{id}` — modifier titre/description/tags (admin, mise à jour tsvector)
- [x] `GET /fiches` : filtre `?tag=` et `?type=` combinables
- [x] Header `X-Total-Count` sur `GET /fiches` (pagination frontend)
- [x] Schema `FichePatch` (champs optionnels)

---

## Sprint 4 — À faire

### Priorité 1 — Engagement utilisateur
- [ ] Modèle `Comment` (id, fiche_id, user_id, contenu, created_at) + router `comments.py`
  - `GET /fiches/{id}/comments` — liste des commentaires
  - `POST /fiches/{id}/comments` — ajouter un commentaire (auth)
  - `DELETE /fiches/{id}/comments/{comment_id}` — supprimer (auteur ou admin)
- [ ] Modèle `Like` (id, fiche_id, user_id, UNIQUE) + routes
  - `POST /fiches/{id}/like` — liker (toggle)
  - compteur `like_count` dans `FicheOut`

### Priorité 2 — Partage
- [ ] Champ `public` (bool, default False) sur `FavoriDossier`
  - `PATCH /favoris/dossiers/{id}` — rendre public/privé
  - `GET /favoris/public/{token}` — accès lecture seule sans auth
  - Token de partage : UUID stocké dans `FavoriDossier`

### Priorité 3 — Import masse
- [ ] `POST /fiches/bulk-upload` — ZIP → extraction + création multiple
