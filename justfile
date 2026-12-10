# Recettes du dépôt. `just` sans argument liste les recettes.

default:
    @just --list

# Tout ce qui doit être vert avant un push
check: plan structure docs backend frontend

# Valide projet/plan.toml
plan:
    python3 scripts/plan.py check

# Fichiers obligatoires et liens Markdown
structure:
    python3 scripts/check-depot.py

# Le prochain jalon et ses tâches ouvertes
prochain:
    python3 scripts/plan.py prochain

# Construit le site de documentation et le tableau de bord
docs:
    python3 scripts/plan.py export
    uv run --no-project --with-requirements requirements-docs.txt mkdocs build -d site

# Vérifie que le backend compile
backend:
    python3 -m compileall -q app/backend

# Construit le frontend
frontend:
    cd app/frontend && npm install --no-audit --no-fund && npm run build

# Lance l'application en local
dev:
    cd app && docker compose up --build
