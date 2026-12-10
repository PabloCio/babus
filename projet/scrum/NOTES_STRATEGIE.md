# Notes du Scrum Master - Lancement InovMind

Ce document centralise toutes les décisions clés de l'équipe (5 personnes) actées lors de la phase d'initialisation du projet InovMind (Plateforme éducative de gestion des connaissances).

## 🎯 1. La V1 (Le MVP)
L'objectif vital (La valeur métier principale) est de tester le "Rendu" d'une fiche pour le public, sans aucune barrière à l'entrée :
- **Consultation Libre (Open Access)** : L'utilisateur arrive sur le site et peut immédiatement rechercher et lire des fiches de connaissances (façon Wikipédia).
- Navigation via une page d'accueil simple listant des catégories et/ou des fiches "test" créées en dur.
- *(Note : La gestion des comptes utilisateurs / contributeurs ne bloquera pas la V1. Elle viendra en V1.5 ou V2 une fois la consultation validée).*

## 🛠️ 2. Choix Techniques Actés
L'architecture est "Découplée" pour préparer une future App Mobile native.
- **Backend (API) :** `FastAPI` (Python)
- **Frontend (Web) :** `React.js` ou `Vue.js` (Au choix du Lead Front)
- **Base de Données :** `PostgreSQL` (Pour sa robustesse et sa recherche textuelle)
- **Infrastructure :** Hébergement sur `Proxmox`. Déploiement initial via `Docker-Compose` sur une VM Linux, avec un objectif cible d'évolution vers un cluster `Kubernetes`.

## 🔄 3. Méthodologie "Sprint 0" (Le Démarrage)
Afin de ne bloquer aucun membre de l'équipe, le travail commence en parallèle :
- **Un seul Dépôt Git** pour démarrer (Monorepo avec les dossiers `/frontend` et `/backend`). L'équipe Infrastucture se chargera de spliter en Multi-repo par la suite.
- **Environnement Dev : TOUT se fait sur `Docker` en local.** 
  - L'équipe de Dev n'attend pas que le serveur Proxmox soit prêt pour coder.
  - Le `docker-compose.yml` local gère le Front, FastAPI et la BDD.
- **L'équipe Infra :** Prépare la VM sur Proxmox et déploie l'application une fois que le premier `docker-compose.yml` des devs est fonctionnel en local.

## 🎟️ 4. Les 6 Premières Tâches (Backlog)
*(Ces tâches sont à intégrer dans le Trello)*
1. Création du repo Git et de l'orga (Dépôt Git initial).
2. Mise en place de l'environnement Dev local (Création du `docker-compose.yml`).
3. Accès à Proxmox et création de la VM de base (Équipe Infra).
4. Initialisation du Backend (FastAPI + BDD) par l'équipe Dev.
5. Initialisation du Frontend (React/Vue) par l'équipe Dev.
6. Déploiement "Hello World" du code Dev sur l'infra Proxmox.
