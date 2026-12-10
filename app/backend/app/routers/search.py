import unicodedata
from typing import List, Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.database import get_db
from app.schemas import FicheOut

router = APIRouter(prefix="/search", tags=["search"])

# Champ de recherche unifié : titre + description + tags + domaine, normalisé
# sans accents ni casse via unaccent()/lower(). Chaque mot saisi doit y
# apparaître comme sous-chaîne (LIKE %mot%) → "demo" ET "demographie" trouvent
# « La démographie ».
_HAYSTACK = (
    "unaccent(lower(coalesce(titre, '') || ' ' || coalesce(description, '') "
    "|| ' ' || coalesce(array_to_string(tags, ' '), '') "
    "|| ' ' || coalesce(domaine, '')))"
)

# Synonymes thématiques : un terme saisi est élargi (OR) à ses équivalents
# présents dans les tags/domaines. Ex. "cyber" → trouve les fiches "Sécurité".
# Clés normalisées (sans accents, minuscules).
_SYNONYMS = {
    "cyber": ["securite", "cybersecurite"],
    "cybersecurite": ["securite"],
    "cybersecu": ["securite"],
    "infosec": ["securite"],
    "maths": ["mathematiques"],
    "math": ["mathematiques"],
    "info": ["informatique"],
    "dev": ["devops", "developpement"],
    "bdd": ["sql", "base de donnees"],
    "db": ["sql", "base de donnees"],
    "container": ["docker", "kubernetes", "conteneur"],
    "conteneur": ["docker", "kubernetes"],
    "web": ["http", "api"],
    "crypto": ["cryptographie"],
    "ia": ["intelligence artificielle"],
}


def _norm(s: str) -> str:
    """Minuscule + suppression des accents (pour matcher les clés de synonymes)."""
    return "".join(
        c for c in unicodedata.normalize("NFD", s.lower())
        if unicodedata.category(c) != "Mn"
    )


@router.get("", response_model=List[FicheOut])
def search_fiches(
    q: Optional[str] = Query(None, description="Termes (sous-chaîne, insensible aux accents et à la casse)"),
    tags: Optional[str] = Query(None, description="Tags séparés par virgule"),
    domaine: Optional[str] = Query(None, description="Domaine macro"),
    db: Session = Depends(get_db),
):
    query = "SELECT * FROM fiches WHERE 1=1"
    params = {}

    if q and q.strip():
        # Multi-mots : chaque mot doit matcher (AND) — l'ordre n'importe pas.
        # Chaque mot est élargi à ses synonymes (OR) pour la correspondance
        # thématique (« cyber » → fiches « Sécurité »).
        for i, word in enumerate(q.strip().split()):
            variants = [word] + _SYNONYMS.get(_norm(word), [])
            ors = []
            for j, variant in enumerate(variants):
                key = f"w{i}_{j}"
                ors.append(f"{_HAYSTACK} LIKE unaccent(lower(:{key}))")
                params[key] = f"%{variant}%"
            query += " AND (" + " OR ".join(ors) + ")"

    if tags:
        tag_list = [t.strip() for t in tags.split(",") if t.strip()]
        if tag_list:
            query += " AND tags && CAST(:tags AS varchar[])"
            params["tags"] = tag_list

    if domaine and domaine.strip():
        query += " AND domaine = :domaine"
        params["domaine"] = domaine.strip()

    # Pertinence : les fiches dont le titre matche remontent en premier,
    # puis tri antéchronologique.
    if q and q.strip():
        query += (
            " ORDER BY (CASE WHEN unaccent(lower(titre)) LIKE unaccent(lower(:full)) "
            "THEN 0 ELSE 1 END), created_at DESC"
        )
        params["full"] = f"%{q.strip()}%"
    else:
        query += " ORDER BY created_at DESC"

    rows = db.execute(text(query), params).mappings().all()
    return [dict(r) for r in rows]
