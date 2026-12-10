# Contribuer

Pour les humains comme pour les agents. Les règles propres aux agents sont dans [AGENTS.md](AGENTS.md).

- **Une tâche du plan, une branche** : `<type>/<tNN>-<sujet>`, par exemple `feat/t28-auteur-fiche`. Types : `feat`, `fix`, `docs`, `chore`, `refactor`.
- **Une pull request par tâche**, titre `TNN <type>: <sujet>`. Elle passe la CI et est relue par un autre membre avant la fusion.
- **Commits** en Conventional Commits, en français : `feat(backend): rattache la fiche a son auteur`. Le sujet nomme le changement, 72 caractères au plus.
- **Avant de pousser** : `just check` (ou `python3 scripts/plan.py check` et la construction de l'application).
- **Documents à jour dans la même pull request** que le code : [SPEC.md](SPEC.md) si une story change, [SECURITY.md](SECURITY.md) si une défense change, [CHANGELOG.md](CHANGELOG.md) section « Non publié ».
- **Une tâche est faite** quand son livrable est dans le dépôt, relu par un humain de l'équipe, et que la CI passe.
- **Une question d'équipe** ne se tranche pas dans une pull request : elle va dans `[[decisions]]` de [`projet/plan.toml`](projet/plan.toml).
- **Le kanban** du [tableau de bord](https://pablocio.github.io/babus/tableau-de-bord/) écrit directement sur `main`, seulement dans `projet/plan.toml`. Tout le reste passe par une pull request.
