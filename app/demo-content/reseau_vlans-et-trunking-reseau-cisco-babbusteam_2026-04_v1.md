# VLANs et Trunking — Segmentation Réseau

**Domaine :** Réseaux  
**Tags :** Réseau, Cisco  
**Auteur :** BabbusTeam | **Date :** 2026-04 | **Version :** v1

---

> [!abstract] En bref
> Un **VLAN** segmente logiquement un réseau physique unique. Le **trunking** (802.1Q) transporte plusieurs VLANs sur un même lien entre switches.

## 1. Qu'est-ce qu'un VLAN ?

Un **VLAN (Virtual Local Area Network)** est une segmentation logique d'un réseau physique. Il permet de créer plusieurs **domaines de broadcast** distincts sur un même switch physique.

**Avantages :**
- Isolation du trafic (sécurité, performance)
- Réduction des domaines de broadcast
- Organisation logique (par département, fonction)
- Facilité d'administration

---

## 2. Types de ports

| Type | Description | Usage |
|---|---|---|
| **Access port** | Appartient à un seul VLAN | Connexion hôtes (PC, serveurs) |
| **Trunk port** | Transporte plusieurs VLANs | Liens switch-switch, switch-routeur |
| **Native VLAN** | VLAN non tagué sur un trunk | VLAN 1 par défaut |

---

## 3. IEEE 802.1Q — Tagging VLAN

Le standard **802.1Q** insère un tag de 4 octets dans la trame Ethernet :

```
| Dest MAC | Src MAC | 802.1Q Tag | EtherType | Data | FCS |
                      |<-- 4B -->|
                      TPID(0x8100) | PCP | DEI | VLAN ID (12 bits)
```

- **VLAN ID** : 12 bits → 4094 VLANs possibles (0 et 4095 réservés)
- **PCP** : priorité QoS (0-7)

---

## 4. Configuration sur Cisco IOS

### Créer des VLANs

```cisco
Switch# configure terminal
Switch(config)# vlan 10
Switch(config-vlan)# name DIRECTION
Switch(config-vlan)# exit

Switch(config)# vlan 20
Switch(config-vlan)# name INFORMATIQUE
Switch(config-vlan)# exit

Switch(config)# vlan 30
Switch(config-vlan)# name COMPTA
```

### Configurer un port Access

```cisco
Switch(config)# interface FastEthernet 0/1
Switch(config-if)# switchport mode access
Switch(config-if)# switchport access vlan 10
Switch(config-if)# description PC-Direction
```

### Configurer un port Trunk

```cisco
Switch(config)# interface GigabitEthernet 0/1
Switch(config-if)# switchport trunk encapsulation dot1q   ! si nécessaire
Switch(config-if)# switchport mode trunk
Switch(config-if)# switchport trunk allowed vlan 10,20,30
Switch(config-if)# switchport trunk native vlan 99
```

---

## 5. Inter-VLAN Routing

Les VLANs sont isolés — pour qu'ils communiquent, il faut du routage.

### Option 1 : Router-on-a-Stick (sous-interfaces)

```cisco
Router(config)# interface GigabitEthernet 0/0.10
Router(config-subif)# encapsulation dot1Q 10
Router(config-subif)# ip address 192.168.10.1 255.255.255.0

Router(config)# interface GigabitEthernet 0/0.20
Router(config-subif)# encapsulation dot1Q 20
Router(config-subif)# ip address 192.168.20.1 255.255.255.0
```

### Option 2 : Switch Layer 3 (SVIs)

```cisco
Switch(config)# ip routing

Switch(config)# interface vlan 10
Switch(config-if)# ip address 192.168.10.1 255.255.255.0
Switch(config-if)# no shutdown

Switch(config)# interface vlan 20
Switch(config-if)# ip address 192.168.20.1 255.255.255.0
Switch(config-if)# no shutdown
```

---

## 6. Vérification et diagnostic

```cisco
! Voir les VLANs configurés
Switch# show vlan brief

! Voir la config d'un port trunk
Switch# show interfaces trunk

! Voir les VLANs autorisés sur un trunk
Switch# show interfaces GigabitEthernet 0/1 trunk

! Voir les statistiques d'une interface
Switch# show interfaces FastEthernet 0/1
```

---

## 7. Bonnes pratiques

- Ne jamais utiliser le **VLAN 1** pour le trafic utilisateur (VLAN natif à risque)
- Changer le VLAN natif du trunk : `switchport trunk native vlan 99`
- Désactiver les ports inutilisés et les mettre dans un VLAN "parking"
- Utiliser des noms de VLAN explicites
- Documenter le plan d'adressage par VLAN


## En un schéma

```mermaid
flowchart LR
  A[Switch A] -->|Trunk 802.1Q · tag VLAN| B[Switch B]
  A --> V1[VLAN 10 · RH]
  A --> V2[VLAN 20 · Compta]
```

> [!tip] Pourquoi des VLANs
> Isoler les flux (sécurité), réduire les domaines de broadcast, et organiser le réseau par fonction sans recâbler.

> [!question] Révision
> - Quel standard balise les trames de trunk ? → 802.1Q.
> - Un port access vs trunk ? → un seul VLAN vs plusieurs VLANs taggés.

---

*Fiche Babbus — BabbusTeam — avril 2026*
