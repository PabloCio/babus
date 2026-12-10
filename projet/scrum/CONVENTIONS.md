# 📐 Conventions Git & Développement — Babbus

> Ces conventions sont la **règle commune** de l'équipe. Les respecter garantit un historique lisible, des revues de code efficaces et un onboarding rapide des nouveaux membres.

---

## 🌿 Stratégie de Branches

Nous utilisons une stratégie simplifiée de **Git Flow** adaptée à notre taille d'équipe.

```
main          ← Production / Milestones validés (ne jamais commit directement)
develop       ← Branche d'intégration continue (branche par défaut)
feat/xxx      ← Développement d'une nouvelle fonctionnalité
fix/xxx       ← Correction d'un bug
docs/xxx      ← Modification documentation uniquement
infra/xxx     ← Travaux infrastructure (Dockerfile, compose, scripts)
chore/xxx     ← Maintenance (dépendances, config, refacto sans impact fonctionnel)
```

### Règles

- **Ne jamais pusher directement sur `main`** — Passer obligatoirement par une MR/PR
- **Partir toujours de `develop`** pour créer une feature branch
- **Merger `develop` dans `main`** uniquement lors d'un milestone validé (Avril, Juin...)
- **Supprimer les branches** après merger (garder le repo propre)

### Exemples

```bash
# Créer une feature branch
git checkout develop
git pull origin develop
git checkout -b feat/authentification-jwt

# Fin de la feature → ouvrir une MR vers develop
git push origin feat/authentification-jwt
```

---

## 📝 Convention de Commits

Nous utilisons le standard **Conventional Commits** (subset simplifié).

```
<type>(<scope>): <description courte en français ou anglais>
```

### Types acceptés

| Type | Usage |
|---|---|
| `feat` | Nouvelle fonctionnalité |
| `fix` | Correction de bug |
| `docs` | Documentation uniquement |
| `style` | Formatage, CSS (sans changement logique) |
| `refactor` | Refactorisation sans ajout de feature ni fix |
| `infra` | Dockerfile, compose, scripts déploiement |
| `chore` | Maintenance, dépendances, configuration |

### Scopes suggérés

`backend` · `frontend` · `db` · `api` · `auth` · `search` · `upload` · `ui` · `docker` · `docs` · `scrum`

### Exemples valides

```
feat(search): ajouter filtrage par tags multiples
fix(backend): corriger la connexion DB au démarrage du conteneur
docs(readme): mettre à jour la section quickstart
infra(docker): ajouter compose.prod.yaml pour le déploiement Proxmox
style(frontend): aligner la navbar avec la charte graphique
chore(deps): mettre à jour FastAPI en 0.115
```

### ❌ Exemples invalides

```
fix bug              ← Trop vague, quel bug ?
update               ← Non informatif
WIP                  ← Ne pas commiter du code non terminé en shared branch
```

---

## 🔀 Process de Merge Request

1. **Ouvrir une MR** depuis la feature branch vers `develop`
2. **Se relire soi-même** en premier : lire le diff complet avant de demander une review
3. **Assigner un reviewer** (au moins 1 membre de l'équipe)
4. **Titre de la MR** = résumé clair de ce qui est fait (pas "fix" ou "update")
5. **Description de la MR** = lister les changements clés et les US associées (ex: `Closes US-030`)
6. **Ne pas merger sa propre MR** (si possible) — faire valider par un pair

---

## 🗂️ Architecture des Fichiers

### Backend (FastAPI)
- Un router = un fichier dans `app/routers/`
- Nommage : `snake_case` pour les fichiers Python
- Modèles SQLAlchemy dans `app/models.py`
- Schémas Pydantic dans `app/schemas.py`

### Frontend (Vue.js)
- Un composant = un fichier `.vue` dans `src/components/`
- Une page = un fichier `.vue` dans `src/views/`
- Nommage : `PascalCase` pour les composants Vue
- Nommage : `camelCase` pour les fonctions JS

---

## 🏗️ Décision : Monorepo vs Multi-repo

**Décision actée : Monorepo** pour toute la durée du projet scolaire.

**Justification :**
- Équipe de 5 personnes avec un rythme de 8h/mois
- État du projet : POC → V1 (pas encore de scaling nécessaire)
- Complexité opérationnelle du multi-repo (pipelines séparées, gestion de versions inter-services) non justifiée
- Facilite l'onboarding : un seul `git clone`, un seul `docker compose up`

**Cette décision est réexaminable en 2027** si le projet atteint un niveau de maturité nécessitant une séparation des cycles de déploiement.

---

## 🔒 Sécurité Git

- **Ne jamais commiter** : `.env`, mots de passe, tokens, clés API, certificats
- **Vérifier le `.gitignore`** avant chaque commit
- Si un secret est accidentellement commité : le changer immédiatement + `git filter-branch` ou `BFG Repo Cleaner`

### Fichiers sensibles à ne jamais commiter

```
.env
.env.*
*.pem
*.key
*.crt
node_modules/
__pycache__/
*.pyc
.venv/
Dev/uploads/         ← Données locales de test
```

---

*Conventions validées par l'équipe — Mars 2026*
