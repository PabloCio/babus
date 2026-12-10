# 🏁 Sprint 1 — Stabilisation & Démo (Mars → 14 Avril 2026)

**Statut :** ✅ Terminé  
**Début :** 03 Mars 2026  
**Fin / Review :** 14 Avril 2026  
**Objectif :** Transformer le POC brut en une démo propre, documentée et présentable pour la **présentation privée devant le jury (Yan)**.

---

## 🎯 Sprint Goal

> *"À la fin de ce sprint, nous pouvons démontrer devant le jury (présentation privée du 14 Avril) un parcours utilisateur complet (upload → recherche → consultation) sur une interface soignée et cohérente. La documentation de projet doit prouver notre maîtrise technique et notre rigueur Scrum — c'est autant évalué que le code."*

---

## 📋 Sprint Backlog — Plan Initial

| ID | User Story | Responsable | Priorité | Points | Statut |
|---|---|---|---|---|---|
| US-010 | UI cohérente avec charte graphique (bleu #76CCD6, Poppins/Roboto) | Jeremy | 🔴 Must | 5 | ✅ Done |
| US-014 | README professionnel et complet | Pablo (SM) | 🔴 Must | 3 | ✅ Done |
| US-015 | Backlog + Roadmap documentés | Pablo (SM) | 🔴 Must | 3 | ✅ Done |
| US-011 | Doc API markdown (`03_API_REFERENCE.md`) | Pablo | 🔴 Must | 3 | ✅ Done |
| US-013 | Robustesse de la recherche (accents, casse insensible) | Pablo | 🟡 Should | 3 | ❌ Reporté Sprint 2 |
| US-012 | Message de confirmation post-upload + reset formulaire | Jeremy | 🟡 Should | 2 | ✅ Done |
| US-017 | Design responsive (mobile) | Jeremy | 🟡 Should | 3 | ⚠️ Partiel → Sprint 2 |
| US-016 | Page 404 personnalisée | Jeremy | 🟢 Could | 1 | ❌ Reporté Sprint 2 |
| — | Préparer le scénario de démo du 14 Avril | Toute l'équipe | 🔴 Must | 2 | ✅ Done |

**Total plan initial :** 25 points

---

## 📦 Livrables Additionnels (hors scope initial — Epic 3 anticipé)

> L'équipe a décidé en cours de sprint de livrer l'Epic 3 (Authentification V0.5) avec **1 sprint d'avance** sur la planification initiale (prévue Sprint 2). Ce scope-creep positif est documenté ici.

| ID | User Story | Responsable | Points | Statut |
|---|---|---|---|---|
| US-030 | Inscription utilisateur (register + bcrypt) | Pablo | 8 | ✅ Done |
| US-031 | Connexion / Déconnexion (JWT 7j) | Pablo / Jeremy | 5 | ✅ Done |
| US-032 | Profil utilisateur lié au compte | Pablo / Jeremy | 3 | ✅ Done |
| US-034 | Sauvegarde de fiches en favoris (❤️) | Pablo | 3 | ✅ Done |
| US-035 | Page "Mes Favoris" | Jeremy | 2 | ✅ Done |

**Total additionnels :** 21 points

---

## 📊 Bilan de Vélocité

| Métrique | Valeur |
|---|---|
| Points prévus (plan initial) | 25 |
| Points livrés (plan initial) | ~18 (US-010, 011, 012, 014, 015 + démo) |
| Points bonus livrés (hors plan) | 21 (Epic 3 auth + favoris) |
| Points non livrés → Sprint 2 | 7 (US-013, US-016, US-017 partiel) |
| **Total points livrés** | **~35 points** |
| Durée | 6 semaines (~2 journées effectives) |
| Story Points / journée | ~17 points |

---

## 📅 Planning des Journées de Travail (réalisé)

| Date | Contenu | Participants |
|---|---|---|
| 03 Mars 2026 | Kickoff Sprint 1 — Documentation & restructuration Scrum | Pablo |
| ~Mi Mars 2026 | Journée Dev — Auth JWT, Favoris, Polish UI, Recherche | Jeremy + Pablo |
| ~Fin Mars 2026 | Intégration, tests manuels, scénario de démo | Toute l'équipe |
| 14 Avril 2026 | 🎯 **Présentation Privée POC — Jury (Yan)** | Toute l'équipe |

---

## ✅ Critères d'Acceptation — Sprint 1 (bilan)

- [x] L'application tourne avec `docker compose up` sans erreur
- [x] L'UI est cohérente avec la charte graphique (couleur #76CCD6, typographies Poppins/Roboto)
- [x] Le parcours complet (upload → recherche par mot-clé → visualisation) fonctionne sans bug visible
- [x] Le README est professionnel et complet
- [x] Le backlog est à jour et la roadmap est claire
- [x] Un scénario de démo de 10-15 min est préparé
- [ ] La recherche renvoie des résultats pertinents avec des accents et en insensible à la casse *(reporté Sprint 2)*

---

## 🎭 Scénario de Démo (14 Avril — Présentation Privée Jury)

> **Format estimé : 10-15 minutes** (démo technique + présentation du projet)

### Parcours à démontrer

1. **Pitch du projet** (2min)
   - Problème résolu, vision Babbus, public cible
   - Présenter brièvement la stack technique et l'architecture

2. **Gestion de projet** (2min)
   - Montrer le README → preuve de professionnalisme
   - Montrer la ROADMAP → planning réaliste sur 2 ans
   - Montrer le BACKLOG → user stories priorisées
   - Mentionner la Definition of Done et les Conventions Git

3. **Démo : Upload d'une fiche** (2min)
   - Aller sur `/upload`
   - Remplir le formulaire : Titre "Introduction à Linux", Description, Tags : Linux + DevOps
   - Uploader un fichier PDF ou Markdown préparé à l'avance
   - Montrer le message de confirmation (toast vert)

4. **Démo : Recherche** (2min)
   - Aller sur `/recherche`
   - Taper "Linux" dans la barre de recherche → résultats en cartes
   - Filtrer par tag "Linux" → montrer la réactivité

5. **Démo : Visualisation** (1min)
   - Cliquer sur une fiche
   - Montrer le rendu adaptatif (PDF en iframe OU Markdown rendu)

6. **Bonus — Authentification** (2min)
   - Montrer le formulaire d'inscription `/login`
   - Se connecter → profil utilisateur
   - Sauvegarder une fiche en favori ❤️ → page `/favoris`

7. **Perspectives** (2min)
   - Montrer le Milestone 2 (Forum Juin) — ce qu'on préparera
   - Donner une vision de la V1 et V2 (2027-2028)

---

## ⚡ Daily (asynchrone)

Chaque journée de travail, chaque membre partage dans le canal de communication de l'équipe :
- **Ce que j'ai fait** depuis la dernière journée
- **Ce que je vais faire** aujourd'hui
- **Mes blocages** (si applicable)

---

## 📊 Burndown Réel

```
Points restants
46 |████████████████████████████████████████████  (Début Sprint — 25 plan + 21 bonus)
40 |
30 |
20 |████████████  (Mi-sprint — auth en cours, doc faite)
10 |
 7 |███████  (Fin Sprint — 3 US reportées Sprint 2)
 0 |                                               
     03 Mars              Mi-Avril      14 Avril
```

*~35 points livrés sur ~46 engagés (plan + bonus). 7 points reportés Sprint 2.*

---

## 📝 Notes & Décisions du Sprint

| Date | Décision | Impact |
|---|---|---|
| 03/03/2026 | Restructuration complète du /Scrum et /Docs | Documentation professionnelle pour le rendu |
| 03/03/2026 | Décision actée : Monorepo (pas de multi-repo GitLab) | Voir [CONVENTIONS.md](../CONVENTIONS.md) |
| ~Mi-Mars 2026 | Décision d'anticiper Epic 3 (Auth) en Sprint 1 | Auth + favoris livrés avec 1 sprint d'avance sur la roadmap |
| ~Mi-Mars 2026 | US-013 (accents/casse) déprioritisée pour prioriser l'auth | Reportée en Sprint 2, impact mineur pour la démo |
| Avril 2026 | Branches `dev/jerem/scaffold` → Icebox Epic 8 | Features expérimentales documentées, à planifier en Sprint 2 |

---

## 🔁 Rétrospective Sprint 1

### ✅ Ce qui a bien marché

- **Auth livrée en avance** : L'Epic 3 (inscription, connexion, favoris, profil) a été livrée entièrement avec 1 sprint d'avance. Grosse plus-value pour la démo.
- **Docker Compose ultra-stable** : Aucun problème d'environnement, tout le monde travaille avec le même setup.
- **Formalisaton Scrum** : Backlog, Roadmap, DoD, Conventions — la documentation de projet est désormais à un niveau professionnel.
- **Toast notifications** : Système de feedback utilisateur (upload confirmé) fonctionnel et propre.
- **Collaboration fluide** : Répartition claire Pablo (backend/scrum) / Jeremy (frontend) sans blocage.

### 🔧 Ce qui doit s'améliorer

- **US-013 oubliée** : La robustesse de la recherche (accents, casse) n'a pas été traitée malgré sa planification. À ne pas reporter de nouveau.
- **US-016 manquante** : La page 404 est simple (< 2h) et a été oubliée. Règle pour Sprint 2 : les `Could` simples passent en premier si du temps reste.
- **US-017 partielle** : Le responsive est présent sur la grille home mais la navbar mobile n'est pas adaptée. Le travail est à moitié fait.
- **Scope creep non tracé** : L'ajout de l'auth en Sprint 1 n'a pas fait l'objet d'une mise à jour du backlog en temps réel. Il faut mettre à jour les artefacts Scrum le jour même d'une décision.
- **Branches Jérémy non planifiées** : `dev/jerem/scaffold` contient des features (comments, likes, admin) qui ne sont dans aucun document Scrum. Ces branches existent mais ne sont pas intégrées à `main`.

### 💡 Actions pour le prochain sprint

- [ ] US-013, US-016, US-017 en tête du backlog Sprint 2 — ne pas les reporter à nouveau
- [ ] Planifier une session d'équipe pour décider du sort des branches Jérémy (Sprint 2 ou Icebox V1)
- [ ] Mettre à jour le backlog **en temps réel** dès qu'une décision de scope change en cours de sprint
- [ ] Adil : démarrer la VM Proxmox dès le début du Sprint 2 (le déploiement prend du temps)

---

## 🔜 Reporté en Sprint 2 (Avril → Juin)

| US | Description | Raison du report |
|---|---|---|
| US-013 | Robustesse recherche (accents, casse) | Déprioritisé pour auth — priorité haute Sprint 2 |
| US-016 | Page 404 personnalisée | Oubliée — simple, priorité Sprint 2 |
| US-017 | Design responsive mobile complet | Navbar mobile non faite — Sprint 2 |

→ Voir [SPRINT_02.md](SPRINT_02.md)

---

*Sprint animé par Pablo (Scrum Master) — Clôturé le 14 Avril 2026*
