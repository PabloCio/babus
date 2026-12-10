import datetime
from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.auth import get_current_moderator, get_current_user
from app.database import get_db
from app.models import Fiche, Report, User
from app.schemas import ReportCreate, ReportOut

router = APIRouter(prefix="/reports", tags=["reports"])


@router.post("/fiches/{fiche_id}", status_code=201)
def report_fiche(fiche_id: int, body: ReportCreate, db: Session = Depends(get_db),
                 user: User = Depends(get_current_user)):
    if not db.query(Fiche).filter(Fiche.id == fiche_id).first():
        raise HTTPException(status_code=404, detail="Fiche non trouvée")
    # Un seul signalement ouvert par membre et par fiche : évite l'inondation de la file.
    if db.query(Report).filter(Report.fiche_id == fiche_id, Report.user_id == user.id,
                               Report.resolved_at.is_(None)).first():
        raise HTTPException(status_code=409, detail="Tu as déjà signalé cette fiche")
    db.add(Report(fiche_id=fiche_id, user_id=user.id, motif=body.motif))
    db.commit()
    return {"status": "ok"}


@router.get("", response_model=List[ReportOut])
def open_reports(db: Session = Depends(get_db), _=Depends(get_current_moderator)):
    reports = db.query(Report).filter(Report.resolved_at.is_(None)).order_by(Report.created_at).all()
    return [
        ReportOut(id=r.id, fiche_id=r.fiche_id, fiche_titre=r.fiche.titre, username=r.user.username,
                  motif=r.motif, created_at=r.created_at)
        for r in reports
    ]


@router.post("/{report_id}/dismiss", status_code=204)
def dismiss_report(report_id: int, db: Session = Depends(get_db), _=Depends(get_current_moderator)):
    report = db.query(Report).filter(Report.id == report_id).first()
    if not report:
        raise HTTPException(status_code=404, detail="Signalement non trouvé")
    report.resolved_at = datetime.datetime.utcnow()
    db.commit()
