# Rapport d'Analyse de Projet : Plateforme de Gestion de Connaissance Éducative

**Date de création du projet :** 18/11/2025
**Établissement :** EPSI-WIS Montpellier (Session 2025-26)
**Niveau :** Projet M1-B1 / M2-SN2
**Alias / Équipe :** Khalid, Adil, Pablo, Rayane, Jérémy

---

## 1. Vision et Proposition de Valeur
**Description courte :** Une web app et application mobile collaborative visant à centraliser des connaissances et des notions vérifiées pour tous les niveaux. 
L'objectif est de valoriser les connaissances techniques dormantes, réduire la redondance des questions, limiter le sur-usage de l'IA générique pour l'apprentissage, et ancrer les connaissances grâce à des outils de mémorisation intégrés (ex. SRS).

### Objectifs Clés :
- **Qualitatifs :** 
  - Limiter le recours à l'IA générique en favorisant une base mutualisée et contextualisée.
  - Améliorer la fiabilité via une relecture par des pairs (experts, ingénieurs).
  - Maintenir une veille technologique continue.
- **Quantitatifs :** 
  - Produire 50 fiches vérifiées dans les 6 premiers mois.
  - Atteindre 100 utilisateurs inscrits (dont 20 contributeurs actifs) en un an.
  - Constater une baisse de l'usage externe de l'IA (type ChatGPT) au profit de la plateforme d'ici 6 mois.

## 2. Public Cible (Personas)
La plateforme est destinée à des profils allant d'un niveau débutant à expert :
- **Apprenants :** Étudiants (BUT, Licence, Master, Ingénieurs), hobbyistes, autodidactes.
- **Profils Juniors/Intermédiaires :** Jeunes diplômés, alternants, techniciens et équipes support.
- **Experts & Formateurs :** Ingénieurs, développeurs, administrateurs système/réseaux, DevOps, enseignants.

## 3. Périmètre Fonctionnel
La solution se distingue des concurrents (Wikipedia, StackOverflow, GitHub) par son aspect progressif, sa structure pédagogique et son système de mémorisation intégré.

### Modules Principaux :
1. **Gestion des utilisateurs :** Rôles spécifiques (Lecteur, Contributeur, Validateur, Admin).
2. **Moteur de connaissances :** Fiches synthétiques par thème/niveau, moteur de recherche plein texte, filtrage.
3. **Contribution & Validation :** Création collaborative (Markdown) avec workflow de modération/relecture par des référents technologiques. Historique et versionning.
4. **Mémorisation & Évaluation :** Génération de fiches de révision (flashcards), quiz, système de Répétition Espacée (SRS - type Anki).
5. **Questions/Réponses (Q/A) :** Possibilité de lier des questions à des fiches ou de générer de nouvelles fiches depuis des réponses.
6. **Veille Technologique :** Rubrique pour actualités et bonnes pratiques organisées par thématique.

## 4. Stack Technique et Architecture

- **Frontend :** HTML5, CSS3, JavaScript. Framework UI (React ou Vue.js), Librairie CSS (TailwindCSS ou Bootstrap).
- **Backend :** API REST en Python (Django / Django REST Framework ou FastAPI).
- **Base de données :** PostgreSQL (ou MariaDB). Capacités de recherche plein texte (PostgreSQL natif ou moteur type MeiliSearch/Elasticsearch).
- **Infrastructure & Hébergement :** 
  - Serveur Linux, Conteneurisation (Docker, orchestration Kubernetes sur Proxmox).
  - Serveur Web/Reverse Proxy : Nginx.
- **DevOps & QA :** Git, GitLab (multi-repo), CI/CD basique.
- **Outil de gestion de projet :** Trello.

## 5. Sécurité et RGPD
- **Sécurité :** HTTPS/TLS, mots de passe hachés/salés (bcrypt/Argon2), sessions/JWT, respect du principe de moindre privilège, filtrages XSS/SQLi/CSRF.
- **RGPD :** Collecte minimaliste ("privacy by design"), politique de confidentialité claire, droit à l'oubli, hébergement UE.

## 6. Charte Graphique et UI
- **Couleur dominante :** Bleu clair `#76CCD6` (RGB 118, 204, 214) pour un aspect SaaS / Tech.
- **Typographie :**
  - Titres : Montserrat Bold / Poppins Bold
  - Texte : Roboto Regular
  - Mise en avant / Boutons : Roboto Medium/Semibold
  - Code/Terminal : Fira Code ou Consolas (Monospace)

## 7. Planification et Phases du Projet (Roadmap)

**Phase 1 : Initialisation & Socle Technique** (Actuelle)
- Déploiement infra : Cluster K8s sur Proxmox.
- CI/CD : Configuration GitLab (dépôts frontend, backend, infra, docs).
- Backend (début) : Module de gestion des identités et rôles.
- Design UX/UI orienté schémas et mind maps.
- **Tâches membres :** Accès LAB Proxmox, VMs Linux, users/SSH, test Nginx, maquettes.

**Phase 2 : Développement du MVP (Cœur de Plateforme)**
- Backend : API de gestion des fiches (Django).
- Frontend : Éditeur de contenu Markdown, intégration workflow validation.
- Recherche : Implémentation du moteur de recherche plein texte / filtres.
- Mise en service initiale : Serveur Linux + Reverse Proxy Nginx.

**Phase 3 : Modules Avancés & Optimisation**
- Développement des outils de mémorisation (SRS, Quiz, Flashcards).
- Création du module de veille technologique.
- Audit de sécurité et application définitive RGPD.

---
**Directives pour l'IA Assistant :**
Ce document sert de référence unifiée sur les intentions fonctionnelles, techniques et conceptuelles de la "Plateforme de Gestion de Connaissance Éducative". Vous devez vous référer à ces contraintes techniques (Stack Python/Django/React, infrastructure K8s), fonctionnelles (Validation par les pairs, module SRS) et de design graphique (Bleu `#76CCD6`, typographies précises) pour toute génération de code ou conception d'architecture future dans le cadre de ce projet.
