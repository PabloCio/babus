# Décisions (ADR)

Une ADR enregistre un choix qui engage le projet : le contexte, la décision, ce qu'on a écarté, les conséquences. Elle est **immuable** : pour revenir sur un choix, on écrit une nouvelle ADR qui « remplace NNN ».

Une question encore ouverte ne s'écrit pas ici : elle va dans `[[decisions]]` de [`projet/plan.toml`](https://github.com/PabloCio/babus/blob/main/projet/plan.toml) et s'affiche sur le tableau de bord. Une fois tranchée par l'équipe, elle devient une ADR si elle engage la suite.

Nom des fichiers : `NNN-sujet-court.md`.

| ADR | Date | Décision |
|---|---|---|
| [001](001-github-depot-unique.md) | 10/12/2026 | GitHub remplace GitLab : un dépôt unique et public, avec son tableau de bord |
| [002](002-docker-compose-deploiement-forum.md) | 10/12/2026 | Docker Compose simple, en local jusqu'au Forum, déploiement public pour le Forum |

Les choix d'architecture du POC (monorepo, recherche PostgreSQL, FastAPI, stockage local, noms UUID) sont dans [architecture](../technique/architecture.md), section 5.
