import re
from datetime import datetime
from typing import List, Literal, Optional
from pydantic import BaseModel, EmailStr, Field, field_validator


# ── Fiches ───────────────────────────────────────────────────────────────────

class FicheBase(BaseModel):
    titre: str
    description: str
    tags: List[str] = []
    domaine: Optional[str] = None


class FicheCreate(FicheBase):
    filename: str
    filetype: str


class FicheOut(FicheBase):
    id: int
    filename: str
    original_filename: Optional[str] = None
    filetype: str
    views: int = 0
    created_at: datetime
    user_id: Optional[int] = None
    auteur: Optional[str] = None

    class Config:
        from_attributes = True


# ── Auth ──────────────────────────────────────────────────────────────────────

class UserRegister(BaseModel):
    username: str = Field(min_length=3, max_length=30)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    captcha_token: str
    captcha_answer: str
    # Honeypot : champ invisible côté UI ; rempli uniquement par les bots.
    website: str = ""

    @field_validator("username")
    @classmethod
    def username_charset(cls, v: str) -> str:
        if not re.fullmatch(r"[A-Za-z0-9_.-]+", v):
            raise ValueError("Le nom d'utilisateur ne peut contenir que lettres, chiffres, . _ -")
        return v

    @field_validator("password")
    @classmethod
    def password_strength(cls, v: str) -> str:
        if not (re.search(r"[A-Za-z]", v) and re.search(r"\d", v)):
            raise ValueError("Le mot de passe doit contenir au moins une lettre et un chiffre")
        return v


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: int
    username: str
    email: str
    role: str

    class Config:
        from_attributes = True


class RoleUpdate(BaseModel):
    role: Literal["lecteur", "contributeur", "moderateur", "admin"]


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserPatch(BaseModel):
    username: str | None = None
    current_password: str | None = None
    new_password: str | None = None


# ── Favoris ───────────────────────────────────────────────────────────────────

class DossierCreate(BaseModel):
    nom: str


class DossierOut(BaseModel):
    id: int
    nom: str
    public: bool
    share_token: str | None
    created_at: datetime

    class Config:
        from_attributes = True


class DossierPublicOut(BaseModel):
    id: int
    nom: str
    fiches: List[FicheOut] = []

    class Config:
        from_attributes = True


class FicheAjoutBody(BaseModel):
    fiche_id: int


class FichePatch(BaseModel):
    titre: str | None = None
    description: str | None = None
    tags: List[str] | None = None


# ── Comments ──────────────────────────────────────────────────────────────────

class CommentCreate(BaseModel):
    contenu: str


class CommentOut(BaseModel):
    id: int
    fiche_id: int
    user_id: int
    username: str
    contenu: str
    created_at: datetime

    class Config:
        from_attributes = True


# ── Likes ─────────────────────────────────────────────────────────────────────

class LikeOut(BaseModel):
    fiche_id: int
    liked: bool
    like_count: int


# ── Signalements ─────────────────────────────────────────────────────────────

class ReportCreate(BaseModel):
    motif: str = Field(min_length=5, max_length=500)

    @field_validator("motif", mode="before")
    @classmethod
    def strip_motif(cls, v):
        return v.strip() if isinstance(v, str) else v


class ReportOut(BaseModel):
    id: int
    fiche_id: int
    fiche_titre: str
    username: str
    motif: str
    created_at: datetime
