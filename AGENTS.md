# AGENTS.md : travailler sur Babbus

Ce fichier s'adresse aux agents (Claude Code, Codex, Copilot…) et aux humains. Il dit où sont les choses, comment avancer une tâche et ce qui est interdit.

## Où est quoi

| Besoin | Où |
|---|---|
| Ce qu'il faut faire, pour quand, qui | `projet/plan.toml`, source unique ; lecture rapide : `python3 scripts/plan.py prochain` |
| Le périmètre et les priorités (Must, Should…) | `SPEC.md` ; le cap : `ROADMAP.md` |
| La sécurité, les limites connues | `SECURITY.md` |
| Le vocabulaire | `DOMAIN.md` |
| La carte du code, la configuration | `ARCHITECTURE.md` |
| Pourquoi un choix, qui décide | `docs/decisions/`, `docs/gouvernance/` ; index complet : `docs/README.md` |
| Ce que l'école exige, notre posture | `projet/consignes/consignes.toml` (source, affichée dans l'espace Consignes du tableau de bord) ; `README.md` à côté est généré par `python3 scripts/plan.py consignes` ; les PDF originaux restent hors dépôt |
| Le produit (vision, PRD, charte) | `docs/produit/` |
| L'architecture, l'API | `docs/technique/` |
| Déployer, exploiter | `docs/exploitation/` |
| Les livrables écrits à rendre | `docs/livrables/`, un fichier par document |
| Le code | `app/backend/` (FastAPI, Python 3.11), `app/frontend/` (Vue 3, Vite, Tailwind) |
| Historique Scrum (sprints, backlog) | `projet/scrum/` |

## Prendre et terminer une tâche

Statuts d'une tâche : `propose` (proposée, pas encore validée par l'équipe), `a-faire`, `en-cours`, `bloque`, `fait`. Une tâche a une `priorite` MoSCoW (`must`, `should`, `could`, `wont`, voir `SPEC.md`) et une liste `responsables`, vide ou de plusieurs personnes. Un agent ne valide pas une tâche proposée, ne change pas une priorité et ne s'attribue pas une tâche : c'est l'équipe qui le fait.

1. Choisir une tâche `a-faire` dans `projet/plan.toml` : une `must` avant une `should`, de préférence celle du prochain jalon qui vous est attribuée.
2. Passer son `statut` à `"en-cours"` dans la même branche que le travail.
3. Travailler sur une branche `<type>/<tTT>-<sujet>`, par exemple `docs/t23-installation`. Types : `feat`, `fix`, `docs`, `chore`, `refactor`.
4. Quand c'est fini : `statut = "fait"`, puis `just check`.
5. Ouvrir une pull request dont le titre commence par l'identifiant : `T23 docs: documentation d'installation`. La CI doit être verte.

Une tâche est **faite** quand son livrable existe dans le dépôt (le chemin `livrable` s'il est indiqué), qu'il a été relu par un humain de l'équipe, et que la CI passe.

Une tâche bloquée : `statut = "bloque"` et une ligne de commentaire au-dessus qui dit ce qui bloque. Une question qui demande l'avis de l'équipe va dans `[[decisions]]`, pas dans le code.

## Messages de commit

Conventional Commits en français : `feat(backend): ...`, `docs(livrables): ...`. Le sujet nomme le changement en 72 caractères maximum.

## Interdit

- Publier un secret : mot de passe, clé, `.env`, jeton. Le dépôt est **public**. Les secrets passent par des variables d'environnement, jamais par le code ou la documentation.
- Ajouter un mot de passe par défaut utilisable en production. Les comptes de démo dépendent de `DEMO_PASSWORD`, vide en production.
- Committer les documents de l'école (PDF de consignes, modèle de CDC) : ils vivent dans `projet/consignes/sources/`, ignoré par git.
- Ajouter des supports de cours de tiers dans `app/demo-content/` : seulement des fiches écrites par l'équipe.
- Écrire le nom de famille d'un membre de l'équipe : prénoms uniquement.
- Déposer quoi que ce soit dans OpenInov, ou décider à la place de l'équipe d'une question listée dans `[[decisions]]`.
- Pousser directement sur `main` : tout passe par une pull request. Seule exception : les changements de statut, de responsables, de priorité ou de jalon faits depuis le kanban du tableau de bord, qui commitent `projet/plan.toml` directement.

## Vérifier avant de proposer

```bash
just check                                 # plan, structure, documentation, construction
just dev                                   # l'application démarre
```

Sans `just` : `python3 scripts/plan.py check`, `python3 scripts/check-depot.py`, puis `cd app && docker compose up --build`.
