# Structure du dépôt

Structure standard d'un dépôt de développement, appliquée à Babbus le 10/12/2026. Le noyau dur est le même pour tout projet, la couche produit s'ajoute pour un logiciel qui a des utilisateurs, le code reste propre au projet. Le script `scripts/check-depot.py`, lancé par `just check` et la CI, vérifie que les fichiers obligatoires existent et que les liens entre fichiers Markdown ne sont pas cassés.

## Principes

- La racine ne contient que des points d'entrée et des configurations. Tout le reste est dans un dossier.
- Une source de vérité par sujet. Les autres fichiers renvoient vers elle, ils ne la recopient pas.
- Vivant ou immuable : les documents vivants (spec, roadmap, architecture) évoluent et ont un propriétaire ; les documents datés ou numérotés (ADR, comptes rendus, preuves, versions publiées) ne se modifient plus, on en ajoute un nouveau.
- Aucun choix n'est définitif, mais toute révision est tracée : une nouvelle ADR qui « remplace NNN ».
- Les agents lisent le dépôt comme les humains : leurs règles d'entrée sont à la racine, courtes, et renvoient vers le reste.

## Racine

| Fichier | Rôle |
|---|---|
| `README.md` | présentation, organisation, démarrage |
| `AGENTS.md`, `CLAUDE.md`, `llms.txt` | règles et points d'entrée des agents |
| `CONTRIBUTING.md` | branches, pull requests, commits, définition de « fait » |
| `SECURITY.md` | signaler une faille, surface, limites connues |
| `CODEOWNERS` | relecteurs par défaut des pull requests |
| `justfile` | les commandes du dépôt, celles que la CI appelle aussi |
| `SPEC.md` | le quoi : stories MoSCoW et invariants |
| `PRODUCT.md` | pour qui, pourquoi |
| `ROADMAP.md` | le cap, les phases, ce qui attend une décision |
| `ARCHITECTURE.md` | la carte du code et la configuration |
| `DOMAIN.md` | le vocabulaire |
| `DESIGN.md` | l'apparence et les gestes |
| `CHANGELOG.md`, `VERSION` | ce qui change, la version courante |

## Dossiers

| Dossier | Rôle |
|---|---|
| `app/` | le code : `backend/`, `frontend/`, configurations Docker |
| `docs/` | la documentation publiée (MkDocs), le tableau de bord, la mémoire du projet : `decisions/`, `gouvernance/`, `contexte/`, `sessions/`, `validation/`, `livrables/` |
| `projet/` | le suivi : `plan.toml`, consignes, livrables non écrits (logo, affiche), historique Scrum 2025-26 |
| `scripts/` | les outils du dépôt |
| `.github/` | CI, publication du site, modèle de pull request |
