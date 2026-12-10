import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Boolean, Index
# ARRAY dialecte PostgreSQL : indispensable pour .contains()/.overlap()
# (le type ARRAY générique de SQLAlchemy ne les implémente pas → 500).
from sqlalchemy.dialects.postgresql import ARRAY, TSVECTOR
from sqlalchemy.orm import relationship
from app.database import Base


class Fiche(Base):
    __tablename__ = "fiches"
    __table_args__ = (Index("idx_fiches_search_vector", "search_vector", postgresql_using="gin"),)

    id = Column(Integer, primary_key=True, index=True)
    titre = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    tags = Column(ARRAY(String), nullable=False, default=[])
    domaine = Column(String(50), nullable=True, index=True)  # domaine macro (regroupe les tags)
    filename = Column(String(255), nullable=False)          # nom de stockage (UUID)
    original_filename = Column(String(255), nullable=True)   # nom d'origine (affichage/téléchargement)
    filetype = Column(String(10), nullable=False)
    views = Column(Integer, nullable=False, default=0)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    search_vector = Column(TSVECTOR)
    # Auteur : le membre qui a déposé la fiche. Vide pour les fiches importées au démarrage.
    user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)

    author = relationship("User", lazy="joined")

    @property
    def auteur(self):
        return self.author.username if self.author else None


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, nullable=False, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False, default="contributeur", server_default="contributeur")
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    dossiers = relationship("FavoriDossier", back_populates="user", cascade="all, delete-orphan")


class FavoriDossier(Base):
    __tablename__ = "favoris_dossiers"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    nom = Column(String(100), nullable=False)
    public = Column(Boolean, nullable=False, default=False)
    share_token = Column(String(36), nullable=True, unique=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    user = relationship("User", back_populates="dossiers")
    fiches = relationship("FavoriDossierFiche", back_populates="dossier", cascade="all, delete-orphan")


class FavoriDossierFiche(Base):
    __tablename__ = "favoris_dossiers_fiches"

    id = Column(Integer, primary_key=True, index=True)
    dossier_id = Column(Integer, ForeignKey("favoris_dossiers.id"), nullable=False)
    fiche_id = Column(Integer, ForeignKey("fiches.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    dossier = relationship("FavoriDossier", back_populates="fiches")


class Comment(Base):
    __tablename__ = "comments"

    id = Column(Integer, primary_key=True, index=True)
    fiche_id = Column(Integer, ForeignKey("fiches.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    contenu = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    user = relationship("User")


class Like(Base):
    __tablename__ = "likes"
    __table_args__ = (Index("uq_likes_fiche_user", "fiche_id", "user_id", unique=True),)

    id = Column(Integer, primary_key=True, index=True)
    fiche_id = Column(Integer, ForeignKey("fiches.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)


class Report(Base):
    """Signalement d'une fiche par un membre, traité après publication par un modérateur."""
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True, index=True)
    fiche_id = Column(Integer, ForeignKey("fiches.id"), nullable=False, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    motif = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    resolved_at = Column(DateTime, nullable=True)  # vide tant que le signalement est ouvert

    fiche = relationship("Fiche")
    user = relationship("User")
