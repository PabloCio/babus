import uuid
from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Fiche, FavoriDossier, FavoriDossierFiche, User
from app.schemas import DossierCreate, DossierOut, DossierPublicOut, FicheAjoutBody, FicheOut
from app.auth import get_current_user

router = APIRouter(prefix="/favoris", tags=["favoris"])


@router.get("/dossiers", response_model=List[DossierOut])
def list_dossiers(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(FavoriDossier).filter(FavoriDossier.user_id == user.id).order_by(FavoriDossier.created_at).all()


@router.post("/dossiers", response_model=DossierOut, status_code=201)
def create_dossier(body: DossierCreate, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    dossier = FavoriDossier(user_id=user.id, nom=body.nom)
    db.add(dossier)
    db.commit()
    db.refresh(dossier)
    return dossier


@router.delete("/dossiers/{dossier_id}", status_code=204)
def delete_dossier(dossier_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    dossier = db.query(FavoriDossier).filter(
        FavoriDossier.id == dossier_id, FavoriDossier.user_id == user.id
    ).first()
    if not dossier:
        raise HTTPException(status_code=404, detail="Dossier introuvable")
    db.delete(dossier)
    db.commit()


@router.get("/dossiers/{dossier_id}/fiches", response_model=List[FicheOut])
def list_fiches(dossier_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    dossier = db.query(FavoriDossier).filter(
        FavoriDossier.id == dossier_id, FavoriDossier.user_id == user.id
    ).first()
    if not dossier:
        raise HTTPException(status_code=404, detail="Dossier introuvable")
    fiche_ids = [f.fiche_id for f in dossier.fiches]
    if not fiche_ids:
        return []
    return db.query(Fiche).filter(Fiche.id.in_(fiche_ids)).all()


@router.post("/dossiers/{dossier_id}/fiches", status_code=201)
def add_fiche(dossier_id: int, body: FicheAjoutBody, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    dossier = db.query(FavoriDossier).filter(
        FavoriDossier.id == dossier_id, FavoriDossier.user_id == user.id
    ).first()
    if not dossier:
        raise HTTPException(status_code=404, detail="Dossier introuvable")
    already = db.query(FavoriDossierFiche).filter(
        FavoriDossierFiche.dossier_id == dossier_id,
        FavoriDossierFiche.fiche_id == body.fiche_id,
    ).first()
    if already:
        raise HTTPException(status_code=409, detail="Fiche déjà dans ce dossier")
    db.add(FavoriDossierFiche(dossier_id=dossier_id, fiche_id=body.fiche_id))
    db.commit()
    return {"status": "ok"}


@router.delete("/dossiers/{dossier_id}/fiches/{fiche_id}", status_code=204)
def remove_fiche(dossier_id: int, fiche_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    entry = db.query(FavoriDossierFiche).filter(
        FavoriDossierFiche.dossier_id == dossier_id,
        FavoriDossierFiche.fiche_id == fiche_id,
    ).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Fiche introuvable dans ce dossier")
    db.delete(entry)
    db.commit()


@router.patch("/dossiers/{dossier_id}/visibility", response_model=DossierOut)
def toggle_visibility(dossier_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    dossier = db.query(FavoriDossier).filter(
        FavoriDossier.id == dossier_id, FavoriDossier.user_id == user.id
    ).first()
    if not dossier:
        raise HTTPException(status_code=404, detail="Dossier introuvable")
    dossier.public = not dossier.public
    if dossier.public and not dossier.share_token:
        dossier.share_token = str(uuid.uuid4())
    db.commit()
    db.refresh(dossier)
    return dossier


@router.get("/public/{token}", response_model=DossierPublicOut)
def get_public_dossier(token: str, db: Session = Depends(get_db)):
    dossier = db.query(FavoriDossier).filter(
        FavoriDossier.share_token == token, FavoriDossier.public == True
    ).first()
    if not dossier:
        raise HTTPException(status_code=404, detail="Dossier introuvable ou non public")
    fiche_ids = [f.fiche_id for f in dossier.fiches]
    fiches = db.query(Fiche).filter(Fiche.id.in_(fiche_ids)).all() if fiche_ids else []
    return DossierPublicOut(id=dossier.id, nom=dossier.nom, fiches=fiches)
