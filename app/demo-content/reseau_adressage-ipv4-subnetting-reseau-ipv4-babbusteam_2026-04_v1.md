# Adressage IPv4 et Sous-réseaux (Subnetting)

**Domaine :** Réseaux  
**Tags :** Réseau, IPv4  
**Auteur :** BabbusTeam | **Date :** 2026-04 | **Version :** v1

---

> [!abstract] En bref
> Une **adresse IPv4** (32 bits) identifie une machine. Le **masque** sépare partie réseau et partie hôte ; le subnetting découpe un réseau en sous-réseaux.

## 1. Structure d'une adresse IPv4

Une adresse IPv4 est codée sur **32 bits** (4 octets), soit ~4,3 milliards d'adresses.

```
192  .  168  .   1  .  10
11000000.10101000.00000001.00001010
```

---

## 2. Classes d'adresses (historique)

| Classe | Plage | Masque par défaut | Usage |
|---|---|---|---|
| A | 0.0.0.0 – 127.255.255.255 | /8 | Grands réseaux |
| B | 128.0.0.0 – 191.255.255.255 | /16 | Réseaux moyens |
| C | 192.0.0.0 – 223.255.255.255 | /24 | Petits réseaux |
| D | 224.0.0.0 – 239.255.255.255 | — | Multicast |
| E | 240.0.0.0 – 255.255.255.255 | — | Réservé |

---

## 3. Adresses privées (RFC 1918)

Non routables sur Internet, utilisées en réseau local (LAN) :

| Plage | CIDR | Nb d'adresses |
|---|---|---|
| 10.0.0.0 – 10.255.255.255 | 10.0.0.0/8 | 16 777 216 |
| 172.16.0.0 – 172.31.255.255 | 172.16.0.0/12 | 1 048 576 |
| 192.168.0.0 – 192.168.255.255 | 192.168.0.0/16 | 65 536 |

---

## 4. Masque de sous-réseau et notation CIDR

Le masque détermine quelle partie de l'adresse est le **réseau** et quelle partie est l'**hôte**.

```
Adresse :  192.168.1.10    = 11000000.10101000.00000001.00001010
Masque  :  255.255.255.0   = 11111111.11111111.11111111.00000000
                             |___________réseau_________| |hôte|
```

**CIDR :** `/24` = 24 bits de masque (255.255.255.0)

### Calcul du réseau
```
Réseau = Adresse AND Masque
192.168.1.10 AND 255.255.255.0 = 192.168.1.0
```

---

## 5. Tableau de découpage (subnetting)

Pour `/24` (256 adresses) :

| CIDR | Masque | Nb hôtes utilisables | Nb sous-réseaux (depuis /24) |
|---|---|---|---|
| /24 | 255.255.255.0 | 254 | 1 |
| /25 | 255.255.255.128 | 126 | 2 |
| /26 | 255.255.255.192 | 62 | 4 |
| /27 | 255.255.255.224 | 30 | 8 |
| /28 | 255.255.255.240 | 14 | 16 |
| /29 | 255.255.255.248 | 6 | 32 |
| /30 | 255.255.255.252 | 2 | 64 |

> **Formule :** hôtes utilisables = 2^(32-CIDR) - 2  
> (on soustrait l'adresse réseau et le broadcast)

---

## 6. Exemple de découpage

**Réseau 192.168.10.0/24 à diviser en 4 sous-réseaux égaux**

→ Besoin de 4 sous-réseaux → 2² = 4 → on emprunte 2 bits → **/26**

| Sous-réseau | Adresse réseau | Plage hôtes | Broadcast |
|---|---|---|---|
| SR1 | 192.168.10.0/26 | .1 – .62 | .63 |
| SR2 | 192.168.10.64/26 | .65 – .126 | .127 |
| SR3 | 192.168.10.128/26 | .129 – .190 | .191 |
| SR4 | 192.168.10.192/26 | .193 – .254 | .255 |

---

## 7. Adresses spéciales

| Adresse | Utilisation |
|---|---|
| 0.0.0.0 | Adresse non spécifiée, écoute sur toutes interfaces |
| 127.0.0.1 | Loopback (localhost) |
| 169.254.x.x | APIPA — attribution auto sans DHCP |
| 255.255.255.255 | Broadcast limité |
| x.x.x.0 | Adresse réseau (non assignable à un hôte) |
| x.x.x.255 | Broadcast du réseau (non assignable) |

---

## 8. Commandes utiles

```bash
# Afficher la configuration réseau
ip addr show
ifconfig       # ancien outil

# Tester la connectivité
ping 8.8.8.8
ping -c 4 192.168.1.1

# Table de routage
ip route show
netstat -rn

# Calculer un sous-réseau
ipcalc 192.168.10.0/26
```


## En un schéma

```mermaid
flowchart LR
  A[192.168.1.10 /24] --> B[Réseau : 192.168.1.0]
  A --> C[Hôtes : .1 à .254]
  A --> D[Broadcast : 192.168.1.255]
```

> [!tip] Calcul rapide
> Nombre d'hôtes utilisables = 2^(bits hôte) − 2 (adresse réseau + broadcast). Un /24 → 2^8 − 2 = 254 hôtes.

> [!question] Révision
> - Combien d'hôtes dans un /26 ? → 2^6 − 2 = 62.
> - À quoi sert le masque ? → séparer partie réseau et partie hôte.

---

*Fiche Babbus — BabbusTeam — avril 2026*
