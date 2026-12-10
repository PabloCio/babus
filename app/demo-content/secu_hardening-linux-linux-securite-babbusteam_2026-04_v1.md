# Hardening Linux — Sécurisation d'un Serveur

**Domaine :** Sécurité Informatique  
**Tags :** Linux, Sécurité  
**Auteur :** BabbusTeam | **Date :** 2026-04 | **Version :** v1

---

> [!abstract] En bref
> Le **hardening** réduit la surface d'attaque d'un système Linux : comptes, services, firewall, mises à jour, journalisation. Principe directeur : moindre privilège.

## 1. Principe du hardening

Le **hardening** (durcissement) consiste à réduire la surface d'attaque d'un système en désactivant les services inutiles, en configurant correctement les droits, et en appliquant les bonnes pratiques de sécurité.

**Surface d'attaque = tout ce qui peut être exploité** : services ouverts, utilisateurs, permissions, logiciels obsolètes.

---

## 2. Mises à jour et patchs

```bash
# Debian/Ubuntu — mettre à jour le système
sudo apt update && sudo apt upgrade -y

# Activer les mises à jour de sécurité automatiques
sudo apt install unattended-upgrades
sudo dpkg-reconfigure unattended-upgrades

# RHEL/CentOS
sudo dnf update -y
sudo dnf install dnf-automatic
```

---

## 3. Sécuriser SSH

```bash
# /etc/ssh/sshd_config — configuration recommandée
sudo nano /etc/ssh/sshd_config
```

```ini
# Changer le port par défaut (obscurcissement)
Port 2222

# Interdire la connexion root directe
PermitRootLogin no

# Authentification par clé uniquement (désactiver mots de passe)
PasswordAuthentication no
PubkeyAuthentication yes

# Limiter les utilisateurs autorisés
AllowUsers pablo deployer

# Timeout de session inactive (300 secondes)
ClientAliveInterval 300
ClientAliveCountMax 2

# Désactiver les protocoles anciens
Protocol 2
```

```bash
sudo systemctl restart sshd

# Générer une paire de clés SSH
ssh-keygen -t ed25519 -C "pablo@babbus"
ssh-copy-id -p 2222 pablo@serveur
```

---

## 4. Pare-feu avec UFW

```bash
# Installation et activation
sudo apt install ufw
sudo ufw default deny incoming
sudo ufw default allow outgoing

# Autoriser SSH (nouveau port)
sudo ufw allow 2222/tcp

# Autoriser HTTP et HTTPS
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp

# Activer et vérifier
sudo ufw enable
sudo ufw status verbose
```

---

## 5. Gestion des utilisateurs et permissions

```bash
# Créer un utilisateur dédié pour l'application
sudo useradd -r -s /bin/false appuser
sudo usermod -aG sudo pablo

# Vérifier les utilisateurs avec un shell
grep -E "^[^:]+:[^:]+:[0-9]+:[0-9]+:[^:]*:[^:]+:(bash|sh|zsh)$" /etc/passwd

# Permissions strictes sur les fichiers sensibles
sudo chmod 600 /etc/ssh/sshd_config
sudo chmod 640 /var/log/auth.log
sudo chmod 700 /root

# Vérifier les fichiers SUID suspects
find / -perm -4000 -type f 2>/dev/null
```

---

## 6. fail2ban — Protection brute force

```bash
sudo apt install fail2ban

# /etc/fail2ban/jail.local
[DEFAULT]
bantime  = 3600    # 1 heure de ban
findtime = 600     # fenêtre de 10 min
maxretry = 3       # 3 tentatives max

[sshd]
enabled  = true
port     = 2222

sudo systemctl enable --now fail2ban
sudo fail2ban-client status sshd
```

---

## 7. Audit et surveillance

```bash
# Surveiller les connexions actives
ss -tuln
netstat -tlnp

# Processus en écoute
sudo lsof -i -P -n

# Logs d'authentification
sudo tail -f /var/log/auth.log
sudo journalctl -u sshd -f

# Vérification d'intégrité avec AIDE
sudo apt install aide
sudo aide --init
sudo mv /var/lib/aide/aide.db.new /var/lib/aide/aide.db
# Vérification quotidienne :
sudo aide --check
```

---

## 8. Checklist de sécurisation

| Tâche | Commande / Action |
|---|---|
| Mises à jour appliquées | `apt upgrade` |
| SSH port non standard | `Port 2222` dans sshd_config |
| Root SSH désactivé | `PermitRootLogin no` |
| Auth par clé uniquement | `PasswordAuthentication no` |
| Pare-feu actif | `ufw enable` |
| fail2ban en place | `systemctl status fail2ban` |
| Services inutiles désactivés | `systemctl disable <service>` |
| Permissions des fichiers revues | `find / -perm -777` |


## En un schéma

```mermaid
flowchart TD
  A[Hardening Linux] --> B[Comptes · sudo, pas de root direct]
  A --> C[Services · désactiver l'inutile]
  A --> D[Réseau · firewall, SSH par clé]
  A --> E[Suivi · logs, mises à jour]
```

> [!tip] Quick wins SSH
> Désactiver le login root, l'authentification par mot de passe (clés uniquement), changer/limiter, et fail2ban contre le bruteforce.

> [!question] Révision
> - Principe directeur du hardening ? → le moindre privilège.
> - Deux mesures SSH essentielles ? → pas de root, clés au lieu de mots de passe.

---

*Fiche Babbus — BabbusTeam — avril 2026*
