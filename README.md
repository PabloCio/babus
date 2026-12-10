# Babbus

Plateforme EdTech de partage de fiches de connaissances, « Wikipedia rencontre Notion » : chacun dépose ses fiches (PDF, Markdown, TXT), tout le monde peut chercher, consulter, annoter et sauvegarder.

Projet du Cycle d'Innovation Digitale de l'EPSI Montpellier (promotion 2427, sous-groupe 10, année M2B2 2026-27). La version finale est présentée au **Forum de l'Innovation le 23/06/2027**.

- **Tableau de bord** (jalons, tâches, qui fait quoi) : https://pablocio.github.io/babus/tableau-de-bord/
- **Consignes de l'école** (objectif, posture, rôles, évaluation, Forum) : https://pablocio.github.io/babus/tableau-de-bord/#consignes
- **Documentation** : https://pablocio.github.io/babus/

## Organisation du dépôt

| Dossier | Contenu |
|---|---|
| Racine | Les points d'entrée : [`SPEC.md`](SPEC.md) (périmètre et priorités), [`ROADMAP.md`](ROADMAP.md), [`PRODUCT.md`](PRODUCT.md), [`ARCHITECTURE.md`](ARCHITECTURE.md), [`DOMAIN.md`](DOMAIN.md), [`DESIGN.md`](DESIGN.md), [`SECURITY.md`](SECURITY.md), [`CONTRIBUTING.md`](CONTRIBUTING.md), [`CHANGELOG.md`](CHANGELOG.md) |
| [`app/`](app/) | L'application : `backend/` (FastAPI), `frontend/` (Vue 3), `compose.yaml`, contenu de démo |
| [`docs/`](docs/README.md) | La documentation, publiée sur GitHub Pages : livrables écrits, décisions (ADR), gouvernance, comptes rendus, preuves de recette. Index : [`docs/README.md`](docs/README.md) |
| [`projet/`](projet/) | La gestion du projet : `plan.toml` (source unique du suivi), consignes, Scrum, livrables non écrits (logo, affiche) |
| [`scripts/`](scripts/) | Outils du dépôt : `plan.py` lit, valide et exporte le plan ; `check-depot.py` vérifie la structure et les liens |
| [`.github/`](.github/) | Intégration continue et publication du site |

## Démarrer

```bash
cd app && docker compose up --build
```

Frontend sur http://localhost:5173, API sur http://localhost:8000/docs. Détails : [`app/README.md`](app/README.md).

## Suivre et faire avancer le projet

Tout le suivi tient dans [`projet/plan.toml`](projet/plan.toml) : jalons, tâches, responsables, priorités, rendus, décisions. Le tableau de bord l'affiche en kanban, et un membre connecté peut y déplacer les cartes, y attribuer une tâche à une ou plusieurs personnes, ou changer sa priorité : chaque modification devient un commit sur ce fichier.

```bash
python3 scripts/plan.py prochain              # le prochain jalon et ce qui reste à faire
python3 scripts/plan.py taches --qui jeremy   # les tâches d'une personne
python3 scripts/plan.py taches --statut propose --lot cdc   # les tâches du CDC à valider
python3 scripts/plan.py taches --priorite must --ouvertes   # l'indispensable qui reste
just check                                    # tout vérifier avant de pousser
```

Règles de contribution : [`CONTRIBUTING.md`](CONTRIBUTING.md) ; règles des agents : [`AGENTS.md`](AGENTS.md).

## Équipe

Innov-Leads (M2) : Pablo (Scrum Master, backend, infra), Jérémy (frontend, UI/UX), Adil (infra, déploiement), Khalid (infra).
Innov-Member (B2) : Rayane, en stage du 14/12/2026 au 26/02/2027.
