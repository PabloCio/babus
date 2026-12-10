# ADR 001 : GitHub remplace GitLab, un dépôt unique et public

- Date : 10/12/2026
- Statut : acceptée
- Décision du plan : Q5

## Contexte

En 2025-26, le projet vivait sur GitLab, en cours de découpage en plusieurs dépôts (frontend, backend, infra, docs, tests). Le suivi était éclaté entre le dépôt, des fichiers Scrum et des outils externes. Le coach doit pouvoir lire l'outil de gestion sans compte, et les agents doivent trouver le code, la documentation et les tâches au même endroit.

## Décision

Un seul dépôt public sur GitHub, `PabloCio/babus`, qui contient le code, la documentation et la gestion de projet. Le suivi tient dans `projet/plan.toml`, affiché par un tableau de bord publié avec GitHub Pages et modifiable depuis son kanban. Le découpage multi-dépôts est abandonné.

## Écarté

- **Rester sur GitLab** en multi-dépôts : le suivi restait dispersé et le coach avait besoin d'un compte invité.
- **Trello ou un outil externe** pour les tâches : une deuxième source de vérité, illisible pour les agents.

## Conséquences

- Historique repris à neuf : l'historique complet reste sur GitLab, car il contenait des données personnelles et des documents de l'école.
- Le dépôt étant public : aucun secret, aucun nom de famille, aucun document de l'école ni contenu de tiers (voir `AGENTS.md`).
- Le CDC (chapitres 4.2, 7 et 8) désigne GitHub et le tableau de bord comme outils.
