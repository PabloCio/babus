# 🗺️ Roadmap Babbus — Milestones & Planning

> **Contexte :** Projet EPSI M1/M2 sur 2 ans. Rythme de travail : ~8h/mois (1 journée dédiée). Il reste ~18 mois de projet.  
> **Principe** : Planning réaliste basé sur le temps disponible réel, pas sur des ambitions idéales.

---

## ⏱️ Calendrier Global

```
Mars 2026      → Stabilisation POC                        [Sprint 1]
14 Avril 2026  → 🎯 PRÉSENTATION PRIVÉE POC               [Milestone 1]
                  Premier retour d'avancée — Jury interne
Juin 2026      → 🎯 FORUM PUBLIC — POC Avancé             [Milestone 2]
                  Présentation publique avec POC enrichi
Été 2026       → Pause / Documentation / Préparation V1
2027 Jan       → 🔄 JALON 1 — Reprise V1                  [Milestone 3]
2027 Juin      → 🔄 JALON 2 — V1 Core Features            [Milestone 4]
2027 Déc       → 🔄 JALON 3 — V1 Complète                 [Milestone 5]
2028 Juin      → 🏆 FORUM FINAL — Version Industrielle    [Milestone 6]
                  Produit complet : doc utilisateur, doc technique, doc de déploiement
```

---

## ✅ Milestone 1 — Présentation Privée POC (14 Avril 2026) — TERMINÉ

**Nature :** Présentation interne au jury (Yan) — cadre académique  
**Objectif :** Démontrer un POC fonctionnel, documenté et maîtrisé. Prouver la rigueur technique et la gestion de projet.

> **Clôturé le 14 Avril 2026.** Sprint 1 présenté au jury.

### Ce qui a été montré

| # | Livrable | Responsable | Statut |
|---|---|---|---|
| 1 | Site opérationnel (upload + recherche + visualisation) | Pablo / Jeremy | ✅ Done |
| 2 | UI soignée, cohérente avec la charte graphique | Jeremy | ✅ Done |
| 3 | API documentée (Swagger + doc markdown) | Pablo | ✅ Done |
| 4 | README professionnel | Pablo (SM) | ✅ Done |
| 5 | Backlog produit clair et priorisé | Pablo (SM) | ✅ Done |
| 6 | Roadmap & Gestion de projet Scrum formalisée | Pablo (SM) | ✅ Done |
| 7 | Environnement Docker stable (`docker compose up`) | Adil | ✅ Done |
| 8 | Démo live du parcours complet utilisateur | Toute l'équipe | ✅ Done |
| 9 | **BONUS** — Authentification (inscription, connexion, JWT) | Pablo / Jeremy | ✅ Done *(anticipé)* |
| 10 | **BONUS** — Favoris + Page Mes Favoris + Profil | Pablo / Jeremy | ✅ Done *(anticipé)* |

### Sprint dédié
→ Voir [SPRINT_01.md](sprints/SPRINT_01.md)

---

## 🎯 Milestone 2 — Forum Public : POC Avancé (Juin 2026)

**Nature :** Présentation publique devant un jury élargi et des pairs  
**Objectif :** Présenter un POC **nettement enrichi**, déployé sur infrastructure réelle, avec une expérience utilisateur aboutie.

### Fonctionnalités cibles

| Priorité | Feature | Epic | Statut |
|---|---|---|---|
| 🔴 Must | Déploiement sur VM Proxmox (accessible en ligne) | Infra | 🔜 Sprint 2 |
| 🔴 Must | Reverse proxy Nginx (URLs propres, port 80/443) | Infra | 🔜 Sprint 2 |
| 🔴 Must | Authentification basique (inscription / connexion) | Auth | ✅ **Livré Sprint 1** |
| 🔴 Must | Bibliothèque personnelle — Favoris (❤️ sauvegarder une fiche) | Auth | ✅ **Livré Sprint 1** |
| 🔴 Must | Page "Mes Favoris" dans le profil utilisateur | Frontend | ✅ **Livré Sprint 1** |
| 🔴 Must | Recherche robuste (accents, casse insensible) | Backend | ✅ **Livré Sprint 2** (14/06 — + synonymes & domaines) |
| 🟡 Should | Variables d'environnement sécurisées (.env) | Infra | 🔜 Sprint 2 |
| 🟡 Should | Design responsive validé (mobile — navbar) | Frontend | 🔜 Sprint 2 |
| 🟢 Could | Page 404 personnalisée | Frontend | 🔜 Sprint 2 |
| 🟢 Could | CI/CD basique GitLab (lint + build) | DevOps | 🧊 Icebox |

### Prérequis avant ce milestone
- [ ] VM Proxmox provisionnée et accessible SSH (Adil, Khalid, Rayane)
- [ ] Repo migré sur GitLab (organisation ou groupe EPSI)
- [ ] Certificat TLS configuré (HTTPS) ou au minimum HTTP stable

---

## � Milestone 3 — Jalon 1 : Reprise V1 (Janvier 2027)

**Nature :** Premier cours de la session 2027 — reprise du projet  
**Objectif :** Poser les fondations de la V1. Gestion des utilisateurs et rôles complets.

### Fonctionnalités cibles

| Priorité | Feature | Epic |
|---|---|---|
| 🔴 Must | Rôles complets : Lecteur / Contributeur / Validateur / Admin | Auth & Rôles |
| 🔴 Must | Profil utilisateur (avatar, bio, spécialité, contributions) | Utilisateurs |
| 🔴 Must | Tableau de bord admin | Admin |
| 🟡 Should | Éditeur Markdown intégré (in-browser) | Moteur Connaissance |
| 🟡 Should | Historique des contributions par utilisateur | Moteur Connaissance |

---

## 🔄 Milestone 4 — Jalon 2 : V1 Core Features (Juin 2027)

**Nature :** Bilan de mi-parcours 2027  
**Objectif :** Plateforme collaborative fonctionnelle avec workflow de validation et recherche avancée.

### Fonctionnalités cibles

| Priorité | Feature | Epic |
|---|---|---|
| 🔴 Must | Workflow de validation (submit → review → publish) | Validation |
| 🔴 Must | Badge "Fiche Validée" visible | Validation |
| 🔴 Must | Moteur de recherche avancé (filtres multiples, tri) | Moteur Connaissance |
| 🟡 Should | Versioning des fiches (historique des modifications) | Moteur Connaissance |
| 🟡 Should | Module Q&A basique (questions liées à une fiche) | Q&A |

---

## 🔄 Milestone 5 — Jalon 3 : V1 Complète (Décembre 2027)

**Nature :** Fin de la session 2027  
**Objectif :** V1 finalisée avec tous les outils pédagogiques, prête pour la V2.

### Fonctionnalités cibles

| Priorité | Feature | Epic |
|---|---|---|
| 🔴 Must | Module Q&A complet (réponses, génération de fiches) | Q&A |
| 🔴 Must | Flashcards générées automatiquement depuis une fiche | SRS |
| 🔴 Must | Audit de sécurité (XSS, SQLi, RGPD basics) | Sécurité |
| 🟡 Should | Module Veille Technologique | Veille |
| 🟡 Should | Infrastructure K8s sur Proxmox (migration Docker Compose) | Infra |
| 🟢 Could | CI/CD complète GitLab (test + build + deploy) | DevOps |

---

## 🏆 Milestone 6 — Forum Final : Version Industrielle (Juin 2028)

**Nature :** Présentation finale devant jury — **Soutenance de projet**  
**Objectif :** Livrer une version **totalement industrielle** de la plateforme, avec toutes les livrables attendues d'un vrai produit logiciel.

### Fonctionnalités techniques

| Priorité | Feature |
|---|---|
| 🔴 Must | Algorithme SRS complet (Répétition Espacée type Anki/SM-2) |
| 🔴 Must | Quiz thématiques avec score et progression |
| 🔴 Must | Dashboard de progression personnelle |
| 🔴 Must | Application Mobile (React Native — iOS & Android) |
| 🔴 Must | Infrastructure K8s stable sur Proxmox |
| 🔴 Must | Monitoring (Prometheus + Grafana) |
| 🟡 Should | Mode hors-ligne mobile (sync des fiches favorites) |

### 📄 Livrables documentaires obligatoires pour le Forum Final

| Document | Description | Responsable |
|---|---|---|
| **Documentation Utilisateur** | Guide complet d'utilisation pour un non-technicien (personas, parcours, FAQ) | Jeremy + Toute l'équipe |
| **Documentation Technique** | Architecture, stack, ADRs, schéma BDD, API reference complète | Pablo |
| **Documentation de Déploiement** | Procédure step-by-step pour déployer sur toute infrastructure Linux | Adil |
| **Documentation de Sécurité** | Rapport d'audit sécurité, RGPD, plan de sauvegarde | Pablo + Adil |
| **Rapport de Projet** | Bilan du projet (méthodologie, difficultés, résultats, perspectives) | Toute l'équipe |
| **Vidéo de démonstration** | Démo du produit (3-5 min, scénarisée) | Jeremy |

---

## 📊 Vue d'Ensemble Timeline

```
2026 Q1 (Mars)    ████████ POC ✅
2026 Q2 (Avril)   ████████ Sprint 1 → ✅ Présentation privée POC (14 Avril) — TERMINÉ
2026 Q2 (Juin)    ████████ Sprint 2 → 🎯 Forum Public POC Avancé (infra + finitions)
2026 Q3-Q4        ░░░░░░░░ Pause estivale / Documentation
2027 Q1 (Jan)     ████████ 🔄 Jalon 1 — Reprise : Users & Rôles
2027 Q2 (Juin)    ████████ 🔄 Jalon 2 — V1 Core : Validation + Recherche avancée
2027 Q4 (Déc)     ████████ 🔄 Jalon 3 — V1 Complète : Q&A + Flashcards
2028 Q2 (Juin)    ████████ 🏆 FORUM FINAL — Version Industrielle + Toute la doc
```

---

*Roadmap maintenue par Pablo (Scrum Master) — Dernière mise à jour : Avril 2026*
