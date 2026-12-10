# Plan d'Action - Équipe Infrastructure (Sprint 0)

## Objectif Principal
Préparer le terrain d'accueil (la VM sur Proxmox) pour que l'équipe de Dev puisse déployer et tester la V1 de l'application InovMind dans un environnement semi-isolé réseau, dès que l'étape de développement local sera concluante.

## Lieu de travail
Dossier : `Infra`

## Tâches à accomplir

1. **Préparation de la VM Proxmox (Environnement Cible) :**
   - Créer une machine virtuelle Linux (Debian ou Ubuntu Server recommandées pour leur stabilité).
   - Configurer le réseau pour que la VM soit accessible (SSH pour l'administration, ports 80/443 et éventuellement 8000/5173 temporairement pour les tests d'accès direct).
   - Installer **Docker Engine** et la commande **Docker Compose (V2)**. C'est le seul prérequis logiciel nécessaire sur la VM (tout le reste sera géré par l'application en conteneur).

2. **Rédaction du fichier `LISEZMOI_DEPLOIEMENT.md` :**
   - Documenter précisément à l'attention des développeurs comment ils doivent se connecter à la VM et y pousser leur code (ex: copie via SCP, ou `git clone` directement sur la VM pour commencer).
   - Indiquer les commandes à exécuter pour lancer l'application sur la VM (généralement `docker compose up -d --build`).

3. **Anticipation du `compose.prod.yaml` (Optionnel mais recommandé pour la suite) :**
   - Le fichier `Dev/compose.yaml` utilisé par les Devs utilise des "Bind Mounts" pour lier leur code source en temps réel. En production (même sur une VM de test de base), on préfère un environnement figé.
   - Créer un squelette de fichier `Infra/compose.prod.yaml` (ou fournir un exemple dans les docs) qui démontre comment configurer l'application sans les bind mounts (le code sera copié une fois pour toute dans le conteneur lors du build). 
   - Sensibiliser les devs sur la notion de variables d'environnement (les mots de passe BDD ne devront plus être "en dur" dans le fichier, mais lus d'un fichier `.env` sur le serveur Proxmox).

4. **Support à l'équipe Dev :**
   - Être disponible pour aider l'équipe de développement à rédiger leur `Dev/compose.yaml` initial qui servira de base commune de travail.
