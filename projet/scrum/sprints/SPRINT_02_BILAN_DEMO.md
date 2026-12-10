# 🎬 Sprint 2 — Bilan préparation Forum Public (POC Avancé)

> Travail accompli pour la **présentation publique de Juin 2026** (Milestone 2 — Forum Public).
> Increment réalisé le **14 juin 2026**. Sert de preuve d'avancement et de référence pour la suite.

---

## 🏷️ Version

| Élément | Valeur |
|---|---|
| **Jalon** | Milestone 2 — Forum Public : **POC Avancé** (Juin 2026) |
| **Version POC** | `poc-v1.0` (build démo) |
| **Version API** | BABUS API `1.0.0` |
| **Commit de référence** | `dd6864f` sur `main` |
| **Stack** | FastAPI · PostgreSQL 16 · Vue 3 / Vite / Tailwind · Docker Compose |

---

## ✅ Ce qui a été livré (increment du 14/06/2026)

### Recherche — `US-013` (Must Have du Sprint 2) ✅

| Capacité | Détail | Validé |
|---|---|---|
| Insensible aux accents et à la casse | `unaccent` + `LIKE` sur titre + description + tags + domaine | `demo`, `démograph`, `PYTHAGORE` → OK |
| Sous-chaîne intelligente | une saisie partielle suffit (`demo` trouve « démographie ») | OK |
| Multi-mots | chaque mot doit matcher (AND), ordre indifférent (`tcp ip`) | OK |
| Correspondance thématique (synonymes) | table curatée : `cyber`→Sécurité, `maths`→Mathématiques, `bdd`→SQL… | `cyber`→11, `maths`→7 |
| Recherche par domaine | `informatique`/`sciences`… remontent tout le domaine | `informatique`→47 |

> Implémentation retenue : `unaccent()` + `LIKE` (substring) plutôt que le dictionnaire `tsvector` french_unaccent envisagé initialement — plus simple, plus tolérant à la saisie partielle, et couvre tous les cas de démo.

### Regroupement par domaine (hors backlog — lisibilité)

| Élément | Détail |
|---|---|
| 6 domaines macro | Informatique (47) · Sciences (30) · Humanités (23) · Société & Éco (15) · Arts & Culture (7) · Vie pratique (7) |
| Backend | colonne `domaine`, endpoint `/fiches/domaines`, filtre sur `/fiches` et `/search` |
| Frontend | pills de filtre par domaine, badge sur les cartes, tags repliés par défaut (129 fiches → 102 tags, illisible sans regroupement) |

### Données de démo « vivantes » (hors backlog — crédibilité)

| Élément | Détail |
|---|---|
| Dates étalées | fiches réparties du **1 mars au 14 juin 2026** (déterministe, idempotent) |
| Engagement | 257 likes · 219 commentaires sur 111/129 fiches · vues réalistes |
| Cohérence | dates des commentaires toujours postérieures à la fiche, jamais après le 14 juin |
| Robustesse | seed déterministe et idempotent — un redémarrage ne casse ni ne reshuffle rien |

### Identité visuelle (hors backlog)

| Élément | Détail |
|---|---|
| Logo | SVG vectoriel (icône swirl), **19 Ko** vs 1,4 Mo en PNG |
| Correctif | texte sorti du SVG (un SVG en `<img>` n'accède pas aux webfonts) → wordmark « BABUS / Deep Dive Data » rendu en vrai HTML Montserrat |
| Favicon | icône seule (lisible en 16px) |
| Nettoyage | 7,7 Mo de vieux PNG supprimés du repo |

---

## 🚧 Limites assumées (frontières POC, pas des bugs)

- **Données factices** : comptes de démo à mot de passe connu et engagement générés au seed → à purger avant un vrai lancement.
- **Seed au démarrage** : pratique pour la démo, mais ce n'est pas un système de migration versionné (Alembic) — voir `US-025`.
- **Synonymes de recherche** : table curatée à la main, ne s'étend pas seule à de nouveaux thèmes.

---

## 📌 Reste à faire pour le Forum Public (cf. SPRINT_02.md)

Déploiement Proxmox + Nginx (`US-020/021`), `.env` secrets (`US-023`), `compose.prod.yaml` (`US-022`), migration initiale (`US-025`), page 404 (`US-016`), responsive mobile (`US-017`).

---

*Bilan rédigé le 14 juin 2026 — Pablo.*
