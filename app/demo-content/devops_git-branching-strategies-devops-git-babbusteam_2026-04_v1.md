# Stratégies de Branches Git — GitFlow, GitHub Flow, Trunk-Based

**Domaine :** DevOps  
**Tags :** DevOps, git  
**Auteur :** BabbusTeam | **Date :** 2026-04 | **Version :** v1

---

> [!abstract] En bref
> Une **stratégie de branches** organise le travail collaboratif sur Git. Les modèles courants (Git Flow, GitHub Flow, trunk-based) arbitrent entre rigueur et vélocité.

## 1. Pourquoi une stratégie de branches ?

Sans convention, plusieurs développeurs sur un même dépôt créent chaos et conflits.  
Une stratégie de branches définit :
- Quelles branches existent et leur rôle
- Comment et quand merger
- Le cycle de vie d'une fonctionnalité

---

## 2. GitFlow

Adapté aux projets avec **versions numérotées et releases planifiées**.

### Branches permanentes

| Branche | Rôle |
|---|---|
| `main` | Code en production (toujours stable) |
| `develop` | Intégration des fonctionnalités en cours |

### Branches temporaires

| Branche | Créée depuis | Mergée dans | Nommage |
|---|---|---|---|
| `feature/*` | develop | develop | feature/mon-ajout |
| `release/*` | develop | main + develop | release/1.2.0 |
| `hotfix/*` | main | main + develop | hotfix/bug-critique |
| `bugfix/*` | develop | develop | bugfix/correction |

### Workflow type

```bash
# Nouvelle fonctionnalité
git checkout develop
git checkout -b feature/ajout-favoris
# ... développement ...
git checkout develop
git merge --no-ff feature/ajout-favoris
git branch -d feature/ajout-favoris

# Release
git checkout -b release/1.2.0 develop
# ... corrections finales ...
git checkout main
git merge --no-ff release/1.2.0
git tag -a v1.2.0 -m "Version 1.2.0"
git checkout develop
git merge --no-ff release/1.2.0
```

---

## 3. GitHub Flow

Adapté aux projets avec **déploiement continu (CD)**.

```
main ────●────────────────────●────────────────→
          \                  /
           feature/login────●  (PR + review + merge)
```

### Règles simples
1. `main` est toujours déployable
2. Toute modification se fait sur une branche nommée
3. Ouvrir une Pull Request tôt pour discussion
4. Merger seulement après review et CI verte
5. Déployer immédiatement après le merge dans main

```bash
git checkout -b feature/search-filters
# ... développement + commits ...
git push origin feature/search-filters
# → Ouvrir une PR sur GitHub
# → Review par un pair
# → CI/CD passe au vert
# → Squash + merge dans main
# → Déploiement automatique
git branch -d feature/search-filters
```

---

## 4. Trunk-Based Development

Adapté aux **équipes matures avec CI/CD très solide**.

- Tout le monde commit directement sur `main` (trunk)
- Branches de features très courtes (< 1 jour)
- Feature flags pour déployer sans activer

```bash
# Commit direct sur main après validation locale
git checkout main
git pull
# ... petite modification ...
git add .
git commit -m "feat: améliorer le score de recherche"
git push
# → CI se déclenche
# → Déploiement auto si CI verte
```

---

## 5. Comparatif

| Critère | GitFlow | GitHub Flow | Trunk-Based |
|---|---|---|---|
| Complexité | Élevée | Faible | Très faible |
| Versions numérotées | Oui | Non | Non |
| CI/CD nécessaire | Non | Recommandé | Obligatoire |
| Équipe taille | Toutes | Petite/Moyenne | Mature |
| Fréquence de déploiement | Planifiée | Continue | Continue |

---

## 6. Conventions de commit (Conventional Commits)

Utilisé dans Babbus :

```
<type>(<scope>): <description>

Types : feat, fix, docs, style, refactor, test, chore, infra
```

```bash
feat(search): ajouter filtrage par tags multiples
fix(auth): corriger l'expiration du token JWT
docs(readme): mettre à jour les instructions d'installation
refactor(api): extraire la logique de pagination
test(fiches): ajouter tests d'intégration upload
chore(deps): mettre à jour fastapi vers 0.136
```

---

## 7. Commandes Git utiles

```bash
# Visualiser le graphe de branches
git log --oneline --graph --all

# Rebase interactif pour nettoyer les commits
git rebase -i HEAD~3

# Cherry-pick un commit spécifique
git cherry-pick a1b2c3d

# Stash — sauvegarder le travail en cours
git stash push -m "travail en cours sur la recherche"
git stash list
git stash pop

# Tags de version
git tag -a v1.0.0 -m "Release 1.0.0"
git push origin v1.0.0
```


## En un schéma

```mermaid
flowchart LR
  A[main] --> B[feature/x]
  B -->|PR + review| A
  A --> C[release / hotfix]
```

> [!tip] Choisir son modèle
> GitHub Flow (simple, déploiement continu) pour le web ; Git Flow (release/hotfix) pour des versions packagées ; trunk-based pour la vélocité maximale avec feature flags.

> [!question] Révision
> - But d'une Pull Request ? → revue et intégration contrôlée d'une branche.
> - Différence Git Flow / GitHub Flow ? → riche en branches versionnées vs flux léger basé sur main.

---

*Fiche Babbus — BabbusTeam — avril 2026*
