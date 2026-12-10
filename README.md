# Babbus

Plateforme EdTech de partage de fiches de connaissances, « Wikipedia rencontre Notion » : chacun dépose ses fiches (PDF, Markdown, TXT), tout le monde peut chercher, consulter, annoter et sauvegarder.

Projet du Cycle d'Innovation Digitale de l'EPSI Montpellier (promotion 2427, sous-groupe 10, année M2B2 2026-27). La version finale est présentée au **Forum de l'Innovation le 23/06/2027**.

- **Tableau de bord** (jalons, tâches, qui fait quoi) : https://pablocio.github.io/babus/tableau-de-bord/
- **Documentation** : https://pablocio.github.io/babus/

## Organisation du dépôt

| Dossier | Contenu |
|---|---|
| [`app/`](app/) | L'application : `backend/` (FastAPI), `frontend/` (Vue 3), `compose.yaml`, contenu de démo |
| [`docs/`](docs/) | La documentation, publiée sur GitHub Pages, dont les livrables écrits (`docs/livrables/`) |
| [`projet/`](projet/) | La gestion du projet : `plan.toml` (source unique du suivi), consignes, Scrum, livrables non écrits (logo, affiche) |
| [`scripts/`](scripts/) | Outils du dépôt : `plan.py` lit, valide et exporte le plan |
| [`.github/`](.github/) | Intégration continue et publication du site |

## Démarrer

```bash
cd app && docker compose up --build
```

Frontend sur http://localhost:5173, API sur http://localhost:8000/docs. Détails : [`app/README.md`](app/README.md).

## Suivre et faire avancer le projet

Tout le suivi tient dans [`projet/plan.toml`](projet/plan.toml) : jalons, tâches, responsables, rendus, décisions. Le tableau de bord l'affiche en kanban, et un membre connecté peut y déplacer les cartes ou changer le responsable : chaque modification devient un commit sur ce fichier.

```bash
python3 scripts/plan.py prochain              # le prochain jalon et ce qui reste à faire
python3 scripts/plan.py taches --qui jeremy   # les tâches d'une personne
python3 scripts/plan.py taches --statut propose --lot cdc   # les tâches du CDC à valider
python3 scripts/plan.py check                 # valider le plan après une modification
```

Règles de contribution, pour les humains comme pour les agents : [`AGENTS.md`](AGENTS.md).

## Équipe

Pablo (Scrum Master, backend, infra), Jérémy (frontend, UI/UX), Adil (infra, déploiement), Khalid (infra), Rayane.
