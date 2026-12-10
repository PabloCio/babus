# DNS — Domain Name System, Fonctionnement et Résolution

**Domaine :** Réseaux  
**Tags :** Réseau, DNS  
**Auteur :** BabbusTeam | **Date :** 2026-04 | **Version :** v1

---

> [!abstract] En bref
> Le **DNS** traduit les noms de domaine lisibles (babbus.fr) en adresses IP. C'est l'annuaire distribué et hiérarchique d'Internet, sur le port 53.

## 1. Qu'est-ce que le DNS ?

Le **DNS (Domain Name System)** traduit les noms de domaine humainement lisibles en adresses IP machines.

```
babbus.fr  ───DNS──→  192.168.1.10
```

Sans DNS, il faudrait mémoriser des adresses IP pour chaque site visité.

**Port :** 53 (UDP pour les requêtes < 512 octets, TCP au-delà)

---

## 2. Hiérarchie DNS

```
.                          ← Racine (Root)
├── .com  .fr  .org  .net  ← TLD (Top-Level Domain)
│   ├── google.com         ← Domaine de 2ème niveau
│   │   ├── www.google.com ← Sous-domaine
│   │   └── mail.google.com
│   └── babbus.fr
│       └── api.babbus.fr
```

---

## 3. Types de serveurs DNS

| Type | Rôle |
|---|---|
| **Résolveur récursif** | Reçoit la requête client, interroge la hiérarchie |
| **Serveur racine** | Connaît les TLD servers (13 clusters mondiaux) |
| **Serveur TLD** | Connaît les serveurs autoritaires pour chaque domaine |
| **Serveur autoritaire** | Détient la réponse finale (les enregistrements) |

---

## 4. Processus de résolution

Résolution de `www.babbus.fr` :

```
Client
  |
  |--1. www.babbus.fr ?--> [Résolveur récursif (FAI/8.8.8.8)]
  |                              |
  |                         cache ? → non
  |                              |--2. www.babbus.fr ?--> [Serveur Racine]
  |                              |<-- 3. Va voir .fr TLD server
  |                              |--4. www.babbus.fr ?--> [Serveur TLD .fr]
  |                              |<-- 5. Va voir ns1.babbus.fr
  |                              |--6. www.babbus.fr ?--> [Serveur autoritaire babbus.fr]
  |                              |<-- 7. 192.168.1.10 (TTL: 3600s)
  |<-- 8. 192.168.1.10 ----------|
```

**Durée typique :** 10–100 ms pour la première résolution  
**Cache :** La réponse est mise en cache pendant la durée du TTL

---

## 5. Types d'enregistrements DNS

| Type | Signification | Exemple |
|---|---|---|
| **A** | IPv4 address | `babbus.fr → 93.184.216.34` |
| **AAAA** | IPv6 address | `babbus.fr → 2606:2800::1` |
| **CNAME** | Canonical Name (alias) | `www.babbus.fr → babbus.fr` |
| **MX** | Mail Exchange | `babbus.fr → mail.babbus.fr (priorité 10)` |
| **NS** | Name Server | `babbus.fr → ns1.example.com` |
| **TXT** | Texte libre | SPF, DKIM, vérification domaine |
| **PTR** | Reverse DNS | `93.184.216.34 → babbus.fr` |
| **SOA** | Start of Authority | Infos admin de la zone |

---

## 6. Commandes de diagnostic

```bash
# Résolution simple
nslookup babbus.fr
dig babbus.fr

# Type d'enregistrement spécifique
dig babbus.fr MX
dig babbus.fr AAAA

# Reverse lookup
dig -x 8.8.8.8

# Trace complète de la résolution
dig babbus.fr +trace

# Vider le cache DNS local
sudo systemctl restart systemd-resolved  # Linux
ipconfig /flushdns                        # Windows
sudo dscacheutil -flushcache              # macOS
```

---

## 7. DNS et sécurité

| Menace | Description | Contre-mesure |
|---|---|---|
| **DNS Spoofing** | Empoisonnement du cache DNS | DNSSEC |
| **DNS Hijacking** | Redirection vers faux serveur | DoH/DoT, surveillance |
| **DDoS via DNS** | Amplification d'attaques | Rate limiting, Anycast |
| **Zone Transfer** | Exfiltration de toute la zone | Restreindre AXFR |

**DNSSEC** : signe cryptographiquement les enregistrements pour garantir leur authenticité.  
**DoH** (DNS over HTTPS) et **DoT** (DNS over TLS) : chiffrement des requêtes DNS.


## En un schéma

```mermaid
flowchart LR
  A[Client] --> B[Résolveur récursif]
  B --> C[Serveur racine]
  C --> D[TLD .fr]
  D --> E[Serveur autoritaire babbus.fr]
  E --> B --> A
```

> [!warning] Piège classique
> Le TTL gouverne le cache : une propagation DNS « lente » est en fait l'attente de l'expiration des caches, pas un délai de transmission.

> [!question] Révision
> - Quel port utilise le DNS ? → 53 (UDP, TCP au-delà de 512 o).
> - Que cache un enregistrement A vs CNAME ? → IPv4 directe vs alias vers un autre nom.

---

*Fiche Babbus — BabbusTeam — avril 2026*
