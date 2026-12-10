from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Comment, Fiche, Like, User
from app.schemas import CommentCreate, CommentOut, LikeOut
from app.auth import get_current_user, get_current_admin, has_role

router = APIRouter(prefix="/fiches", tags=["comments", "likes"])


# ── Commentaires ──────────────────────────────────────────────────────────────

@router.get("/{fiche_id}/comments", response_model=List[CommentOut])
def list_comments(fiche_id: int, db: Session = Depends(get_db)):
    if not db.query(Fiche).filter(Fiche.id == fiche_id).first():
        raise HTTPException(status_code=404, detail="Fiche non trouvée")
    rows = (
        db.query(Comment, User.username)
        .join(User, User.id == Comment.user_id)
        .filter(Comment.fiche_id == fiche_id)
        .order_by(Comment.created_at.asc())
        .all()
    )
    result = []
    for comment, username in rows:
        result.append(CommentOut(
            id=comment.id,
            fiche_id=comment.fiche_id,
            user_id=comment.user_id,
            username=username,
            contenu=comment.contenu,
            created_at=comment.created_at,
        ))
    return result


@router.post("/{fiche_id}/comments", response_model=CommentOut, status_code=201)
def add_comment(
    fiche_id: int,
    body: CommentCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    if not db.query(Fiche).filter(Fiche.id == fiche_id).first():
        raise HTTPException(status_code=404, detail="Fiche non trouvée")
    if not body.contenu.strip():
        raise HTTPException(status_code=400, detail="Contenu vide")
    comment = Comment(fiche_id=fiche_id, user_id=current_user.id, contenu=body.contenu.strip())
    db.add(comment)
    db.commit()
    db.refresh(comment)
    return CommentOut(
        id=comment.id,
        fiche_id=comment.fiche_id,
        user_id=comment.user_id,
        username=current_user.username,
        contenu=comment.contenu,
        created_at=comment.created_at,
    )


@router.delete("/{fiche_id}/comments/{comment_id}", status_code=204)
def delete_comment(
    fiche_id: int,
    comment_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    comment = db.query(Comment).filter(
        Comment.id == comment_id, Comment.fiche_id == fiche_id
    ).first()
    if not comment:
        raise HTTPException(status_code=404, detail="Commentaire non trouvé")
    if comment.user_id != current_user.id and not has_role(current_user, "moderateur"):
        raise HTTPException(status_code=403, detail="Action non autorisée")
    db.delete(comment)
    db.commit()


# ── Likes ─────────────────────────────────────────────────────────────────────

@router.post("/{fiche_id}/like", response_model=LikeOut)
def toggle_like(
    fiche_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    if not db.query(Fiche).filter(Fiche.id == fiche_id).first():
        raise HTTPException(status_code=404, detail="Fiche non trouvée")
    existing = db.query(Like).filter(
        Like.fiche_id == fiche_id, Like.user_id == current_user.id
    ).first()
    if existing:
        db.delete(existing)
        db.commit()
        liked = False
    else:
        db.add(Like(fiche_id=fiche_id, user_id=current_user.id))
        db.commit()
        liked = True
    count = db.query(Like).filter(Like.fiche_id == fiche_id).count()
    return LikeOut(fiche_id=fiche_id, liked=liked, like_count=count)


@router.get("/{fiche_id}/like", response_model=LikeOut)
def get_like_status(
    fiche_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    liked = db.query(Like).filter(
        Like.fiche_id == fiche_id, Like.user_id == current_user.id
    ).first() is not None
    count = db.query(Like).filter(Like.fiche_id == fiche_id).count()
    return LikeOut(fiche_id=fiche_id, liked=liked, like_count=count)
