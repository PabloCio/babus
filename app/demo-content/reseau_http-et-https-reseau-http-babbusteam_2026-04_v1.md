# HTTP & HTTPS — Protocole Web et Sécurisation TLS

**Domaine :** Réseaux  
**Tags :** Réseau, HTTP  
**Auteur :** BabbusTeam | **Date :** 2026-04 | **Version :** v1

---

> [!abstract] En bref
> **HTTP** est le protocole du web (requête/réponse, sans état). **HTTPS** = HTTP + TLS : chiffrement, intégrité et authentification du serveur.

## 1. HTTP — HyperText Transfer Protocol

HTTP est un protocole **sans état** (stateless), basé sur TCP, utilisé pour échanger des ressources web.

- **Port :** 80 (HTTP), 443 (HTTPS)
- **Modèle :** Requête / Réponse (client-serveur)
- **Versions :** HTTP/1.0, HTTP/1.1, HTTP/2, HTTP/3 (QUIC)

---

## 2. Structure d'une requête HTTP

```http
GET /api/fiches?tag=Reseau HTTP/1.1
Host: api.babbus.fr
Accept: application/json
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
User-Agent: Mozilla/5.0
```

Composantes :
- **Méthode** : GET, POST, PUT, DELETE...
- **URL** : chemin + paramètres de requête
- **Version HTTP** : 1.1 ou 2
- **En-têtes** : métadonnées (Host, Content-Type, Auth...)
- **Corps** (optionnel) : données (POST/PUT)

---

## 3. Structure d'une réponse HTTP

```http
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 342
Cache-Control: max-age=3600

{"fiches": [...]}
```

---

## 4. Méthodes HTTP (verbes)

| Méthode | Usage | Corps | Idempotent |
|---|---|---|---|
| **GET** | Lire une ressource | Non | Oui |
| **POST** | Créer une ressource | Oui | Non |
| **PUT** | Remplacer une ressource | Oui | Oui |
| **PATCH** | Modifier partiellement | Oui | Non |
| **DELETE** | Supprimer | Non | Oui |
| **HEAD** | Lire les en-têtes seulement | Non | Oui |
| **OPTIONS** | Connaître les méthodes disponibles | Non | Oui |

---

## 5. Codes de statut HTTP

| Code | Catégorie | Exemple |
|---|---|---|
| **1xx** | Informationnels | 100 Continue |
| **2xx** | Succès | 200 OK, 201 Created, 204 No Content |
| **3xx** | Redirections | 301 Moved Permanently, 302 Found |
| **4xx** | Erreurs client | 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found |
| **5xx** | Erreurs serveur | 500 Internal Server Error, 503 Service Unavailable |

---

## 6. HTTPS — HTTP sécurisé par TLS

**HTTPS = HTTP + TLS** (Transport Layer Security)

TLS garantit :
- **Confidentialité** : chiffrement des données en transit
- **Intégrité** : les données ne sont pas altérées
- **Authentification** : vérification de l'identité du serveur (certificat)

### Handshake TLS (simplifié)

```
Client                          Serveur
  |--- ClientHello (cipher list) ->|
  |<-- ServerHello + Certificat ---|
  |    (vérif. certificat par CA)  |
  |--- PreMasterSecret (chiffré) ->|
  |      (dérivation clé session)  |
  |--- Finished (chiffré) -------->|
  |<-- Finished (chiffré) ---------|
  |===== Trafic HTTPS chiffré ====|
```

---

## 7. En-têtes de sécurité importants

```http
# Forcer HTTPS sur le domaine
Strict-Transport-Security: max-age=31536000; includeSubDomains

# Empêcher le clickjacking
X-Frame-Options: DENY

# Politique de contenu (XSS)
Content-Security-Policy: default-src 'self'

# Type MIME strict
X-Content-Type-Options: nosniff

# Référent limité
Referrer-Policy: strict-origin-when-cross-origin
```

---

## 8. HTTP/2 vs HTTP/1.1

| Fonctionnalité | HTTP/1.1 | HTTP/2 |
|---|---|---|
| Multiplexage | Non (une req. à la fois) | Oui (plusieurs flux) |
| Compression en-têtes | Non | HPACK |
| Server Push | Non | Oui |
| Format | Texte | Binaire |
| TLS requis | Non | De facto (navigateurs) |

---

## 9. Cookies et sessions

```http
# Serveur → Client (création du cookie)
Set-Cookie: session_id=abc123; HttpOnly; Secure; SameSite=Strict; Max-Age=86400

# Client → Serveur (envoi automatique)
Cookie: session_id=abc123
```

- **HttpOnly** : inaccessible en JavaScript (protège contre XSS)
- **Secure** : transmis uniquement via HTTPS
- **SameSite=Strict** : protège contre les attaques CSRF


## En un schéma

```mermaid
flowchart LR
  A[Client] -->|requête GET| B[Serveur]
  B -->|réponse + code statut| A
  A -. TLS handshake .-> B
```

> [!warning] Piège classique
> HTTPS ne garantit pas qu'un site est « honnête », seulement que la connexion est chiffrée et le serveur authentifié. Le cadenas ≠ confiance dans le contenu.

> [!question] Révision
> - Que signifie un code 404 ? → ressource non trouvée. Et 500 ? → erreur serveur.
> - Qu'ajoute HTTPS à HTTP ? → chiffrement TLS (confidentialité, intégrité, authentification).

---

*Fiche Babbus — BabbusTeam — avril 2026*
