# Modèle TCP/IP — Architecture et Couches

**Domaine :** Réseaux  
**Tags :** Réseau, Protocoles  
**Auteur :** BabbusTeam | **Date :** 2026-04 | **Version :** v1

---

> [!abstract] En bref
> Le modèle **TCP/IP** structure les communications réseau en 4 couches, chacune avec un rôle précis : de l'accès physique au réseau jusqu'aux applications.

## 1. Le modèle TCP/IP en 4 couches

Le modèle TCP/IP (ou DoD) est le modèle de référence d'Internet. Il comporte **4 couches** (contre 7 pour OSI).

```
┌─────────────────────────────────────┐
│  Couche 4 — APPLICATION             │
│  HTTP, HTTPS, FTP, DNS, SMTP, SSH   │
├─────────────────────────────────────┤
│  Couche 3 — TRANSPORT               │
│  TCP, UDP                           │
├─────────────────────────────────────┤
│  Couche 2 — INTERNET                │
│  IP (v4/v6), ICMP, ARP              │
├─────────────────────────────────────┤
│  Couche 1 — ACCÈS RÉSEAU            │
│  Ethernet, Wi-Fi, PPP               │
└─────────────────────────────────────┘
```

---

## 2. Description des couches

### Couche 1 — Accès Réseau (Network Access)
- Correspond aux couches Physique + Liaison du modèle OSI
- Gère la transmission physique des trames sur le support
- Protocoles : Ethernet (802.3), Wi-Fi (802.11), ARP
- Unité : **Trame** (frame)

### Couche 2 — Internet
- Adressage logique et routage des paquets
- Protocole principal : **IP** (Internet Protocol)
- ICMP : messages d'erreur et de diagnostic (ping)
- ARP : résolution adresse IP → adresse MAC
- Unité : **Paquet** (datagramme)

### Couche 3 — Transport
- Communication de bout en bout entre processus
- **TCP** : fiable, orienté connexion, contrôle de flux
- **UDP** : non fiable, sans connexion, rapide
- Unité : **Segment** (TCP) ou **Datagramme** (UDP)

### Couche 4 — Application
- Services réseau pour les applications
- Protocoles : HTTP/S, DNS, FTP, SSH, SMTP, DHCP
- Unité : **Données** / **Message**

---

## 3. TCP vs UDP

| Critère | TCP | UDP |
|---|---|---|
| Connexion | Orienté connexion (3-way handshake) | Sans connexion |
| Fiabilité | Garantie (accusés de réception) | Pas de garantie |
| Ordre | Respect de l'ordre | Pas de réordonnancement |
| Vitesse | Plus lent | Plus rapide |
| Usage | HTTP, FTP, SSH, SMTP | DNS, DHCP, streaming, jeux |

### Handshake TCP (3 étapes)
```
Client          Serveur
  |--- SYN -------->|   1. Je veux me connecter
  |<-- SYN-ACK -----|   2. OK, je t'entends
  |--- ACK -------->|   3. Parfait, on commence
```

---

## 4. Encapsulation des données

Chaque couche **encapsule** les données de la couche supérieure en ajoutant son en-tête.

```
APPLICATION   [ Données HTTP                           ]
TRANSPORT     [ En-tête TCP ] [ Données HTTP           ]
INTERNET      [ En-tête IP  ] [ En-tête TCP ] [ Data   ]
ACCÈS RÉSEAU  [ En-tête Eth ] [ IP ] [ TCP ] [ Data ] [FCS]
```

---

## 5. Protocoles par port

| Port | Protocole | Utilisation |
|---|---|---|
| 20/21 | FTP | Transfert de fichiers |
| 22 | SSH | Accès distant sécurisé |
| 23 | Telnet | Accès distant (non sécurisé) |
| 25 | SMTP | Envoi d'emails |
| 53 | DNS | Résolution de noms |
| 67/68 | DHCP | Attribution d'adresses IP |
| 80 | HTTP | Web non sécurisé |
| 443 | HTTPS | Web sécurisé (TLS) |
| 3306 | MySQL | Base de données |
| 5432 | PostgreSQL | Base de données |

---

## 6. Comparaison OSI vs TCP/IP

| Couche OSI | Couche TCP/IP |
|---|---|
| 7. Application | Application |
| 6. Présentation | Application |
| 5. Session | Application |
| 4. Transport | Transport |
| 3. Réseau | Internet |
| 2. Liaison | Accès réseau |
| 1. Physique | Accès réseau |


## En un schéma

```mermaid
flowchart TD
  A[Application · HTTP, DNS, SMTP] --> B[Transport · TCP, UDP]
  B --> C[Internet · IP, routage]
  C --> D[Accès réseau · Ethernet, Wi-Fi]
```

> [!warning] Piège classique
> Ne pas confondre TCP/IP (4 couches, pratique) et OSI (7 couches, théorique). En production, on raisonne TCP/IP ; OSI sert de référence pédagogique.

> [!question] Révision
> - Quelle couche assure la fiabilité de bout en bout ? → Transport (TCP).
> - Combien de couches dans TCP/IP vs OSI ? → 4 vs 7.

---

*Fiche Babbus — BabbusTeam — avril 2026*
