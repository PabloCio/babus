# Cryptographie — Bases et Concepts Fondamentaux

**Domaine :** Sécurité Informatique  
**Tags :** Sécurité, Cryptographie  
**Auteur :** BabbusTeam | **Date :** 2026-04 | **Version :** v1

---

> [!abstract] En bref
> La **cryptographie** assure confidentialité, intégrité et authenticité. Deux familles : symétrique (une clé partagée) et asymétrique (paire publique/privée).

## 1. Définitions essentielles

| Terme | Définition |
|---|---|
| **Cryptographie** | Science de la protection de l'information par chiffrement |
| **Chiffrement** | Transformation d'un message lisible (clair) en message illisible (chiffré) |
| **Déchiffrement** | Opération inverse : retrouver le message clair |
| **Clé** | Paramètre secret utilisé par l'algorithme de chiffrement |
| **Algorithme** | Procédé mathématique de chiffrement/déchiffrement |
| **Cryptanalyse** | Art de casser des systèmes cryptographiques |

---

## 2. Chiffrement symétrique

**Une seule clé** pour chiffrer ET déchiffrer.

```
[Message clair] --[Clé K]--> [Chiffré] --[Clé K]--> [Message clair]
```

### Algorithmes courants

| Algorithme | Taille clé | Remarques |
|---|---|---|
| **AES-128** | 128 bits | Standard actuel, très rapide |
| **AES-256** | 256 bits | Très sécurisé, recommandé |
| **ChaCha20** | 256 bits | Alternatif à AES, logiciel rapide |
| **3DES** | 168 bits | Obsolète, à éviter |
| **DES** | 56 bits | Cassé, ne pas utiliser |

### Modes d'opération AES

| Mode | Description | Usage |
|---|---|---|
| ECB | Chaque bloc indépendant | À éviter (révèle les patterns) |
| CBC | Chaîne de blocs (IV requis) | Chiffrement de fichiers |
| CTR | Compteur (flux) | Streaming |
| GCM | Authentifié (AEAD) | Recommandé — chiffrement + intégrité |

### Exemple Python (AES-GCM)
```python
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

# Génération clé et nonce
key = os.urandom(32)    # 256 bits
nonce = os.urandom(12)  # 96 bits pour GCM

aesgcm = AESGCM(key)

# Chiffrement
ciphertext = aesgcm.encrypt(nonce, b"Message secret", b"données assoc.")

# Déchiffrement
plaintext = aesgcm.decrypt(nonce, ciphertext, b"données assoc.")
```

**Avantages :** rapide, adapté aux grands volumes  
**Inconvénient :** problème d'échange de clé (comment partager la clé secrète ?)

---

## 3. Chiffrement asymétrique

**Paire de clés :** clé publique (partagée) + clé privée (secrète).

```
[Message] --[Clé publique Bob]--> [Chiffré] --[Clé privée Bob]--> [Message]
```

### Algorithmes courants

| Algorithme | Usage | Remarques |
|---|---|---|
| **RSA** | Chiffrement, signature | Clé ≥ 2048 bits recommandé |
| **ECDSA** | Signature numérique | Plus efficace que RSA |
| **ECDH** | Échange de clés | Base de TLS moderne |
| **Ed25519** | Signature | Rapide, compact, sécurisé |

**Avantages :** résout le problème d'échange de clé  
**Inconvénient :** 100–1000× plus lent que le symétrique

### En pratique : hybride
TLS combine les deux :
1. Asymétrique pour échanger une clé de session
2. Symétrique (AES) pour chiffrer les données

---

## 4. Fonctions de hachage

Transforme un message de taille quelconque en empreinte (hash) de taille fixe.

**Propriétés :**
- **Déterministe** : même entrée → même hash
- **Sens unique** : impossible de retrouver l'entrée depuis le hash
- **Résistance aux collisions** : impossible de trouver deux entrées avec le même hash

| Algorithme | Taille | Statut |
|---|---|---|
| MD5 | 128 bits | Cassé — ne pas utiliser pour la sécu |
| SHA-1 | 160 bits | Déprécié |
| SHA-256 | 256 bits | Standard actuel |
| SHA-3 | Variable | Alternative moderne |
| bcrypt | Variable | Mots de passe (lent volontairement) |
| Argon2 | Variable | Recommandé pour mots de passe |

```python
import hashlib

# SHA-256
h = hashlib.sha256(b"mot de passe").hexdigest()
# "b109f3bbbc244eb82441917ed06d618b9008dd09b3befd1b5e07394c706a8bb980b1d7785e5976ec049b46df5f1326af5a2ea6d103fd07c95385ffab0cacbc86"

# bcrypt pour les mots de passe
import bcrypt
hashed = bcrypt.hashpw(b"password", bcrypt.gensalt())
bcrypt.checkpw(b"password", hashed)  # True
```

---

## 5. Signature numérique

Garantit l'**authenticité** et l'**intégrité** d'un message.

```
Expéditeur :  Hash(message) --[Clé privée]--> Signature
Destinataire: Hash(message) + Vérif. Signature --[Clé publique]--> Valide/Invalide
```


## En un schéma

```mermaid
flowchart LR
  A[Symétrique · 1 clé · rapide] --> C[Chiffrement des données]
  B[Asymétrique · clé pub/priv · échange de clé] --> C
```

> [!warning] Piège classique
> On ne chiffre pas de gros volumes en asymétrique (trop lent) : on l'utilise pour échanger une clé symétrique, qui chiffre ensuite les données (chiffrement hybride, ex. TLS).

> [!question] Révision
> - Symétrique vs asymétrique ? → 1 clé partagée vs paire pub/priv.
> - Que garantit une fonction de hachage ? → l'intégrité (pas la confidentialité).

---

*Fiche Babbus — BabbusTeam — avril 2026*
