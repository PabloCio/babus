# 📋 Product Backlog — Babbus

> Ce backlog est la **source de vérité** pour toutes les fonctionnalités du projet, priorisées et organisées par épic et milestone.  
> Format des user stories : `En tant que [persona], je veux [action] afin de [bénéfice]`

---

## 🏷️ Légende

| Label | Signification |
|---|---|
| 🔴 Must Have | Bloquant pour le milestone |
| 🟡 Should Have | Important mais non bloquant |
| 🟢 Could Have | Bonus si le temps le permet |
| ⚪ Won't Have (now) | Hors scope actuel |
| ✅ Done | Terminé |
| 🔄 In Progress | En cours |
| 🔜 To Do | Planifié |
| 🧊 Icebox | Pas encore planifié |

| Taille | Points | Estimation |
|---|---|---|
| XS | 1 | < 1h |
| S | 2 | 2-3h |
| M | 3 | 4-6h |
| L | 5 | 1 journée |
| XL | 8 | > 1 journée |

---

## ✅ ÉPIC 0 — POC (Terminé — Mars 2026)

| ID | User Story | Taille | Statut |
|---|---|---|---|
| US-001 | En tant que dev, je veux un environnement Docker Compose local fonctionnel afin de pouvoir développer sans dépendance sur la machine hôte | M | ✅ Done |
| US-002 | En tant qu'utilisateur, je veux accéder à une page d'accueil afin de comprendre le projet et naviguer | M | ✅ Done |
| US-003 | En tant que contributeur, je veux uploader une fiche (PDF, MD, TXT) afin de partager mes connaissances | L | ✅ Done |
| US-004 | En tant qu'utilisateur, je veux rechercher des fiches par mot-clé afin de trouver rapidement une information | L | ✅ Done |
| US-005 | En tant qu'utilisateur, je veux visualiser une fiche selon son type (PDF/MD/TXT) afin de la lire confortablement | M | ✅ Done |
| US-006 | En tant qu'utilisateur, je veux filtrer les fiches par tags prédéfinis afin d'affiner ma recherche | S | ✅ Done |
| US-007 | En tant que contributeur, je veux ajouter un tag libre en plus des tags prédéfinis afin de mieux catégoriser ma fiche | S | ✅ Done |

---

## 🎯 ÉPIC 1 — Polish POC & Démo (Milestone 1 : Présentation Privée 14 Avril 2026)

| ID | User Story | Responsable | Priorité | Taille | Statut |
|---|---|---|---|---|---|
| US-010 | En tant qu'utilisateur, je veux une UI cohérente avec la charte graphique (bleu #76CCD6, Poppins) afin d'avoir une expérience professionnelle | Jeremy | 🔴 Must | L | ✅ Done |
| US-011 | En tant que dev, je veux une API documentée (Swagger + markdown) afin de faciliter l'intégration | Pablo | 🔴 Must | M | ✅ Done |
| US-012 | En tant que visiteur, je veux un message de confirmation après un upload afin de savoir que ma fiche a bien été soumise | Jeremy | 🟡 Should | S | ✅ Done |
| US-013 | En tant qu'utilisateur, je veux que la recherche soit robuste (accents, casse) afin d'obtenir des résultats pertinents | Pablo | 🟡 Should | M | 🔜 To Do |
| US-014 | En tant que membre d'équipe, je veux un README complet afin d'onboarder facilement un nouveau contributeur | Pablo (SM) | 🔴 Must | M | ✅ Done |
| US-015 | En tant que SM, je veux un backlog et une roadmap documentés afin de démontrer la rigueur de gestion de projet | Pablo (SM) | 🔴 Must | M | ✅ Done |
| US-016 | En tant qu'utilisateur, je veux une page 404 personnalisée afin d'avoir une expérience cohérente | Jeremy | 🟢 Could | S | 🔜 To Do |
| US-017 | En tant qu'utilisateur, je veux naviguer sur mobile (design responsive) afin d'accéder au site depuis mon téléphone | Jeremy | 🟡 Should | M | 🔜 To Do |

---

## 🎯 ÉPIC 2 — Infrastructure & Déploiement (Milestone 2 : Forum Public Juin 2026)

| ID | User Story | Responsable | Priorité | Taille | Statut |
|---|---|---|---|---|---|
| US-020 | En tant qu'admin infra, je veux une VM Proxmox provisionnée afin d'héberger l'application | Adil | 🔴 Must | L | 🔜 To Do |
| US-021 | En tant qu'admin infra, je veux un Nginx en reverse proxy afin d'exposer le site sur le port 80 avec des URLs propres | Adil | 🔴 Must | M | 🔜 To Do |
| US-022 | En tant que dev, je veux un fichier `compose.prod.yaml` séparé du dev afin de déployer sans bind-mounts | Adil | 🔴 Must | M | 🔜 To Do |
| US-023 | En tant que dev, je veux que les secrets (BDD, etc.) soient dans un `.env` afin de ne pas les commiter | Adil | 🔴 Must | S | 🔜 To Do |
| US-024 | En tant qu'admin, je veux un `LISEZMOI_DEPLOIEMENT.md` afin que toute l'équipe puisse déployer | Adil | 🟡 Should | M | 🔜 To Do |
| US-025 | En tant que dev, je veux un script de migration initiale de la BDD afin de déployer proprement | Pablo | 🟡 Should | M | 🔜 To Do |

---

## ✅ ÉPIC 3 — Authentification V0.5 (Livré Sprint 1 — Anticipation)

| ID | User Story | Responsable | Priorité | Taille | Statut |
|---|---|---|---|---|---|
| US-030 | En tant que visiteur, je veux pouvoir créer un compte afin de devenir contributeur | Pablo / Jeremy | 🔴 Must | XL | ✅ Done *(anticipé Sprint 1)* |
| US-031 | En tant qu'utilisateur, je veux me connecter / déconnecter afin d'accéder à mes fonctionnalités | Pablo / Jeremy | 🔴 Must | L | ✅ Done *(anticipé Sprint 1)* |
| US-032 | En tant que contributeur connecté, je veux que mes fiches soient liées à mon profil afin de les retrouver | Pablo | 🟡 Should | M | ✅ Done *(anticipé Sprint 1)* |
| US-033 | En tant qu'admin, je veux pouvoir gérer les rôles des utilisateurs afin de modérer la plateforme | Pablo | 🟢 Could | L | 🔜 To Do |
| US-034 | En tant qu'utilisateur connecté, je veux sauvegarder des fiches en favoris (❤️) afin de constituer ma bibliothèque personnelle | Pablo / Jeremy | 🔴 Must | M | ✅ Done *(anticipé Sprint 1)* |
| US-035 | En tant qu'utilisateur connecté, je veux accéder à une page "Mes Favoris" afin de retrouver rapidement les fiches que j'ai sauvegardées | Jeremy | 🔴 Must | S | ✅ Done *(anticipé Sprint 1)* |

---

## 🚀 ÉPIC 4 — Moteur de Connaissances V1 (Jalon 1 & 2 — 2027)

| ID | User Story | Priorité | Taille | Statut |
|---|---|---|---|---|
| US-040 | En tant que contributeur, je veux utiliser un éditeur Markdown intégré afin de créer des fiches directement depuis le navigateur | 🔴 Must | XL | 🧊 Icebox |
| US-041 | En tant qu'utilisateur, je veux voir les fiches paginées (10/page) afin de ne pas avoir une page trop longue | 🔴 Must | S | 🧊 Icebox |
| US-042 | En tant qu'utilisateur, je veux trier les résultats (date, pertinence, populaire) afin d'affiner ma recherche | 🟡 Should | M | 🧊 Icebox |
| US-043 | En tant qu'utilisateur, je veux voir un historique des versions d'une fiche afin de suivre son évolution | 🟢 Could | XL | 🧊 Icebox |
| US-044 | En tant qu'utilisateur, je veux signaler une fiche incorrecte afin d'alerter les modérateurs | 🟡 Should | M | 🧊 Icebox |

---

## 🚀 ÉPIC 5 — Workflow de Validation V1 (Jalon 2 — Juin 2027)

| ID | User Story | Priorité | Taille | Statut |
|---|---|---|---|---|
| US-050 | En tant que contributeur, je veux soumettre une fiche à validation afin qu'elle soit vérifiée avant publication | 🔴 Must | L | 🧊 Icebox |
| US-051 | En tant que validateur, je veux recevoir une notification quand une fiche attend ma review afin de traiter rapidement | 🔴 Must | M | 🧊 Icebox |
| US-052 | En tant que validateur, je veux accept/rejeter/commenter une fiche afin de gérer la qualité du contenu | 🔴 Must | L | 🧊 Icebox |
| US-053 | En tant qu'utilisateur, je veux voir un badge "Validée par un expert" sur les fiches vérifiées afin de jauger la fiabilité | 🟡 Should | S | 🧊 Icebox |

---

## 🏆 ÉPIC 6 — Module SRS / Mémorisation (Jalon 3 + Forum Final — 2027-2028)

| ID | User Story | Priorité | Taille | Statut |
|---|---|---|---|---|
| US-060 | En tant qu'utilisateur, je veux générer des flashcards depuis une fiche afin de mémoriser son contenu | 🔴 Must | XL | 🧊 Icebox |
| US-061 | En tant qu'utilisateur, je veux réviser mes flashcards avec un algorithme de répétition espacée afin d'optimiser ma mémorisation | 🔴 Must | XL | 🧊 Icebox |
| US-062 | En tant qu'utilisateur, je veux faire un quiz sur un thème afin de tester mes connaissances | 🟡 Should | XL | 🧊 Icebox |
| US-063 | En tant qu'utilisateur, je veux voir mon tableau de bord de progression afin de suivre mes apprentissages | 🟡 Should | L | 🧊 Icebox |

---

## 🏆 ÉPIC 7 — Q&A (Jalon 3 — Décembre 2027)

| ID | User Story | Priorité | Taille | Statut |
|---|---|---|---|---|
| US-070 | En tant qu'utilisateur, je veux poser une question liée à une fiche afin d'approfondir ma compréhension | 🔴 Must | L | 🧊 Icebox |
| US-071 | En tant que contributeur, je veux répondre à une question afin d'aider la communauté | 🔴 Must | M | 🧊 Icebox |
| US-072 | En tant que validateur, je veux générer une nouvelle fiche depuis une réponse validée afin d'enrichir la base | 🟡 Should | L | 🧊 Icebox |

---

---

## 🧪 ÉPIC 8 — Expérimentation Frontend (Icebox — origine : branches Jérémy)

> Ces US ont été développées de manière expérimentale sur `origin/dev/jerem/scaffold`.  
> Elles ne sont **pas planifiées** mais leur code existe. À prioriser lors d'un sprint futur.

| ID | User Story | Priorité | Taille | Statut |
|---|---|---|---|---|
| US-080 | En tant qu'admin, je veux un tableau de bord CRUD pour gérer les fiches afin de modérer la plateforme | 🟡 Should | L | 🧊 Icebox |
| US-081 | En tant qu'utilisateur, je veux liker une fiche afin d'exprimer mon appréciation | 🟢 Could | S | 🧊 Icebox |
| US-082 | En tant qu'utilisateur, je veux commenter une fiche afin de partager mes observations | 🟢 Could | M | 🧊 Icebox |
| US-083 | En tant qu'utilisateur, je veux partager un dossier public de fiches via un lien afin de collaborer facilement | 🟢 Could | M | 🧊 Icebox |
| US-084 | En tant qu'utilisateur, je veux voir le nombre de vues d'une fiche afin de mesurer sa popularité | 🟢 Could | S | 🧊 Icebox |
| US-085 | En tant qu'utilisateur, je veux voir un badge "Nouveau" sur les fiches récentes afin de repérer les ajouts | 🟢 Could | XS | 🧊 Icebox |
| US-086 | En tant qu'utilisateur, je veux un mode sombre afin de réduire la fatigue visuelle | 🟢 Could | M | 🧊 Icebox |
| US-087 | En tant qu'utilisateur, je veux un autocomplete sur les tags lors de la recherche afin de trouver plus vite | 🟡 Should | S | 🧊 Icebox |
| US-088 | En tant qu'utilisateur, je veux voir des fiches similaires sur la page d'une fiche afin de découvrir du contenu connexe | 🟡 Should | M | 🧊 Icebox |

---

## 📊 Résumé Backlog

| Milestone | US Total | Must | Should | Could | Done |
|---|---|---|---|---|---|
| ✅ POC (Sprint 0) | 7 | 7 | - | - | 7 |
| ✅ Présentation Privée Avril 2026 (Sprint 1) | 8 | 4 | 3 | 1 | 6 *(+ 5 bonus)* |
| 🎯 Forum Public Juin 2026 (Sprint 2) | 7 | 4 | 2 | 1 | 0 |
| 🔄 Jalons V1 (2027) | 13 | 7 | 4 | 2 | 0 |
| 🏆 Forum Final V2 (2028) | 10 | 4 | 4 | 2 | 0 |
| 🧊 Icebox Expérimentation | 9 | 0 | 3 | 6 | 0 |
| **TOTAL** | **54** | **26** | **16** | **12** | **18** |

> *18 US terminées (dont 5 anticipées de Sprint 2 → livrées en Sprint 1)*

---

*Backlog maintenu par Pablo (Scrum Master) — Dernière mise à jour : Avril 2026*
