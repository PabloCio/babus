from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.models import Fiche, User, Comment, Like
from app.schemas import RoleUpdate, UserOut
from app.auth import get_current_admin

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/stats")
def get_stats(db: Session = Depends(get_db), _=Depends(get_current_admin)):
    total_fiches = db.query(func.count(Fiche.id)).scalar()
    total_users = db.query(func.count(User.id)).scalar()
    total_comments = db.query(func.count(Comment.id)).scalar()
    total_likes = db.query(func.count(Like.id)).scalar()

    types_raw = db.query(Fiche.filetype, func.count(Fiche.id)).group_by(Fiche.filetype).all()
    by_type = {ft: cnt for ft, cnt in types_raw}

    likes_sub = (
        db.query(Like.fiche_id, func.count(Like.id).label("lc"))
        .group_by(Like.fiche_id)
        .subquery()
    )
    top_fiches = (
        db.query(Fiche.id, Fiche.titre, func.coalesce(likes_sub.c.lc, 0).label("likes"))
        .outerjoin(likes_sub, Fiche.id == likes_sub.c.fiche_id)
        .order_by(func.coalesce(likes_sub.c.lc, 0).desc())
        .limit(5)
        .all()
    )

    return {
        "total_fiches": total_fiches,
        "total_users": total_users,
        "total_comments": total_comments,
        "total_likes": total_likes,
        "by_type": by_type,
        "top_fiches": [{"id": r.id, "titre": r.titre, "likes": r.likes} for r in top_fiches],
    }


@router.get("/users", response_model=List[UserOut])
def list_users(db: Session = Depends(get_db), _=Depends(get_current_admin)):
    return db.query(User).order_by(User.username).all()


@router.patch("/users/{user_id}/role", response_model=UserOut)
def set_role(user_id: int, body: RoleUpdate, db: Session = Depends(get_db),
             admin: User = Depends(get_current_admin)):
    # Interdit sur soi-même : il reste ainsi toujours au moins un administrateur.
    if user_id == admin.id:
        raise HTTPException(status_code=400, detail="Impossible de modifier ton propre rôle")
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé")
    user.role = body.role
    db.commit()
    db.refresh(user)
    return user
