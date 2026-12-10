# Design d'API REST — Bonnes Pratiques

**Domaine :** DevOps  
**Tags :** DevOps, API  
**Auteur :** BabbusTeam | **Date :** 2026-04 | **Version :** v1

---

> [!abstract] En bref
> Une **API REST** expose des ressources via HTTP, identifiées par des URL et manipulées par des verbes (GET, POST, PUT, DELETE). Sans état, cacheable, uniforme.

## 1. Principes REST

**REST (Representational State Transfer)** est un style architectural pour les APIs web basé sur 6 contraintes :

1. **Client-Serveur** : séparation des responsabilités
2. **Sans état (Stateless)** : chaque requête contient toute l'information nécessaire
3. **Mise en cache** : les réponses précisent si elles sont cachables
4. **Interface uniforme** : ressources identifiées, représentations standardisées
5. **Système en couches** : le client ne sait pas s'il parle au serveur ou à un proxy
6. **Code à la demande** (optionnel) : le serveur peut envoyer du code exécutable

---

## 2. Nommage des routes

### Ressources = noms (pas de verbes dans l'URL)

```
❌ Mauvais
GET  /getUsers
POST /createFiche
DELETE /deleteFiche/42

✅ Bon
GET    /users
POST   /fiches
DELETE /fiches/42
```

### Pluriel pour les collections, singulier pour une ressource

```
GET    /fiches          → liste toutes les fiches
POST   /fiches          → créer une fiche
GET    /fiches/42       → obtenir la fiche 42
PUT    /fiches/42       → remplacer la fiche 42
PATCH  /fiches/42       → modifier partiellement la fiche 42
DELETE /fiches/42       → supprimer la fiche 42
```

### Relations imbriquées

```
GET  /users/123/favoris        → favoris de l'utilisateur 123
POST /users/123/favoris        → ajouter un favori
DELETE /users/123/favoris/42   → retirer le favori 42
```

---

## 3. Paramètres de requête

```
# Filtrage
GET /fiches?tags=Réseau,Linux

# Recherche
GET /fiches?q=docker+compose

# Tri
GET /fiches?sort=created_at&order=desc

# Pagination
GET /fiches?page=2&limit=20

# Sélection de champs
GET /fiches?fields=id,titre,tags
```

---

## 4. Réponses et codes HTTP

### Format de réponse cohérent

```json
// Succès — liste
{
  "data": [
    { "id": 1, "titre": "Docker intro", "tags": ["DevOps", "Docker"] }
  ],
  "meta": {
    "total": 142,
    "page": 1,
    "per_page": 20
  }
}

// Succès — ressource unique
{
  "data": {
    "id": 42,
    "titre": "Docker intro",
    "description": "...",
    "tags": ["DevOps"]
  }
}

// Erreur
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Le champ titre est requis",
    "field": "titre"
  }
}
```

### Codes appropriés

```
200 OK           → GET réussi, PUT/PATCH réussi
201 Created      → POST réussi (avec Location header)
204 No Content   → DELETE réussi
400 Bad Request  → Données invalides
401 Unauthorized → Non authentifié
403 Forbidden    → Authentifié mais non autorisé
404 Not Found    → Ressource inexistante
409 Conflict     → Conflit (doublon email...)
422 Unprocessable→ Entité non traitable (validation Pydantic)
429 Too Many Req → Rate limiting dépassé
500 Server Error → Erreur interne
```

---

## 5. Versionnage de l'API

```
# Dans l'URL (recommandé pour les APIs publiques)
/api/v1/fiches
/api/v2/fiches

# Dans l'en-tête (APIs internes)
Accept: application/vnd.babbus.v2+json

# Paramètre de requête (à éviter)
/api/fiches?version=2
```

---

## 6. Documentation OpenAPI (Swagger)

FastAPI génère automatiquement la documentation :

```python
from fastapi import FastAPI

app = FastAPI(
    title="Babbus API",
    description="API de partage de fiches pédagogiques",
    version="1.0.0",
    docs_url="/docs",      # Swagger UI
    redoc_url="/redoc"     # ReDoc
)

@app.get(
    "/fiches/{fiche_id}",
    summary="Obtenir une fiche par ID",
    response_description="La fiche demandée",
    responses={404: {"description": "Fiche non trouvée"}}
)
async def get_fiche(
    fiche_id: int,
    db: Session = Depends(get_db)
):
    """
    Retourne les détails d'une fiche spécifique.
    
    - **fiche_id**: identifiant unique de la fiche
    """
    ...
```

---

## 7. Sécurité des APIs

```python
# Rate limiting (slowapi)
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)

@app.get("/search")
@limiter.limit("30/minute")
async def search(q: str, request: Request):
    ...

# CORS
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://babbus.fr"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)
```


## En un schéma

```mermaid
flowchart LR
  A[GET /fiches] --> B[lister]
  C[POST /fiches] --> D[créer]
  E[PUT /fiches/1] --> F[modifier]
  G[DELETE /fiches/1] --> H[supprimer]
```

> [!tip] Bonnes pratiques
> Noms de ressources au pluriel, verbes HTTP pour l'action (pas dans l'URL), codes statut corrects (200/201/404/422), et versionnage (/v1).

> [!question] Révision
> - Quel verbe pour créer une ressource ? → POST.
> - « Sans état » signifie ? → chaque requête contient tout le contexte nécessaire, pas de session côté serveur.

---

*Fiche Babbus — BabbusTeam — avril 2026*
