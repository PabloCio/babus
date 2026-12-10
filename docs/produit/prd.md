# 📘 PRD — Babbus

> ⚠️ **Cadrage branche** — La vision produit (§1-4, §7-10) vaut pour toutes les branches.
> L'inventaire « features en place » (§5) a été établi sur la lignée **`main`** ; sur cette
> branche d'intégration (`dev/integration-scaffold`) le périmètre livré diffère —
> voir [INTEGRATION_SCAFFOLD.md](../archives/integration-scaffold.md) §3.

> **Product Requirements Document** — Document maître produit de la plateforme Babbus.
> Source de vérité du *quoi* et du *pourquoi*. Le *comment* technique est détaillé dans
> [02_ARCHITECTURE.md](../technique/architecture.md) et la revue de l'existant dans
> [06_REVIEW_TECHNIQUE.md](../technique/revue-technique.md).

| Champ | Valeur |
|---|---|
| **Produit** | Babbus |
| **Version du doc** | 1.0 |
| **Statut produit** | POC fonctionnel → préparation Forum Public |
| **Dernière mise à jour** | 8 juin 2026 |
| **Auteur** | Pablo (Scrum Master · Lead Backend) |
| **Établissement** | EPSI-WIS Montpellier — M1-B1 / M2-SN2 (2025-2028) |

---

## 1. Résumé exécutif (le projet en 30 secondes)

**Babbus** est une **plateforme web communautaire de partage de fiches de connaissances**.
N'importe qui peut **consulter et rechercher** des fiches sans compte ; un utilisateur connecté
peut **créer, uploader et mettre à jour** des fiches (PDF, Markdown, TXT) et se constituer une
**bibliothèque personnelle de favoris**.

Le pitch tient en une phrase :

> **Babbus, c'est « Wikipédia rencontre Notion »** — une encyclopédie ouverte que chacun
> consulte librement, doublée d'un espace personnel où chacun dépose et retrouve ses propres notes.

C'est un projet étudiant de fin de cycle (M1/M2), construit sur 2 ans à un rythme volontairement
réaliste (~8 h/mois), avec une exigence de **rendu fonctionnel, propre et déployable**, sans
sur-ingénierie.

---

## 2. L'application et son objectif

### 2.1 Le problème

Le savoir technique des étudiants et professionnels est **dormant et dispersé** : notes éparpillées
entre Drive, Discord et mails, impossibles à retrouver ; mêmes questions reposées en boucle à une IA
générique ; manipulations refaites de zéro ; aucune capitalisation entre les promotions.

### 2.2 La proposition de valeur

| Problème | Réponse Babbus |
|---|---|
| On redemande sans cesse la même chose à l'IA | Fiches **persistantes** et retrouvables à vie |
| Notes dispersées (Drive, Discord, mails) | **Centralisation** dans un espace unique et indexé |
| Impossible de retrouver une manip déjà faite | **Recherche full-text** sur l'ensemble des fiches |
| Le savoir ne circule pas entre promos | **Partage communautaire** ouvert par défaut |
| On oublie les notions apprises il y a 6 mois | **Bibliothèque personnelle** (favoris) |

### 2.3 Objectif produit

Devenir **la base de connaissances de référence** d'une communauté (école, promo, équipe),
en réduisant la dépendance à l'IA générique au profit d'une **base vérifiée par l'usage**
(à terme : votes, vues, favoris), **auto-hébergée** et **respectueuse de la vie privée** (RGPD, Proxmox UE).

### 2.4 Objectifs mesurables

| Horizon | Objectif | Indicateur cible |
|---|---|---|
| Avril 2026 ✅ | Démo POC convaincante | Auth + upload + recherche + favoris fonctionnels |
| **Juin 2026** | Plateforme déployée et utilisable | Déploiement Proxmox public, ≥ 10 fiches réelles |
| Fin 2027 | Adoption communautaire | ≥ 50 fiches, ≥ 50 utilisateurs inscrits |
| 2028 | Maturité produit | Votes, stats avancées, Q&A opérationnels |

---

## 3. Public cible (personas)

Plateforme **généraliste**, toutes disciplines et tous niveaux. Quatre personas guident les priorités :

| Persona | Profil | Besoin clé | Réponse Babbus |
|---|---|---|---|
| 👩‍💻 **Emma**, 22 ans | Étudiante IT | Retrouver une fiche sans réinterroger l'IA | Recherche + import de ses TP |
| 🩺 **Julie**, 25 ans | Étudiante médecine | Stocker et retrouver ses fiches de révision | Upload PDF/MD + recherche |
| 👨‍🔧 **Marc**, 35 ans | Ingénieur / formateur | Partager des références pérennes et à jour | Upload + mise à jour centralisée |
| 🏫 **Christophe**, 45 ans | Enseignant | Capitaliser le savoir entre promos | Base qui s'enrichit d'année en année |

### Rôles utilisateurs

| Rôle | Permissions | État |
|---|---|---|
| **Visiteur** (non connecté) | Consulter, rechercher, lire toutes les fiches | ✅ En place |
| **Contributeur** (connecté) | + Créer / uploader / modifier des fiches, gérer ses favoris | 🟡 Partiel (voir §5) |
| **Admin** | + Gérer les utilisateurs, modérer / supprimer | ❌ À faire (V1) |

---

## 4. Périmètre fonctionnel — vue d'ensemble

| Module | POC (Avr. 26) | Forum (Juin 26) | V1 (2027) | Final (2028) |
|---|:---:|:---:|:---:|:---:|
| Consultation & lecture libre | ✅ | ✅ | ✅ | ✅ |
| Recherche full-text + tags | ✅ | ✅+ | ✅++ | ✅ |
| Upload de fiches (PDF/MD/TXT) | ✅ | ✅ | ✅ | ✅ |
| Éditeur Markdown intégré | ✅ | ✅ | ✅ | ✅ |
| Mise à jour de fiches | ✅ | ✅ | ✅ | ✅ |
| Authentification (JWT) | ✅ | ✅ | ✅+ | ✅ |
| Favoris / bibliothèque perso | 🟡 | ✅ | ✅ | ✅ |
| Profil utilisateur | ✅ | ✅ | ✅ | ✅ |
| Stats globales | ✅ | ✅ | ✅ | ✅ |
| Attribution auteur des fiches | ❌ | 🟡 | ✅ | ✅ |
| Modération / rôle admin | ❌ | ❌ | ✅ | ✅ |
| Votes ⭐ / popularité (vues) | ❌ | ❌ | 🟡 | ✅ |
| Signalement de fiches | ❌ | ❌ | 🟡 | ✅ |
| Q&A liées aux fiches | ❌ | ❌ | 🟡 | ✅ |
| Flashcards / SRS | ❌ | ❌ | ❌ | 🟡 |
| App mobile | ❌ | ❌ | ❌ | 🟡 |

Légende : ✅ livré · 🟡 partiel/prévu · ❌ hors périmètre du jalon · `+` = amélioré

---

## 5. Fonctionnalités EN PLACE (vérifiées dans le code)

> Statut établi par lecture directe du code, pas seulement du backlog.
> ✅ = complet & utilisable · 🟡 = présent mais incomplet · ⚠️ = écart vs doc/backlog.

### 5.1 Consultation & navigation

| Fonctionnalité | Statut | Où |
|---|:---:|---|
| Page d'accueil (hero, stats animées, 3 dernières fiches) | ✅ | [Home.vue](https://github.com/PabloCio/babus/blob/main/app/frontend/src/views/Home.vue) |
| Liste de toutes les fiches | ✅ | `GET /fiches` — [fiches.py](https://github.com/PabloCio/babus/blob/main/app/backend/app/routers/fiches.py) |
| Page fiche avec visionneuse adaptative (PDF `<iframe>` / MD rendu / TXT `<pre>`) | ✅ | [Fiche.vue](https://github.com/PabloCio/babus/blob/main/app/frontend/src/views/Fiche.vue) |
| Sidebar de navigation rétractable + persistante | ✅ | [Sidebar.vue](https://github.com/PabloCio/babus/blob/main/app/frontend/src/components/Sidebar.vue) |
| Notifications toast globales | ✅ | [ToastContainer.vue](https://github.com/PabloCio/babus/blob/main/app/frontend/src/components/ToastContainer.vue) |

### 5.2 Recherche

| Fonctionnalité | Statut | Où |
|---|:---:|---|
| Recherche full-text PostgreSQL (`tsvector`/`to_tsquery`, dictionnaire `french`) | ✅ | [search.py](https://github.com/PabloCio/babus/blob/main/app/backend/app/routers/search.py) |
| Filtrage par tags (opérateur `&&` sur `varchar[]`) | ✅ | [search.py](https://github.com/PabloCio/babus/blob/main/app/backend/app/routers/search.py) |
| Page recherche avec filtres tags cliquables | ✅ | [Search.vue](https://github.com/PabloCio/babus/blob/main/app/frontend/src/views/Search.vue) |
| Modal de recherche rapide **Ctrl/Cmd+K** (debounce, navigation clavier) | ✅ | [SearchModal.vue](https://github.com/PabloCio/babus/blob/main/app/frontend/src/components/SearchModal.vue) |
| Robustesse recherche (accents, casse, caractères spéciaux) | ⚠️ | Fragile — voir review §findings (US-013 à faire) |

### 5.3 Contribution

| Fonctionnalité | Statut | Où |
|---|:---:|---|
| Upload de fichier (PDF/MD/TXT, drag & drop, tags prédéfinis + libres) | ✅ | [Upload.vue](https://github.com/PabloCio/babus/blob/main/app/frontend/src/views/Upload.vue) · `POST /fiches/upload` |
| **Éditeur Markdown intégré** (split-pane, aperçu temps réel) | ✅ ⚠️ | [CreateFiche.vue](https://github.com/PabloCio/babus/blob/main/app/frontend/src/views/CreateFiche.vue) — *backlog le classe « Icebox » alors qu'il est livré* |
| Mise à jour d'une fiche (`PUT /fiches/{id}`) | 🟡 | [fiches.py](https://github.com/PabloCio/babus/blob/main/app/backend/app/routers/fiches.py) — **sans contrôle de propriété** |
| Édition Markdown depuis la page fiche | ✅ | bouton « Modifier » visible si `filetype === 'md'` |
| Seed automatique des fiches depuis `/uploads` au démarrage | ✅ | [main.py](https://github.com/PabloCio/babus/blob/main/app/backend/main.py) (+ `seed.json` optionnel) |

### 5.4 Comptes & favoris

| Fonctionnalité | Statut | Où |
|---|:---:|---|
| Inscription (email + username + password, hash bcrypt) | ✅ | [auth.py](https://github.com/PabloCio/babus/blob/main/app/backend/app/routers/auth.py) |
| Connexion → JWT (7 j) + auto-connexion après inscription | ✅ | [auth.py](https://github.com/PabloCio/babus/blob/main/app/backend/app/routers/auth.py) · [useAuth.js](https://github.com/PabloCio/babus/blob/main/app/frontend/src/composables/useAuth.js) |
| Restauration de session au refresh (`GET /auth/me`) | ✅ | [App.vue](https://github.com/PabloCio/babus/blob/main/app/frontend/src/App.vue) |
| Gardes de navigation (`meta.requiresAuth`) + redirect | ✅ | [main.js](https://github.com/PabloCio/babus/blob/main/app/frontend/src/main.js) |
| Page profil (avatar initiales, infos, actions rapides) | ✅ | [Profil.vue](https://github.com/PabloCio/babus/blob/main/app/frontend/src/views/Profil.vue) |
| Liste « Mes favoris » + retrait | ✅ | [Favoris.vue](https://github.com/PabloCio/babus/blob/main/app/frontend/src/views/Favoris.vue) · `GET`/`DELETE /favoris` |
| **Ajout** d'une fiche aux favoris | ❌ ⚠️ | `POST /favoris/{id}` existe **mais aucune UI ne l'appelle** → favoris non remplissables depuis l'app |
| Stats globales (nb fiches, nb tags) | ✅ | [stats.py](https://github.com/PabloCio/babus/blob/main/app/backend/app/routers/stats.py) |

### 5.5 Infrastructure & outillage

| Fonctionnalité | Statut | Où |
|---|:---:|---|
| Environnement Docker Compose complet (`db` + `backend` + `frontend`) | ✅ | [compose.yaml](https://github.com/PabloCio/babus/blob/main/app/compose.yaml) |
| Création auto du schéma + micro-migrations au démarrage | 🟡 | [main.py](https://github.com/PabloCio/babus/blob/main/app/backend/main.py) — `ALTER TABLE … IF NOT EXISTS` (pas d'Alembic) |
| Documentation API auto (Swagger `/docs`) | ✅ | FastAPI |
| Documentation projet (Vision, Archi, API, Onboarding, Charte) | ✅ | [Docs/](.) |
| Artefacts Scrum (backlog, roadmap, DoD, sprints) | ✅ | [Scrum/](https://github.com/PabloCio/babus/tree/main/projet/scrum) |

> **⚠️ Écarts notables doc ↔ code à corriger :**
> 1. L'**ajout de favoris** n'est pas branché côté UI (fonctionnalité affichée comme livrée).
> 2. L'**éditeur Markdown** est livré mais marqué « Icebox » au backlog.
> 3. L'**attribution des fiches à leur auteur** (US-032, marquée *Done*) **n'existe pas** :
>    le modèle [Fiche](https://github.com/PabloCio/babus/blob/main/app/backend/app/models.py) n'a aucune colonne `user_id`.

---

## 6. Fonctionnalités À AVOIR

Priorisation **MoSCoW**. « Principales » = cœur de valeur attendu pour un produit crédible ;
« Annexes » = confort, différenciation, bonus.

### 6.1 Fonctionnalités PRINCIPALES (cœur de produit)

| # | Fonctionnalité | Priorité | Jalon cible | Pourquoi |
|---|---|:---:|---|---|
| F-01 | **Brancher l'ajout de favoris** (bouton ❤️ sur fiche + carte) | 🔴 Must | Juin 2026 | Boucle favoris actuellement non bouclée |
| F-02 | **Attribuer chaque fiche à son auteur** (FK `user_id` + « Mes fiches ») | 🔴 Must | Juin 2026 | Pré-requis modération, ownership, confiance |
| F-03 | **Contrôle de propriété sur édition/suppression** | 🔴 Must | Juin 2026 | Empêcher la modification des fiches d'autrui |
| F-04 | **Suppression de fiche** (`DELETE` + nettoyage fichier) | 🔴 Must | Juin 2026 | CRUD incomplet aujourd'hui |
| F-05 | **Robustesse recherche** (accents, casse, `websearch_to_tsquery`) | 🔴 Must | Juin 2026 | Évite les 500 sur entrées spéciales (US-013) |
| F-06 | **Assainissement du Markdown rendu** (anti-XSS) | 🔴 Must | Juin 2026 | Faille de sécurité réelle (voir review) |
| F-07 | **Déploiement Proxmox** (compose.prod, Nginx, HTTPS, `.env`) | 🔴 Must | Juin 2026 | Objectif du Forum Public |
| F-08 | **Pagination + tri** des résultats (date / pertinence / popularité) | 🟡 Should | V1 2027 | Passage à l'échelle |
| F-09 | **Rôle admin & modération** (dashboard, gestion users) | 🟡 Should | V1 2027 | Gouvernance de la base |
| F-10 | **Validation des entrées** (taille fichier, MIME réel, mot de passe, email) | 🟡 Should | Juin 2026 | Robustesse & sécurité |
| F-11 | **Suite de tests** (pytest backend, vitest/composants front) + CI | 🟡 Should | V1 2027 | Aucune couverture aujourd'hui |

### 6.2 Fonctionnalités ANNEXES (confort & différenciation)

| # | Fonctionnalité | Priorité | Jalon | Origine |
|---|---|:---:|---|---|
| A-01 | Votes ⭐ (note 1-5) | 🟢 Could | V1 2027 | Backlog Épic 4/qualité |
| A-02 | Compteur de vues / popularité | 🟢 Could | V1 2027 | US-084 |
| A-03 | Signalement de fiche | 🟡 Should | V1 2027 | US-044 |
| A-04 | Likes & commentaires | 🟢 Could | V1+ | US-081/082 |
| A-05 | Autocomplete sur les tags | 🟡 Should | V1 | US-087 |
| A-06 | Fiches similaires (page fiche) | 🟡 Should | V1 | US-088 |
| A-07 | Badge « Nouveau » sur fiches récentes | 🟢 Could | V1 | US-085 |
| A-08 | Mode sombre | 🟢 Could | V1 | US-086 |
| A-09 | Page 404 personnalisée | 🟢 Could | Juin 2026 | US-016 |
| A-10 | Design responsive mobile complet | 🟡 Should | Juin 2026 | US-017 |
| A-11 | Historique des versions d'une fiche | 🟢 Could | V1+ | US-043 |
| A-12 | Partage de dossier public via lien | 🟢 Could | V1+ | US-083 |
| A-13 | Workflow de validation expert | 🟢 Could | V1 2027 | Épic 5 |
| A-14 | Q&A liées aux fiches | 🟢 Could | V1 fin 2027 | Épic 7 |
| A-15 | Flashcards / SRS + tableau de progression | 🟢 Could | 2028 | Épic 6 |
| A-16 | Application mobile | ⚪ Won't (now) | 2028 | Vision long terme |

---

## 7. Exigences non-fonctionnelles

| Catégorie | Exigence |
|---|---|
| **Simplicité d'install** | `git clone` + `docker compose up` suffit, zéro dépendance hôte hormis Docker |
| **Performance** | Recherche < 300 ms sur le volume cible (< 1 000 fiches) via index GIN |
| **Sécurité** | HTTPS/TLS (prod), JWT, bcrypt, moindre privilège, secrets hors dépôt, anti-XSS sur le rendu MD |
| **Confidentialité / RGPD** | Données minimales, hébergement auto UE (Proxmox), droit à l'oubli, consentement |
| **Accessibilité / UX** | Zéro friction : consultation sans compte, contribution en un minimum d'étapes |
| **Maintenabilité** | Monorepo, conventions documentées, migrations versionnées (cible : Alembic) |
| **Portabilité** | 100 % Docker, infra reproductible dev ↔ prod |

---

## 8. Hors périmètre (Non-goals)

- Pas de Kubernetes pour le POC / Forum (Docker Compose suffit).
- Pas de stockage objet externe (S3) tant que le volume tient sur la VM (MinIO en option future).
- Pas d'IA générative intégrée — Babbus est un **anti-pattern volontaire** de l'IA jetable.
- Pas d'app mobile avant la phase finale (2028).
- Pas de modération *a priori* : confiance par défaut, qualité régulée *a posteriori* (votes/signalement).

---

## 9. Roadmap résumée

| Jalon | Date | Objectif |
|---|---|---|
| ✅ POC + Présentation privée | Avril 2026 | Upload, recherche, auth, favoris démontrés |
| 🎯 **Forum Public** | **Juin 2026** | Déploiement Proxmox + fonctionnalités principales F-01→F-07 |
| 🔄 Jalon 1 (V1) | Jan. 2027 | Rôles complets, admin, modération |
| 🔄 Jalon 2 (V1) | Juin 2027 | Votes, stats avancées, recherche avancée |
| 🔄 Jalon 3 (V1) | Déc. 2027 | Q&A, début flashcards |
| 🏆 Forum Final | Juin 2028 | Version industrielle, doc complète |

Détail : [Scrum/ROADMAP.md](https://github.com/PabloCio/babus/blob/main/projet/scrum/ROADMAP.md) · backlog priorisé : [Scrum/BACKLOG.md](https://github.com/PabloCio/babus/blob/main/projet/scrum/BACKLOG.md).

---

## 10. Risques & dépendances

| Risque | Impact | Mitigation |
|---|---|---|
| Rythme faible (~8 h/mois) | Glissement planning | Périmètre Forum réduit aux F-01→F-07 |
| Faille XSS sur rendu Markdown | Sécurité | F-06 prioritaire avant tout déploiement public |
| Secrets commités (`SECRET_KEY` dans compose) | Sécurité | `.env` non commité dès le compose.prod |
| Écarts doc ↔ code | Confiance jury / dette | Réaligner backlog & docs (ce PRD + review) |
| Dépendance infra Proxmox / Nginx | Forum Juin | Lead Infra (Adil) — US-020→025 |

---

*PRD maintenu par Pablo (Scrum Master · Lead Backend). À relire à chaque fin de sprint.*
*Voir aussi : [01_VISION_PROJET.md](vision.md) · [02_ARCHITECTURE.md](../technique/architecture.md) · [03_API_REFERENCE.md](../technique/api.md) · [06_REVIEW_TECHNIQUE.md](../technique/revue-technique.md)*
