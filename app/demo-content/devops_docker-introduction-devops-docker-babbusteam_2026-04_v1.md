# Docker — Introduction aux Conteneurs

**Domaine :** DevOps  
**Tags :** DevOps, Docker  
**Auteur :** BabbusTeam | **Date :** 2026-04 | **Version :** v1

---

> [!abstract] En bref
> **Docker** empaquète une application et ses dépendances dans un **conteneur** isolé et portable. Plus léger qu'une VM : pas d'OS invité, partage du noyau hôte.

## 1. Qu'est-ce que Docker ?

Docker est une plateforme de **conteneurisation** qui permet d'empaqueter une application avec toutes ses dépendances dans une unité portable appelée **conteneur**.

### Conteneur vs Machine Virtuelle

```
┌───────────────────┐   ┌───────────────────┐
│  Conteneurs       │   │  VMs              │
├───────┬───────────┤   ├───────┬───────────┤
│ App A │   App B   │   │ App A │   App B   │
├───────┴───────────┤   ├───────┴───────────┤
│  Docker Engine    │   │Guest OS│ Guest OS │
├───────────────────┤   ├────────┴──────────┤
│    OS Hôte        │   │    Hyperviseur    │
├───────────────────┤   ├───────────────────┤
│    Hardware       │   │    Hardware       │
└───────────────────┘   └───────────────────┘

Léger, démarrage rapide    Isolé, OS complet
```

---

## 2. Concepts clés

| Terme | Description |
|---|---|
| **Image** | Template immuable décrivant l'application (blueprint) |
| **Conteneur** | Instance en cours d'exécution d'une image |
| **Dockerfile** | Fichier de recette pour construire une image |
| **Registry** | Dépôt d'images (Docker Hub, GHCR, ECR) |
| **Volume** | Stockage persistant indépendant du conteneur |
| **Network** | Réseau virtuel entre conteneurs |

---

## 3. Commandes essentielles

```bash
# Images
docker pull ubuntu:22.04          # Télécharger une image
docker images                      # Lister les images locales
docker rmi ubuntu:22.04            # Supprimer une image
docker build -t myapp:v1 .         # Construire depuis un Dockerfile

# Conteneurs
docker run -d -p 8080:80 nginx     # Lancer en arrière-plan, port mapping
docker run -it ubuntu bash         # Lancer interactif avec shell
docker ps                          # Conteneurs en cours
docker ps -a                       # Tous les conteneurs
docker stop <id>                   # Arrêter un conteneur
docker rm <id>                     # Supprimer un conteneur
docker logs -f <id>                # Voir les logs en temps réel
docker exec -it <id> bash          # Shell dans un conteneur actif

# Nettoyage
docker system prune -a             # Supprimer tout ce qui n'est pas utilisé
```

---

## 4. Dockerfile — Bonnes pratiques

```dockerfile
# Base officielle et version fixée
FROM python:3.11-slim

# Métadonnées
LABEL maintainer="BabbusTeam"
LABEL version="1.0"

# Répertoire de travail
WORKDIR /app

# Copier et installer les dépendances EN PREMIER (cache Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copier le code source
COPY . .

# Utilisateur non-root pour la sécurité
RUN useradd -m appuser
USER appuser

# Port exposé (documentation)
EXPOSE 8000

# Variables d'environnement
ENV PYTHONUNBUFFERED=1

# Commande de démarrage
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Réduire la taille de l'image

```dockerfile
# Multi-stage build — sépare build et runtime
FROM python:3.11 AS builder
WORKDIR /build
COPY requirements.txt .
RUN pip install --prefix=/install -r requirements.txt

FROM python:3.11-slim AS runtime
COPY --from=builder /install /usr/local
COPY . /app
WORKDIR /app
CMD ["uvicorn", "main:app", "--host", "0.0.0.0"]
```

---

## 5. Volumes et persistance

```bash
# Volume nommé (géré par Docker)
docker run -v babbus_data:/app/uploads myapp

# Bind mount (dossier hôte)
docker run -v $(pwd)/uploads:/app/uploads myapp

# Volume en lecture seule
docker run -v $(pwd)/config:/app/config:ro myapp

# Lister les volumes
docker volume ls
docker volume inspect babbus_data
```

---

## 6. Réseau Docker

```bash
# Créer un réseau personnalisé
docker network create babbus-net

# Connecter deux conteneurs au même réseau
docker run -d --name db --network babbus-net postgres:16
docker run -d --name api --network babbus-net -e DB_HOST=db myapp

# Les conteneurs se trouvent par leur nom dans le réseau
# → api peut contacter db via "db:5432"

docker network ls
docker network inspect babbus-net
```


## En un schéma

```mermaid
flowchart LR
  A[Dockerfile] -->|build| B[Image]
  B -->|run| C[Conteneur]
  C --> D[App isolée, portable]
```

> [!tip] Image vs conteneur
> L'**image** est le modèle figé (comme une classe) ; le **conteneur** est une instance qui tourne (comme un objet). Une image → N conteneurs.

> [!question] Révision
> - Docker vs VM ? → conteneur partage le noyau hôte (léger), la VM embarque un OS complet.
> - Différence image / conteneur ? → modèle figé vs instance en exécution.

---

*Fiche Babbus — BabbusTeam — avril 2026*
