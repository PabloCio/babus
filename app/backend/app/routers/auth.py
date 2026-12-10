from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.schemas import UserRegister, UserLogin, UserOut, TokenOut, UserPatch
from app.auth import hash_password, verify_password, create_access_token, get_current_user, get_current_admin
from app.captcha import generate_captcha, verify_captcha
from app.ratelimit import check_rate

router = APIRouter(prefix="/auth", tags=["auth"])


@router.get("/captcha")
def captcha():
    """Renvoie une question + un token signé à renvoyer tel quel à l'inscription."""
    return generate_captcha()


@router.post("/register", response_model=TokenOut, status_code=201)
def register(body: UserRegister, request: Request, db: Session = Depends(get_db)):
    check_rate(request, "register", limit=5, window=300)
    # Honeypot : si le champ caché est rempli, c'est un bot → on rejette en silence.
    if body.website.strip():
        raise HTTPException(status_code=400, detail="Inscription refusée")
    if not verify_captcha(body.captcha_token, body.captcha_answer):
        raise HTTPException(status_code=400, detail="Captcha incorrect ou expiré")
    if db.query(User).filter(User.email == body.email).first():
        raise HTTPException(status_code=400, detail="Email déjà utilisé")
    if db.query(User).filter(User.username == body.username).first():
        raise HTTPException(status_code=400, detail="Nom d'utilisateur déjà pris")
    user = User(username=body.username, email=body.email, hashed_password=hash_password(body.password))
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"access_token": create_access_token(user.id), "token_type": "bearer"}


@router.post("/login", response_model=TokenOut)
def login(body: UserLogin, request: Request, db: Session = Depends(get_db)):
    check_rate(request, "login", limit=10, window=300)
    user = db.query(User).filter(User.email == body.email).first()
    if not user or not verify_password(body.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Identifiants incorrects")
    return {"access_token": create_access_token(user.id), "token_type": "bearer"}


@router.get("/me", response_model=UserOut)
def me(user: User = Depends(get_current_user)):
    return user


@router.patch("/me", response_model=UserOut)
def update_me(body: UserPatch, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if body.username is not None:
        if db.query(User).filter(User.username == body.username, User.id != user.id).first():
            raise HTTPException(status_code=400, detail="Nom d'utilisateur déjà pris")
        user.username = body.username
    if body.new_password is not None:
        if not body.current_password or not verify_password(body.current_password, user.hashed_password):
            raise HTTPException(status_code=400, detail="Mot de passe actuel incorrect")
        user.hashed_password = hash_password(body.new_password)
    db.commit()
    db.refresh(user)
    return user


@router.get("/admin-only", response_model=UserOut)
def admin_only(user: User = Depends(get_current_admin)):
    return user
