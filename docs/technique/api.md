# API Reference — Babbus Backend

> ⚠️ **Cadrage branche** — Cette référence décrit l'API de la lignée **`main`**. Sur la branche
> `dev/integration-scaffold`, l'API diffère : port backend **8000**, endpoints favoris en
> **dossiers** (`/favoris/dossiers…`), `/admin/*`, likes & commentaires (`/fiches/{id}/like`,
> `/comments`), pagination (`/fiches?page&limit&sort`). Référence à jour : Swagger `/docs`.
> Voir [INTEGRATION_SCAFFOLD.md](../archives/integration-scaffold.md) §3.

> **Base URL (dev) :** `http://localhost:9000`  
> **Documentation interactive :** `http://localhost:9000/docs` (Swagger UI)  
> **Format des réponses :** `application/json`  
> **Authentification :** JWT Bearer (voir section Auth)

---

## Vue d'ensemble des endpoints

| Méthode | Endpoint | Auth | Description |
|---|---|---|---|
| `GET` | `/` | — | Health check |
| `POST` | `/auth/register` | — | Inscription |
| `POST` | `/auth/login` | — | Connexion → JWT |
| `GET` | `/auth/me` | JWT | Profil utilisateur courant |
| `GET` | `/fiches` | — | Liste toutes les fiches |
| `GET` | `/fiches/{id}` | — | Détail d'une fiche |
| `POST` | `/fiches/upload` | JWT | Upload d'une nouvelle fiche |
| `GET` | `/fiches/mine` | JWT | Fiches déposées par le membre connecté |
| `PATCH` | `/fiches/{id}` | JWT, auteur ou modérateur | Mise à jour du titre, de la description et des tags |
| `DELETE` | `/fiches/{id}` | JWT, auteur ou modérateur | Suppression d'une fiche et de son fichier |
| `GET` | `/search` | — | Recherche full-text + filtres |
| `GET` | `/favoris` | JWT | Fiches favorites de l'utilisateur |
| `POST` | `/favoris/{fiche_id}` | JWT | Ajouter une fiche aux favoris |
| `DELETE` | `/favoris/{fiche_id}` | JWT | Retirer une fiche des favoris |
| `GET` | `/stats` | — | Statistiques globales |
| `GET` | `/uploads/{filename}` | — | Accès direct à un fichier |

---

## Authentification

L'API utilise des tokens **JWT Bearer** (HS256, expiration 7 jours).

**Comment envoyer le token :**
```http
Authorization: Bearer <access_token>
```

Les endpoints marqués **JWT** retournent `401 Unauthorized` si le token est absent ou invalide.

---

## Schémas de données

### FicheOut

| Champ | Type | Description |
|---|---|---|
| `id` | `integer` | Identifiant unique |
| `titre` | `string` | Titre de la fiche |
| `description` | `string` | Description courte |
| `tags` | `string[]` | Liste de tags |
| `filename` | `string` | Nom UUID du fichier stocké (`{uuid}.{ext}`) |
| `original_filename` | `string \| null` | Nom original du fichier uploadé |
| `filetype` | `string` | Extension : `pdf`, `md` ou `txt` |
| `created_at` | `datetime` | Date d'upload (UTC) |

### UserOut

| Champ | Type | Description |
|---|---|---|
| `id` | `integer` | Identifiant unique |
| `email` | `string` | Adresse e-mail |
| `username` | `string` | Nom d'utilisateur |
| `created_at` | `datetime` | Date de création du compte (UTC) |

### UserProfile (extension de UserOut)

| Champ | Type | Description |
|---|---|---|
| `favoris_count` | `integer` | Nombre de fiches en favoris |

### TokenOut

| Champ | Type | Description |
|---|---|---|
| `access_token` | `string` | Token JWT |
| `token_type` | `string` | Toujours `"bearer"` |

---

## GET `/`

Health check de l'API.

**Réponse :** `200 OK`
```json
{
  "message": "BABBUS API is running",
  "docs": "/docs"
}
```

---

## Auth

### POST `/auth/register`

Crée un nouveau compte utilisateur.

**Corps (JSON) :**

| Champ | Type | Requis | Description |
|---|---|---|---|
| `email` | `string` | ✅ | Adresse e-mail (normalisée en minuscules) |
| `username` | `string` | ✅ | Nom d'utilisateur unique |
| `password` | `string` | ✅ | Mot de passe (haché en bcrypt) |

**Exemple :**
```bash
curl -X POST http://localhost:9000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "pablo@epsi.fr", "username": "pablo", "password": "secret"}'
```

**Réponse :** `201 Created` — Objet `UserOut`
```json
{
  "id": 1,
  "email": "pablo@epsi.fr",
  "username": "pablo",
  "created_at": "2026-04-14T10:00:00"
}
```

**Erreurs :**

| Code | Description |
|---|---|
| `400 Bad Request` | Email ou nom d'utilisateur déjà utilisé |

---

### POST `/auth/login`

Authentifie l'utilisateur et retourne un token JWT (valable 7 jours).

**Corps (JSON) :**

| Champ | Type | Requis | Description |
|---|---|---|---|
| `email` | `string` | ✅ | Adresse e-mail |
| `password` | `string` | ✅ | Mot de passe |

**Exemple :**
```bash
curl -X POST http://localhost:9000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "pablo@epsi.fr", "password": "secret"}'
```

**Réponse :** `200 OK` — Objet `TokenOut`
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5...",
  "token_type": "bearer"
}
```

**Erreurs :**

| Code | Description |
|---|---|
| `401 Unauthorized` | Email ou mot de passe incorrect |
| `403 Forbidden` | Compte désactivé |

---

### GET `/auth/me`

Retourne le profil enrichi de l'utilisateur connecté.

**Auth :** JWT requis

**Réponse :** `200 OK` — Objet `UserProfile`
```json
{
  "id": 1,
  "email": "pablo@epsi.fr",
  "username": "pablo",
  "created_at": "2026-04-14T10:00:00",
  "favoris_count": 5
}
```

---

## Fiches

### GET `/fiches`

Retourne la liste complète des fiches, triées par date de création décroissante.

**Réponse :** `200 OK` — Liste de `FicheOut`
```json
[
  {
    "id": 1,
    "titre": "Introduction à Linux",
    "description": "Les commandes fondamentales de Linux pour débuter",
    "tags": ["Linux", "DevOps"],
    "filename": "a3f2c1d4e5b6...pdf",
    "original_filename": "intro-linux.pdf",
    "filetype": "pdf",
    "created_at": "2026-04-01T14:32:10"
  }
]
```

---

### GET `/fiches/{id}`

Retourne le détail d'une fiche par son identifiant.

**Paramètres de chemin :**

| Paramètre | Type | Requis | Description |
|---|---|---|---|
| `id` | `integer` | ✅ | Identifiant de la fiche |

**Réponse :** `200 OK` — Objet `FicheOut`

**Erreurs :**

| Code | Description |
|---|---|
| `404 Not Found` | Aucune fiche trouvée avec cet ID |

```json
{ "detail": "Fiche non trouvée" }
```

---

### POST `/fiches/upload`

Upload une nouvelle fiche avec ses métadonnées et son fichier.

**Auth :** JWT requis  
**Content-Type :** `multipart/form-data`

**Corps de la requête :**

| Champ | Type | Requis | Description |
|---|---|---|---|
| `titre` | `string` | ✅ | Titre de la fiche |
| `description` | `string` | ✅ | Description courte |
| `tags` | `string` | ❌ | Tags séparés par des virgules (ex: `"Linux,DevOps"`) |
| `file` | `file` | ✅ | Fichier à uploader (PDF, .md, .txt), 20 Mo maximum |

> Le fichier est sauvegardé sous un nom UUID unique. Le nom original est conservé dans `original_filename`.

**Exemple avec cURL :**
```bash
curl -X POST http://localhost:9000/fiches/upload \
  -H "Authorization: Bearer <token>" \
  -F "titre=Introduction à Linux" \
  -F "description=Les commandes fondamentales Linux" \
  -F "tags=Linux,DevOps" \
  -F "file=@/path/to/intro-linux.pdf"
```

**Réponse :** `201 Created` — Objet `FicheOut`

**Erreurs :**

| Code | Description |
|---|---|
| `400 Bad Request` | Format non supporté, fichier vide ou contenu différent de l'extension |
| `401 Unauthorized` | Token absent ou invalide |
| `413 Payload Too Large` | Fichier de plus de 20 Mo |

**Formats acceptés :** `.pdf`, `.md`, `.txt`

---

### PATCH `/fiches/{id}`

Met à jour les métadonnées d'une fiche. Le fichier n'est pas modifiable.

**Auth :** JWT, auteur de la fiche ou modérateur  
**Content-Type :** `application/json`

**Corps de la requête** (chaque champ est facultatif) :

| Champ | Type | Description |
|---|---|---|
| `titre` | `string` | Nouveau titre |
| `description` | `string` | Nouvelle description |
| `tags` | `string[]` | Nouvelle liste de tags |

**Réponse :** `200 OK` — Objet `FicheOut` mis à jour

### DELETE `/fiches/{id}`

Supprime la fiche, son fichier, ses commentaires, ses likes et ses favoris.

**Auth :** JWT, auteur de la fiche ou modérateur  
**Réponse :** `204 No Content`

**Erreurs de PATCH et DELETE :**

| Code | Description |
|---|---|
| `401 Unauthorized` | Token absent ou invalide |
| `403 Forbidden` | Ni l'auteur, ni un modérateur |
| `404 Not Found` | Fiche non trouvée |

---

## Rôles

| Rôle | Droits |
|---|---|
| `lecteur` | consulter, rechercher, commenter, aimer, gérer ses favoris |
| `contributeur` (par défaut à l'inscription) | en plus : déposer des fiches, modifier et supprimer les siennes |
| `moderateur` | en plus : modifier et supprimer toute fiche et tout commentaire |
| `admin` | en plus : tableau de bord et attribution des rôles |

`POST /fiches/upload` répond `403` à un lecteur.

| Méthode | URL | Auth | Description |
|---|---|---|---|
| `GET` | `/admin/users` | admin | Liste des comptes et de leur rôle |
| `PATCH` | `/admin/users/{id}/role` | admin | Corps `{"role": "moderateur"}` ; interdit sur son propre compte |

---

## Signalements

Modération a posteriori : une fiche est publiée sans validation, puis peut être signalée.

| Méthode | URL | Auth | Description |
|---|---|---|---|
| `POST` | `/reports/fiches/{id}` | JWT | Corps `{"motif": "…"}` (5 à 500 caractères) ; `409` si déjà signalée par ce membre |
| `GET` | `/reports` | modérateur | Signalements ouverts |
| `POST` | `/reports/{id}/dismiss` | modérateur | Classer sans suite |

Supprimer la fiche (`DELETE /fiches/{id}`) retire aussi ses signalements.

---

## Recherche

### GET `/search`

Recherche full-text dans les fiches, avec filtrage optionnel par tags.

**Paramètres de requête :**

| Paramètre | Type | Requis | Description |
|---|---|---|---|
| `q` | `string` | ❌ | Termes de recherche (full-text PostgreSQL) |
| `tags` | `string` | ❌ | Tags séparés par virgule |

> Si aucun paramètre n'est fourni, tous les résultats sont retournés.

**Exemples :**

```
GET /search?q=linux
GET /search?tags=Réseau,Sécurité
GET /search?q=pare-feu&tags=Sécurité,Réseau
```

**Comportement de la recherche full-text :**
- **Plusieurs mots** : opérateur `AND` implicite (`linux commandes` → `linux & commandes`)
- **Dictionnaire** : Français — normalisation des mots (lemmatisation)
- **Colonnes indexées** : `titre` + `description`
- **Tri** : Par date de création décroissante

**Réponse :** `200 OK` — Liste de `FicheOut` (liste vide si aucun résultat — jamais de 404)

---

## Favoris

Tous les endpoints `/favoris` requièrent un **JWT valide**.

### GET `/favoris`

Retourne les fiches mises en favoris par l'utilisateur connecté, triées par date d'ajout décroissante.

**Réponse :** `200 OK` — Liste de `FicheOut`

---

### POST `/favoris/{fiche_id}`

Ajoute une fiche aux favoris de l'utilisateur connecté.

**Paramètres de chemin :**

| Paramètre | Type | Requis | Description |
|---|---|---|---|
| `fiche_id` | `integer` | ✅ | ID de la fiche à ajouter |

**Réponse :** `201 Created`
```json
{ "detail": "Fiche ajoutée aux favoris" }
```

**Erreurs :**

| Code | Description |
|---|---|
| `404 Not Found` | Fiche non trouvée |
| `409 Conflict` | Fiche déjà dans les favoris |

---

### DELETE `/favoris/{fiche_id}`

Retire une fiche des favoris de l'utilisateur connecté.

**Paramètres de chemin :**

| Paramètre | Type | Requis | Description |
|---|---|---|---|
| `fiche_id` | `integer` | ✅ | ID de la fiche à retirer |

**Réponse :** `200 OK`
```json
{ "detail": "Fiche retirée des favoris" }
```

**Erreurs :**

| Code | Description |
|---|---|
| `404 Not Found` | Fiche non trouvée dans les favoris |

---

## Stats

### GET `/stats`

Retourne des statistiques globales sur la plateforme.

**Réponse :** `200 OK`
```json
{
  "nb_fiches": 42,
  "nb_tags": 8
}
```

---

## Fichiers statiques

### GET `/uploads/{filename}`

Accès direct à un fichier uploadé. Utilisé par le frontend pour afficher les fiches.

> `filename` correspond à la valeur UUID du champ `filename` dans `FicheOut` (pas le nom original).

**Exemples d'usage côté frontend :**
```javascript
const fileUrl = `http://localhost:9000/uploads/${fiche.filename}`

// Utilisation dans le template Vue.js
// PDF → <iframe :src="fileUrl">
// MD  → rendu vue-markdown avec le contenu fetché
// TXT → <pre>{{ fetchedContent }}</pre>
```

**Réponse :** `200 OK` — Le fichier brut (Content-Type selon l'extension)

**Erreurs :**

| Code | Description |
|---|---|
| `404 Not Found` | Fichier non trouvé dans /uploads |

---

*API documentée par Pablo (Lead Backend) — Avril 2026*  
*Documentation interactive : `http://localhost:9000/docs` (Swagger UI auto-généré par FastAPI)*
