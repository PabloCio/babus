# ROADMAP

Cap vivant, jamais une promesse figée. Les dates et les tâches détaillées sont dans [`projet/plan.toml`](projet/plan.toml), affiché par le [tableau de bord](https://pablocio.github.io/babus/tableau-de-bord/). Le périmètre et les priorités sont dans [SPEC.md](SPEC.md).

## Cap

Version finale industrialisée, avec tous ses documents et preuves, au Forum de l'Innovation du **23/06/2027**. Gel proposé le 02/06/2027 (décision Q6).

## Phases

| Phase | Dates | Contenu | Jalon |
|---|---|---|---|
| 1 | 10/12/2026 → 04/03/2027 | CDC sur le modèle 2026-27, dépôt unique et CI, auteur des fiches, rôles et modération, maquettes. Assurée par les M2 : Rayane (B2) est en stage du 14/12 au 26/02 | dépôt D2 le 04/03, suivi N°2 le 11/03 |
| 2 | 01/03 → 15/04/2027 | Votes, historique, recherche avancée, tests de l'API, installation Docker Compose reproductible, premières documentations | dépôt D3 le 15/04, suivi N°3 le 22/04 |
| 3 | 22/04 → 02/06/2027 | Should retenus, RGPD dans l'application, audit de sécurité, tests avec de vrais utilisateurs | gel le 02/06 |
| 4 | 02/06 → 23/06/2027 | Recette et rapport de tests, documentations finales, déploiement public pour le Forum (ADR 002), affiche, répétition de la démonstration | dépôt final le 16/06, Forum le 23/06 |

## Maintenant

Phase 1, après le suivi N°1 du 10/12/2026.

- **Fait** : CDC v1 sur le modèle 2026-27, logo et lien de l'outil, déposés dans OpenInov le 10/12. Backlog MoSCoW dans [SPEC.md](SPEC.md).
- **Reste pour le dépôt D2 du 04/03** : archives .zip de l'application (T49, Adil) et revue technique soldée (T39, Pablo).
- **Répartition** : chaque tâche a un responsable. Pablo prend la gestion, le backend et les dépôts, Jérémy le frontend et l'UI, Adil l'infrastructure et le déploiement. Rayane (B2) est en stage du 14/12 au 26/02 : ses tâches commencent à son retour, le 01/03.

## En attente d'une décision

Non construit tant que l'équipe n'a pas tranché. Liste à jour dans `[[decisions]]` du plan.

| Décision | Ce qui en dépend |
|---|---|
| Q1 : Q&R et flashcards entrent-ils avant le gel ? | stories S20, S21 |
| Q3 : dépôt partiel accepté aux suivis ? | contenu des dépôts D2 et D3 |
| Q4 : modalités du Forum | pitch, stand, démonstration |
| Q6 : gel le 02/06/2027 ? | fin de la phase 3 |
| Q7 : licence du dépôt public | fichier `LICENSE` |
