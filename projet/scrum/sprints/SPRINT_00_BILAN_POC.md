# 📦 Sprint 0 — Bilan POC (Décembre 2025 → Mars 2026)

> Ce document retrace le travail accompli lors de la phase d'initialisation du projet (Sprint 0 / POC).  
> Il sert de référence pour les prochains sprints et de preuve d'avancement pour les jalons académiques.

---

## 🎯 Objectif du Sprint 0

Initialiser un POC fonctionnel permettant de valider la faisabilité technique de la plateforme Babbus :
- Uploader des fiches de cours (PDF, Markdown, TXT)
- Les rechercher en full-text
- Les visualiser selon leur type

**Périmètre :** Zéro authentification, happy path uniquement, environnement 100% Docker.

---

## ✅ Ce qui a été livré

### Fonctionnalités

| Fonctionnalité | Détail |
|---|---|
| ✅ Page d'accueil | Navigation vers Recherche et Upload |
| ✅ Upload de fiches | Formulaire (titre, description, tags, fichier) — Formats : PDF, .md, .txt |
| ✅ Tags prédéfinis | Réseau, Linux, Sécurité, DevOps, Système + tag libre |
| ✅ Recherche full-text | PostgreSQL tsvector/tsquery natif |
| ✅ Filtrage par tags | Depuis la page de recherche |
| ✅ Visualisation adaptative | iframe (PDF) / vue-markdown (MD) / `<pre>` (TXT) |
| ✅ Stockage fichiers | Volume Docker `/uploads`, servi statiquement par FastAPI |

### Infrastructure

| Composant | Détail |
|---|---|
| ✅ Docker Compose | `docker compose up` lance TOUT (db + backend + frontend) |
| ✅ PostgreSQL 16 | Avec persistance via volume Docker nommé |
| ✅ FastAPI (Python 3.11) | API REST + Swagger auto (`/docs`) |
| ✅ Vue.js 3 + TailwindCSS | SPA via Vite, hot reload en dev |
| ✅ Bind mounts | Modification du code → reload instantané |

### Documentation & Scrum

| Document | Statut |
|---|---|
| ✅ NOTES_STRATEGIE.md | Décisions techniques initiales |
| ✅ ARBORESCENCE_POC.md | Structure du monorepo |
| ✅ PLAN_DEV_BACKEND.md | Tâches backend Sprint 0 |
| ✅ PLAN_DEV_FRONTEND.md | Tâches frontend Sprint 0 |
| ✅ PLAN_INFRA.md | Tâches infrastructure Sprint 0 |

---

## 👥 Contributions par Membre

| Membre | Rôle | Contribution Sprint 0 |
|---|---|---|
| **Pablo** | Scrum Master · Lead Back | Architecture FastAPI, API fiches + search, compose.yaml, README |
| **Jérémy** | Lead Frontend | Application Vue.js, pages Home/Search/Upload/Fiche, routing |
| **Adil** | Lead Infra | Dockerfiles, compose.yaml, réseau conteneurs |
| **Khalid** | Technicien Infra | Support infra, tests déploiement |
| **Rayane** | Technicien Infra | Support infra, tests déploiement |

---

## 🎉 Ce qui a bien marché

- **Docker Compose** : La décision de tout containeriser dès le départ a totalement payé. Aucun "ça marche pas sur ma machine".
- **PostgreSQL full-text natif** : Pas besoin d'ElasticSearch pour un POC — la recherche `tsvector/tsquery` est suffisante et simple.
- **FastAPI** : La génération automatique de la doc Swagger a été utile pour itérer vite sans frontend.
- **Vue.js + Vite** : Le hot reload est instantané, très confortable pour le dev frontend.

---

## 🔧 Ce qui doit s'améliorer

- **UI/UX** : L'interface actuelle est fonctionnelle mais pas suffisamment soignée pour une présentation. La charte graphique n'est pas appliquée uniformément.
- **Gestion de projet** : Le backlog et les sprints n'étaient pas formalisés. Corrigé dans ce sprint de documentation.
- **Robustesse de la recherche** : La recherche est basique (sensible à la casse, pas de tolérance aux fautes).
- **Pas de déploiement Proxmox** : L'infra hébergée est le prochain objectif.

---

## 📊 Vélocité Sprint 0

| Métrique | Valeur |
|---|---|
| Durée | ~3 mois (discontinu, ~2 journées de 8h) |
| US livrées | 7 / 7 (100%) |
| Points livrés | ~22 points |
| Points planifiés | ~22 points |
| Story Points / journée | ~11 points |

---

## 🔜 Transition vers Sprint 1

Le Sprint 0 étant terminé, on ouvre le Sprint 1 avec pour objectif la préparation du **retour d'avancée du 14 Avril 2026**.

→ Voir [SPRINT_01.md](SPRINT_01.md)

---

*Rédigé par Pablo (Scrum Master) — Mars 2026*
