# Injections SQL — Attaques et Contre-mesures (OWASP A03)

**Domaine :** Sécurité Informatique  
**Tags :** Sécurité, OWASP  
**Auteur :** BabbusTeam | **Date :** 2026-04 | **Version :** v1

---

> [!abstract] En bref
> L'**injection SQL** exploite une requête mal protégée pour injecter du code SQL. Conséquences : fuite, altération ou destruction de données.

## 1. Qu'est-ce qu'une injection SQL ?

Une **injection SQL** survient quand des données non validées fournies par l'utilisateur sont directement intégrées dans une requête SQL, permettant à l'attaquant de modifier la logique de la requête.

**Classée A03:2021 dans l'OWASP Top 10**

---

## 2. Exemple d'attaque

### Code vulnérable (Python)
```python
# DANGEREUX — ne jamais faire ça
username = request.form['username']
password = request.form['password']

query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
cursor.execute(query)
```

### Attaque : contournement de l'authentification
```
Username: admin' --
Password: n'importe quoi
```

La requête devient :
```sql
SELECT * FROM users 
WHERE username='admin' --' AND password='n'importe quoi'
```
Le `--` commente le reste → authentification bypassée !

### Attaque : extraction de données (UNION)
```
Username: ' UNION SELECT username, password, null FROM users --
```

### Attaque : destruction de données
```
Username: '; DROP TABLE users; --
```

---

## 3. Types d'injections SQL

| Type | Description |
|---|---|
| **In-band** | Résultat visible dans la réponse (UNION, error-based) |
| **Blind boolean** | Réponse vrai/faux selon la condition |
| **Blind time-based** | Mesure le délai de réponse (`SLEEP(5)`) |
| **Out-of-band** | Exfiltration via DNS, requête HTTP sortante |

---

## 4. Contre-mesures

### 1. Requêtes paramétrées (OBLIGATOIRE)

```python
# SÉCURISÉ — paramètres séparés de la requête
cursor.execute(
    "SELECT * FROM users WHERE username = %s AND password = %s",
    (username, hashed_password)
)

# Avec SQLAlchemy ORM (encore mieux)
user = session.query(User).filter_by(username=username).first()
```

### 2. ORM (Object-Relational Mapping)

```python
# SQLAlchemy — les paramètres sont automatiquement protégés
from sqlalchemy import select

stmt = select(User).where(User.username == username)
user = session.execute(stmt).scalar_one_or_none()
```

### 3. Validation des entrées

```python
import re

def valider_username(username: str) -> bool:
    # Seulement alphanumérique, tirets, underscores
    return bool(re.match(r'^[a-zA-Z0-9_-]{3,50}$', username))

if not valider_username(username):
    raise ValueError("Nom d'utilisateur invalide")
```

### 4. Principe du moindre privilège

```sql
-- Créer un utilisateur DB avec permissions minimales
CREATE USER app_user WITH PASSWORD 'motdepasse_fort';
GRANT SELECT, INSERT, UPDATE ON fiches TO app_user;
-- Ne jamais donner DROP, ALTER, etc. à l'appli
```

---

## 5. Détection et audit

```python
# Liste de patterns suspects à surveiller dans les logs
PATTERNS_SUSPECTS = [
    "' OR '1'='1",
    "UNION SELECT",
    "DROP TABLE",
    "--;",
    "xp_cmdshell",
    "SLEEP(",
    "BENCHMARK(",
]

def detecter_injection(input_utilisateur: str) -> bool:
    upper = input_utilisateur.upper()
    return any(p.upper() in upper for p in PATTERNS_SUSPECTS)
```

---

## 6. Tests avec sqlmap (audit légal uniquement)

```bash
# Scanner une URL pour les injections (tests autorisés uniquement)
sqlmap -u "http://target.local/search?q=test" --dbs

# Tester avec cookie d'authentification
sqlmap -u "http://target.local/api/user" \
       --cookie="session=abc123" \
       --dump
```

---

## 7. Résumé des bonnes pratiques

| Pratique | Priorité |
|---|---|
| Requêtes paramétrées ou ORM | CRITIQUE |
| Validation et sanitisation des entrées | HAUTE |
| Moindre privilège sur la DB | HAUTE |
| Masquer les messages d'erreur DB | MOYENNE |
| WAF (Web Application Firewall) | MOYENNE |
| Audit des logs d'accès DB | MOYENNE |


## En un schéma

```mermaid
flowchart LR
  A[Entrée non filtrée] --> B[Requête SQL concaténée]
  B --> C[Code injecté exécuté]
  C --> D[Fuite / contournement auth]
```

> [!danger] Contre-mesure n°1
> Toujours des **requêtes paramétrées** (prepared statements). Jamais de concaténation de saisie utilisateur dans une requête SQL. Principe du moindre privilège sur le compte DB.

> [!question] Révision
> - Quelle est LA parade aux injections SQL ? → les requêtes paramétrées.
> - Pourquoi limiter les droits du compte DB ? → réduire l'impact si l'injection passe.

---

*Fiche Babbus — BabbusTeam — avril 2026*
