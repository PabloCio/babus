# Authentification JWT — JSON Web Tokens

**Domaine :** Sécurité Informatique  
**Tags :** Sécurité, JWT  
**Auteur :** BabbusTeam | **Date :** 2026-04 | **Version :** v1

---

> [!abstract] En bref
> Un **JWT** est un jeton signé (header.payload.signature) qui transporte l'identité d'un utilisateur de façon stateless. Le serveur vérifie la signature, pas une session.

## 1. Qu'est-ce qu'un JWT ?

Un **JWT (JSON Web Token)** est un standard ouvert (RFC 7519) pour transmettre des informations de manière sécurisée sous forme d'objet JSON signé (et optionnellement chiffré).

**Usage principal :** authentification sans état (stateless) dans les API REST.

---

## 2. Structure d'un JWT

Un JWT est composé de **3 parties** séparées par des points `.` :

```
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9
.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IlBhYmxvIiwiaWF0IjoxNTE2MjM5MDIyfQ
.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c
```

### Header (en-tête)
```json
{
  "alg": "HS256",    // algorithme de signature
  "typ": "JWT"       // type de token
}
```

### Payload (charge utile)
```json
{
  "sub": "123",             // subject (ID utilisateur)
  "username": "pablo",
  "email": "pablo@epsi.fr",
  "iat": 1713100000,        // issued at (timestamp)
  "exp": 1713186400         // expiration (timestamp)
}
```

### Signature
```
HMACSHA256(
  base64url(header) + "." + base64url(payload),
  secret_key
)
```

> Les 2 premières parties sont encodées en **Base64URL** (pas chiffrées !).  
> N'y mettre jamais de données sensibles (mot de passe, carte bancaire...).

---

## 3. Flux d'authentification

```
Client                              Serveur
  |-- POST /auth/login ------------->|
  |   { username, password }         |
  |                           [vérifie credentials]
  |<-- 200 { token: "eyJ..." } ------|
  |                                   |
  |-- GET /api/fiches --------------->|
  |   Authorization: Bearer eyJ...   |
  |                           [vérifie signature JWT]
  |<-- 200 [liste des fiches] --------|
```

---

## 4. Implémentation Python (FastAPI + python-jose)

```python
from jose import jwt, JWTError
from datetime import datetime, timedelta
import os

SECRET_KEY = os.environ["JWT_SECRET"]
ALGORITHM = "HS256"
TOKEN_EXPIRE_MINUTES = 60 * 24 * 7  # 7 jours

def creer_token(data: dict) -> str:
    payload = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=TOKEN_EXPIRE_MINUTES)
    payload.update({"exp": expire, "iat": datetime.utcnow()})
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def verifier_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        raise ValueError("Token invalide ou expiré")

# Création
token = creer_token({"sub": "123", "username": "pablo"})

# Vérification
data = verifier_token(token)
print(data["username"])  # "pablo"
```

---

## 5. Endpoint protégé (FastAPI)

```python
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security = HTTPBearer()

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials
    try:
        payload = verifier_token(token)
        return payload
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token invalide",
            headers={"WWW-Authenticate": "Bearer"}
        )

@app.get("/api/profil")
async def profil(user = Depends(get_current_user)):
    return {"message": f"Bonjour {user['username']}"}
```

---

## 6. Bonnes pratiques

| Pratique | Détail |
|---|---|
| **Durée courte** | Access token : 15 min – 1h |
| **Refresh token** | Token longue durée pour renouveler l'access token |
| **Secret fort** | Minimum 256 bits générés aléatoirement |
| **HTTPS obligatoire** | Jamais de JWT en HTTP clair |
| **Algorithme RS256** | Préférer asymétrique (RS256/ES256) en production |
| **Ne pas stocker en localStorage** | Préférer les cookies HttpOnly/Secure |
| **Vérifier exp** | Toujours vérifier l'expiration |

---

## 7. Failles courantes

| Faille | Description | Solution |
|---|---|---|
| `alg: none` | Token non signé accepté | Refuser explicitement `none` |
| Clé faible | Bruteforce possible | Clé aléatoire ≥ 256 bits |
| No expiry | Token valide indéfiniment | Toujours définir `exp` |
| Stockage XSS | localStorage exposé | Cookies HttpOnly |


## En un schéma

```mermaid
flowchart LR
  A[Login] --> B[Serveur signe un JWT]
  B --> C[Client stocke le token]
  C -->|Authorization: Bearer| D[Serveur vérifie la signature]
```

> [!warning] Piège classique
> Le payload d'un JWT est seulement **encodé en base64, pas chiffré** : n'y mettez jamais de secret. La signature garantit l'intégrité, pas la confidentialité.

> [!question] Révision
> - Que vérifie le serveur à chaque requête ? → la signature du token.
> - Peut-on mettre un mot de passe dans le payload ? → non, il est lisible (juste encodé).

---

*Fiche Babbus — BabbusTeam — avril 2026*
