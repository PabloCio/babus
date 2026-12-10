#!/usr/bin/env python3
"""Garde-fou de structure : fichiers obligatoires presents, liens Markdown relatifs valides.

Usage : python3 scripts/check-depot.py   (code 1 si un manque ou un lien casse)
Structure de reference : docs/template-depot.md. Bibliotheque standard uniquement.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent

OBLIGATOIRES = [
    # --- Noyau dur ---
    "README.md", "AGENTS.md", "CLAUDE.md", "llms.txt", "CONTRIBUTING.md", "SECURITY.md",
    "CODEOWNERS", "justfile", ".github/workflows/ci.yml",
    # --- Couche produit ---
    "SPEC.md", "PRODUCT.md", "ROADMAP.md", "ARCHITECTURE.md", "DOMAIN.md", "DESIGN.md",
    "CHANGELOG.md", "VERSION",
    # --- Memoire et preuves ---
    "docs/README.md", "docs/template-depot.md", "docs/decisions/README.md",
    "docs/gouvernance/README.md", "docs/contexte/README.md", "docs/sessions/README.md",
    "docs/validation/README.md",
    # --- Suivi ---
    "projet/plan.toml", "projet/consignes/consignes.toml",
]
IGNORES = {"node_modules", ".git", "site", "archives", "sources"}
LIEN = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def markdowns() -> list[Path]:
    return [p for p in RACINE.rglob("*.md") if not IGNORES & set(p.relative_to(RACINE).parts)]


def liens_casses(fichier: Path) -> list[str]:
    erreurs = []
    texte = re.sub(r"```.*?```", "", fichier.read_text(encoding="utf-8"), flags=re.S)
    for cible in LIEN.findall(texte):
        if re.match(r"^[a-z]+:", cible) or cible.startswith("#"):
            continue
        chemin = cible.split("#", 1)[0]
        if chemin and not (fichier.parent / chemin).exists():
            erreurs.append(f"{fichier.relative_to(RACINE)} : lien casse {cible}")
    return erreurs


def main() -> int:
    erreurs = [f"fichier obligatoire absent : {f}" for f in OBLIGATOIRES if not (RACINE / f).exists()]
    for md in markdowns():
        erreurs += liens_casses(md)
    if erreurs:
        print("Structure du depot invalide :", *erreurs, sep="\n  - ", file=sys.stderr)
        return 1
    print(f"Structure du depot valide : {len(OBLIGATOIRES)} fichiers obligatoires, {len(markdowns())} Markdown relus.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
