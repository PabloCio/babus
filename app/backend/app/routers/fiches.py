import codecs
import os
import uuid
from typing import List
from typing import Optional
from fastapi import APIRouter, Depends, File, Form, HTTPException, Response, UploadFile
from sqlalchemy.orm import Session
from sqlalchemy import text, func

from app.database import get_db
from app.models import Comment, Fiche, FavoriDossierFiche, Like, Report, User
from app.schemas import FicheOut, FichePatch
from app.auth import get_current_contributor, get_current_user, has_role

router = APIRouter(prefix="/fiches", tags=["fiches"])

UPLOADS_DIR = os.getenv("UPLOADS_DIR", "/uploads")
ALLOWED_TYPES = {"pdf", "md", "txt"}
MAX_UPLOAD_MB = 20


def _get_editable(fiche_id: int, user: User, db: Session) -> Fiche:
    """Renvoie la fiche si le membre peut la modifier : son auteur (contributeur) ou un modérateur."""
    fiche = db.query(Fiche).filter(Fiche.id == fiche_id).first()
    if not fiche:
        raise HTTPException(status_code=404, detail="Fiche non trouvée")
    own = fiche.user_id == user.id and has_role(user, "contributeur")
    if not own and not has_role(user, "moderateur"):
        raise HTTPException(status_code=403, detail="Seul l'auteur ou un modérateur peut modifier cette fiche")
    return fiche


def _read_checked(file: UploadFile, ext: str) -> bytes:
    """Lit le fichier en bornant sa taille et vérifie que son contenu correspond à l'extension."""
    limit = MAX_UPLOAD_MB * 1024 * 1024
    data = file.file.read(limit + 1)
    if len(data) > limit:
        raise HTTPException(status_code=413, detail=f"Fichier trop volumineux ({MAX_UPLOAD_MB} Mo maximum)")
    if not data:
        raise HTTPException(status_code=400, detail="Fichier vide")
    if ext == "pdf":
        valid = data.startswith(b"%PDF-")
    else:
        # Markdown et texte : de l'UTF-8 sans octet nul (écarte les binaires renommés).
        try:
            codecs.decode(data, "utf-8")
            valid = b"\x00" not in data
        except UnicodeDecodeError:
            valid = False
    if not valid:
        raise HTTPException(status_code=400, detail=f"Le contenu ne correspond pas à un fichier .{ext}")
    return data


@router.get("", response_model=List[FicheOut])
def list_fiches(
    response: Response,
    page: int = 1,
    limit: int = 20,
    tag: Optional[str] = None,
    domaine: Optional[str] = None,
    type: Optional[str] = None,
    sort: Optional[str] = "date_desc",
    db: Session = Depends(get_db),
):
    q = db.query(Fiche)
    if tag:
        q = q.filter(Fiche.tags.contains([tag]))
    if domaine:
        q = q.filter(Fiche.domaine == domaine)
    if type:
        q = q.filter(Fiche.filetype == type.lower())
    total = q.count()
    offset = (page - 1) * limit
    if sort == "likes_desc":
        likes_sub = (
            db.query(Like.fiche_id, func.count(Like.id).label("lc"))
            .group_by(Like.fiche_id).subquery()
        )
        q = q.outerjoin(likes_sub, Fiche.id == likes_sub.c.fiche_id)
        q = q.order_by(func.coalesce(likes_sub.c.lc, 0).desc())
    elif sort == "date_asc":
        q = q.order_by(Fiche.created_at.asc())
    else:
        q = q.order_by(Fiche.created_at.desc())
    response.headers["X-Total-Count"] = str(total)
    response.headers["Access-Control-Expose-Headers"] = "X-Total-Count"
    return q.offset(offset).limit(limit).all()


@router.get("/tags")
def list_tags(db: Session = Depends(get_db)):
    rows = db.execute(text(
        "SELECT UNNEST(tags) AS tag, COUNT(*) AS cnt FROM fiches GROUP BY tag ORDER BY cnt DESC LIMIT 500"
    )).fetchall()
    return [{"tag": r.tag, "count": r.cnt} for r in rows]


# Ordre canonique d'affichage des domaines (stable, indépendant des volumes).
_DOMAINE_ORDER = [
    "Informatique", "Sciences", "Humanités", "Société & Éco", "Arts & Culture", "Vie pratique",
]


@router.get("/domaines")
def list_domaines(db: Session = Depends(get_db)):
    rows = db.execute(text(
        "SELECT domaine, COUNT(*) AS cnt FROM fiches WHERE domaine IS NOT NULL "
        "GROUP BY domaine"
    )).fetchall()
    counts = {r.domaine: r.cnt for r in rows}
    ordered = [{"domaine": d, "count": counts.pop(d)} for d in _DOMAINE_ORDER if d in counts]
    # Domaines hors liste canonique (uploads divers) ajoutés à la fin.
    ordered += [{"domaine": d, "count": c} for d, c in sorted(counts.items())]
    return ordered


# Déclarée avant /{fiche_id}, sinon « mine » serait lu comme un identifiant.
@router.get("/mine", response_model=List[FicheOut])
def my_fiches(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return db.query(Fiche).filter(Fiche.user_id == user.id).order_by(Fiche.created_at.desc()).all()


@router.get("/{fiche_id}", response_model=FicheOut)
def get_fiche(fiche_id: int, db: Session = Depends(get_db)):
    fiche = db.query(Fiche).filter(Fiche.id == fiche_id).first()
    if not fiche:
        raise HTTPException(status_code=404, detail="Fiche non trouvée")
    fiche.views += 1
    db.commit()
    db.refresh(fiche)
    return fiche


@router.get("/{fiche_id}/similar", response_model=List[FicheOut])
def get_similar(fiche_id: int, db: Session = Depends(get_db)):
    fiche = db.query(Fiche).filter(Fiche.id == fiche_id).first()
    if not fiche or not fiche.tags:
        return []
    return (
        db.query(Fiche)
        .filter(Fiche.id != fiche_id)
        .filter(Fiche.tags.overlap(fiche.tags))
        .order_by(Fiche.created_at.desc())
        .limit(3)
        .all()
    )


@router.post("/upload", response_model=FicheOut, status_code=201)
async def upload_fiche(
    titre: str = Form(...),
    description: str = Form(...),
    tags: str = Form(""),  # CSV côté frontend
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_contributor),
):
    ext = file.filename.rsplit(".", 1)[-1].lower()
    if ext not in ALLOWED_TYPES:
        raise HTTPException(status_code=400, detail=f"Format non supporté : {ext}")

    data = _read_checked(file, ext)
    tags_list = [t.strip() for t in tags.split(",") if t.strip()]

    # Nom de stockage unique (UUID) : évite l'écrasement de fiches existantes
    # portant le même nom et neutralise le path traversal (on ignore le chemin
    # fourni par le client). Le nom d'origine est conservé pour l'affichage.
    original_name = os.path.basename(file.filename)
    stored_name = f"{uuid.uuid4().hex}.{ext}"

    os.makedirs(UPLOADS_DIR, exist_ok=True)
    dest = os.path.join(UPLOADS_DIR, stored_name)
    with open(dest, "wb") as f:
        f.write(data)

    fiche = Fiche(titre=titre, description=description, tags=tags_list,
                  filename=stored_name, original_filename=original_name, filetype=ext,
                  user_id=user.id)
    db.add(fiche)
    db.commit()
    db.refresh(fiche)

    # Mise à jour du tsvector après insertion
    db.execute(
        text("UPDATE fiches SET search_vector = to_tsvector('french', titre || ' ' || description) WHERE id = :id"),
        {"id": fiche.id}
    )
    db.commit()
    db.refresh(fiche)

    return fiche


@router.patch("/{fiche_id}", response_model=FicheOut)
def patch_fiche(fiche_id: int, body: FichePatch, db: Session = Depends(get_db),
                user: User = Depends(get_current_user)):
    fiche = _get_editable(fiche_id, user, db)
    if body.titre is not None:
        fiche.titre = body.titre
    if body.description is not None:
        fiche.description = body.description
    if body.tags is not None:
        fiche.tags = body.tags
    db.commit()
    if body.titre is not None or body.description is not None:
        db.execute(
            text("UPDATE fiches SET search_vector = to_tsvector('french', titre || ' ' || description) WHERE id = :id"),
            {"id": fiche.id}
        )
        db.commit()
    db.refresh(fiche)
    return fiche


@router.delete("/{fiche_id}", status_code=204)
def delete_fiche(fiche_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    fiche = _get_editable(fiche_id, user, db)
    # Les tables liées n'ont pas de suppression en cascade : on les vide d'abord.
    for model in (FavoriDossierFiche, Comment, Like, Report):
        db.query(model).filter(model.fiche_id == fiche_id).delete()
    filepath = os.path.join(UPLOADS_DIR, fiche.filename)
    db.delete(fiche)
    db.commit()
    if os.path.exists(filepath):
        os.remove(filepath)
