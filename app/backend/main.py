import os
import json
import re
import hashlib
import datetime
from contextlib import asynccontextmanager
from fastapi import FastAPI
from sqlalchemy import text
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.database import Base, SessionLocal, engine
from app.routers import fiches, search, auth, favoris, comments, admin, reports
from app.models import User, Fiche, Comment, Like
from app.auth import hash_password


# ── Seed automatique depuis /uploads (porté de main) ──────────────────────────
# Au démarrage, toute fiche présente dans /uploads et absente de la BDD est
# importée. Les métadonnées (titre/description/tags) viennent de seed.json si
# présent, sinon sont déduites du nom de fichier.

_DOMAIN_TO_TAG = {
    "reseau": "Réseau", "linux": "Linux", "secu": "Sécurité", "devops": "DevOps",
    "sys": "Système", "systeme": "Système", "intro": "Système", "algo": "Algorithmique",
}

# Domaine macro (regroupe les tags pour l'affichage). Déduit du préfixe du
# nom de fichier (« algo_… », « bio_… »). 6 domaines, cf. /fiches/domaines.
_PREFIX_TO_DOMAINE = {
    "algo": "Informatique", "reseau": "Informatique", "devops": "Informatique",
    "secu": "Informatique", "sys": "Informatique", "systeme": "Informatique",
    "intro": "Informatique", "doc": "Informatique",
    "bio": "Sciences", "physique": "Sciences", "maths": "Sciences",
    "chimie": "Sciences", "astro": "Sciences", "environnement": "Sciences",
    "histoire": "Humanités", "geo": "Humanités", "geopolitique": "Humanités",
    "philo": "Humanités", "litterature": "Humanités", "mythologie": "Humanités",
    "langues": "Humanités",
    "eco": "Société & Éco", "gestion": "Société & Éco", "droit": "Société & Éco",
    "socio": "Société & Éco", "psycho": "Société & Éco",
    "cinema": "Arts & Culture", "art": "Arts & Culture", "musique": "Arts & Culture",
    "photo": "Arts & Culture",
    "cuisine": "Vie pratique", "sport": "Vie pratique", "sante": "Vie pratique",
    "secours": "Vie pratique",
}

# Fenêtre de dates de démo : fiches étalées de mars au 14 juin 2026.
_DEMO_DATE_START = datetime.datetime(2026, 3, 1)
_DEMO_DATE_END = datetime.datetime(2026, 6, 14, 18, 0, 0)
_DEMO_SPAN_MIN = int((_DEMO_DATE_END - _DEMO_DATE_START).total_seconds() // 60)


def _domaine_for(filename: str):
    return _PREFIX_TO_DOMAINE.get(filename.split("_", 1)[0].lower())


def _stable_offset(key: str, modulo: int) -> int:
    """Entier déterministe dans [0, modulo) dérivé d'une clé (hash stable)."""
    return int(hashlib.sha1(key.encode("utf-8")).hexdigest(), 16) % max(modulo, 1)


def _fake_date_for(filename: str) -> datetime.datetime:
    """Date de création factice, stable et étalée sur la fenêtre de démo."""
    return _DEMO_DATE_START + datetime.timedelta(minutes=_stable_offset(filename, _DEMO_SPAN_MIN))


def _title_from_filename(filename: str) -> str:
    stem = os.path.splitext(filename)[0].replace("_", " ").replace("-", " ").strip()
    stem = re.sub(r"\s{2,}", " ", stem)
    return stem[:255] if stem else filename[:255]


def _load_seed_manifest(uploads_dir: str) -> dict:
    """Lit /uploads/seed.json si présent : {defaults:{description}, files:[{filename,titre,description,tags}]}."""
    path = os.path.join(uploads_dir, "seed.json")
    if not os.path.exists(path):
        return {"defaults": {}, "files": []}
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict):
            return {"defaults": {}, "files": []}
        data.setdefault("defaults", {})
        data.setdefault("files", [])
        return data
    except Exception as e:
        print(f"[seed] WARNING: cannot read seed.json: {e}")
        return {"defaults": {}, "files": []}


def _seed_fiches_from_uploads(uploads_dir: str):
    """Crée une fiche pour chaque fichier de /uploads pas encore en base (idempotent)."""
    allowed = {"pdf", "md", "txt"}
    manifest = _load_seed_manifest(uploads_dir)
    defaults = manifest.get("defaults") or {}
    manifest_by_filename = {
        (f.get("filename") or "").strip(): f
        for f in (manifest.get("files") or [])
        if isinstance(f, dict) and (f.get("filename") or "").strip()
    }

    try:
        filenames_on_disk = [
            f for f in os.listdir(uploads_dir)
            if os.path.isfile(os.path.join(uploads_dir, f))
        ]
    except FileNotFoundError:
        return

    candidates = [
        (f, f.rsplit(".", 1)[-1].lower())
        for f in filenames_on_disk
        if "." in f and f.rsplit(".", 1)[-1].lower() in allowed
    ]
    if not candidates:
        print(f"[seed] No seed files found in {uploads_dir!r}")
        return

    db = SessionLocal()
    try:
        existing = {r[0] for r in db.execute(text("SELECT filename FROM fiches")).fetchall()}
        imported = 0
        for filename, ext in candidates:
            if filename in existing:
                continue
            meta = manifest_by_filename.get(filename) or {}
            titre = (meta.get("titre") or "").strip() or _title_from_filename(filename)
            description = (meta.get("description") or "").strip() \
                or (defaults.get("description") or "Import automatique (seed)").strip()
            tags = meta.get("tags") if isinstance(meta.get("tags"), list) else []
            tags = [str(t).strip() for t in tags if str(t).strip()]
            if not tags:
                inferred = _DOMAIN_TO_TAG.get(filename.split("_", 1)[0].lower())
                tags = [inferred] if inferred else []

            fiche_id = db.execute(
                text(
                    """
                    INSERT INTO fiches (titre, description, tags, domaine, filename, original_filename, filetype, views, created_at)
                    VALUES (:titre, :description, CAST(:tags AS varchar[]), :domaine, :filename, :original_filename, :filetype, 0, :created_at)
                    RETURNING id
                    """
                ),
                {"titre": titre[:255], "description": description, "tags": tags,
                 "domaine": _domaine_for(filename),
                 "filename": filename, "original_filename": filename, "filetype": ext,
                 "created_at": _fake_date_for(filename)},
            ).scalar()
            db.execute(
                text("UPDATE fiches SET search_vector = to_tsvector('french', titre || ' ' || description) WHERE id = :id"),
                {"id": fiche_id},
            )
            imported += 1
        db.commit()
        print(f"[seed] Found {len(candidates)} file(s), imported {imported} new fiche(s).")
    finally:
        db.close()


def _seed_demo_users_and_engagement():
    """Crée des comptes de démo + commentaires + likes pour une démo vivante.

    Idempotent : on ne crée un compte que si son email est absent, et on ne
    pose commentaires/likes que si les tables sont vides.
    """
    import random

    demo_password = os.getenv("DEMO_PASSWORD", "")
    if not demo_password:
        print("[seed] DEMO_PASSWORD absent : comptes de demo non crees.")
        return
    demo_users = [
        ("admin", "admin@babus.fr", demo_password, "admin"),
        ("marie.dupont", "marie@babus.fr", demo_password, "contributeur"),
        ("lucas.martin", "lucas@babus.fr", demo_password, "contributeur"),
        ("sofia.lopez", "sofia@babus.fr", demo_password, "contributeur"),
        ("thomas.bernard", "thomas@babus.fr", demo_password, "contributeur"),
    ]
    comments_pool = [
        "Super clair, merci pour le partage !",
        "Exactement ce que je cherchais pour réviser.",
        "Très bonne synthèse, à recommander.",
        "Le tableau récapitulatif est parfait.",
        "Ça m'a beaucoup aidé pour mon exam, merci.",
        "Bien expliqué, même pour un débutant.",
        "Pile ce qu'il me fallait, top !",
        "Je rajouterais juste un exemple, mais c'est nickel.",
        "Excellente fiche, claire et concise.",
        "Merci, je garde ça en favori.",
        "Très utile, bien structuré.",
        "Parfait pour une révision rapide.",
    ]

    db = SessionLocal()
    try:
        users = []
        for username, email, password, role in demo_users:
            u = db.query(User).filter(User.email == email).first()
            if not u:
                u = User(username=username, email=email,
                         hashed_password=hash_password(password), role=role)
                db.add(u)
            users.append(u)
        db.commit()
        for u in users:
            db.refresh(u)

        fiche_ids = [r[0] for r in db.execute(text("SELECT id FROM fiches")).fetchall()]
        if not fiche_ids:
            return

        rng = random.Random(42)

        # Likes — top-up idempotent : on complète sans dupliquer (l'index unique
        # uq_likes_fiche_user garantit l'unicité, on filtre en amont pour éviter
        # les rollbacks). Chaque user « aime » 15 à 35 fiches.
        existing_likes = {
            (r[0], r[1]) for r in db.execute(text("SELECT fiche_id, user_id FROM likes")).fetchall()
        }
        for u in users:
            liked = rng.sample(fiche_ids, k=min(len(fiche_ids), rng.randint(15, 35)))
            for fid in liked:
                if (fid, u.id) not in existing_likes:
                    db.add(Like(fiche_id=fid, user_id=u.id))
                    existing_likes.add((fid, u.id))
        db.commit()

        # Commentaires — couverture cible ~55 % des fiches. Top-up : on ne
        # commente que les fiches qui n'en ont aucun (idempotent au redémarrage).
        commented_fiches = {
            r[0] for r in db.execute(text("SELECT DISTINCT fiche_id FROM comments")).fetchall()
        }
        target = rng.sample(fiche_ids, k=min(len(fiche_ids), int(len(fiche_ids) * 0.55)))
        for fid in target:
            if fid in commented_fiches:
                continue
            for _ in range(rng.randint(1, 3)):
                u = rng.choice(users)
                db.add(Comment(fiche_id=fid, user_id=u.id,
                               contenu=rng.choice(comments_pool)))
        db.commit()

        # Quelques vues pour un rendu réaliste.
        if db.execute(text("SELECT COALESCE(SUM(views),0) FROM fiches")).scalar() == 0:
            for fid in fiche_ids:
                db.execute(text("UPDATE fiches SET views = :v WHERE id = :id"),
                           {"v": rng.randint(5, 250), "id": fid})
            db.commit()

        print(f"[seed] Demo users/engagement ready ({len(users)} users).")
    finally:
        db.close()


def _seed_demo_realism(uploads_dir: str):
    """Rend la démo crédible : domaines + dates étalées (mars→14 juin 2026) sur
    les fiches, et dates de commentaires cohérentes (entre la date de la fiche
    et le 14 juin). Déterministe et idempotent — mêmes valeurs à chaque
    redémarrage. Ne touche qu'aux fiches issues du seed (les uploads réels des
    utilisateurs, absents du manifeste, sont laissés intacts)."""
    manifest = _load_seed_manifest(uploads_dir)
    seed_filenames = {
        (f.get("filename") or "").strip()
        for f in (manifest.get("files") or [])
        if isinstance(f, dict) and (f.get("filename") or "").strip()
    }

    db = SessionLocal()
    try:
        rows = db.execute(text("SELECT id, filename FROM fiches")).fetchall()
        for fid, filename in rows:
            if seed_filenames and filename not in seed_filenames:
                continue
            db.execute(
                text("UPDATE fiches SET domaine = :d, created_at = :c WHERE id = :id"),
                {"d": _domaine_for(filename), "c": _fake_date_for(filename), "id": fid},
            )
        db.commit()

        # Dates de commentaires : entre la date de la fiche et la fin de fenêtre,
        # déterministe par id de commentaire.
        comments = db.execute(text(
            "SELECT c.id, f.created_at FROM comments c JOIN fiches f ON f.id = c.fiche_id"
        )).fetchall()
        for cid, fiche_dt in comments:
            start = fiche_dt or _DEMO_DATE_START
            span = max(int((_DEMO_DATE_END - start).total_seconds() // 60), 60)
            when = start + datetime.timedelta(minutes=_stable_offset(f"comment-{cid}", span))
            db.execute(text("UPDATE comments SET created_at = :c WHERE id = :id"),
                       {"c": when, "id": cid})
        db.commit()
        print("[seed] Demo realism applied (domaines + dates étalées).")
    finally:
        db.close()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # 1) Créer les tables d'abord — indispensable sur une base vierge,
    #    sinon les ALTER TABLE ci-dessous échouent (la table n'existe pas encore).
    Base.metadata.create_all(bind=engine)
    # 2) Migrations idempotentes : colonnes ajoutées après coup + index.
    with engine.connect() as conn:
        conn.execute(text(
            "ALTER TABLE users ADD COLUMN IF NOT EXISTS role VARCHAR(20) NOT NULL DEFAULT 'contributeur'"
        ))
        # Ancien rôle unique « standard » : devient « contributeur »
        conn.execute(text("UPDATE users SET role = 'contributeur' WHERE role = 'standard'"))
        conn.execute(text("ALTER TABLE users ALTER COLUMN role SET DEFAULT 'contributeur'"))
        conn.execute(text(
            "ALTER TABLE fiches ADD COLUMN IF NOT EXISTS views INTEGER NOT NULL DEFAULT 0"
        ))
        conn.execute(text(
            "ALTER TABLE fiches ADD COLUMN IF NOT EXISTS original_filename VARCHAR(255)"
        ))
        conn.execute(text(
            "ALTER TABLE fiches ADD COLUMN IF NOT EXISTS domaine VARCHAR(50)"
        ))
        conn.execute(text(
            "ALTER TABLE fiches ADD COLUMN IF NOT EXISTS user_id INTEGER "
            "REFERENCES users(id) ON DELETE SET NULL"
        ))
        conn.execute(text("CREATE INDEX IF NOT EXISTS ix_fiches_user_id ON fiches (user_id)"))
        # Recherche insensible aux accents (unaccent) : "demo" trouve "démographie".
        conn.execute(text("CREATE EXTENSION IF NOT EXISTS unaccent"))
        conn.execute(text(
            "ALTER TABLE favoris_dossiers ADD COLUMN IF NOT EXISTS public BOOLEAN NOT NULL DEFAULT FALSE"
        ))
        conn.execute(text(
            "ALTER TABLE favoris_dossiers ADD COLUMN IF NOT EXISTS share_token VARCHAR(36)"
        ))
        conn.execute(text(
            "CREATE UNIQUE INDEX IF NOT EXISTS uq_likes_fiche_user ON likes (fiche_id, user_id)"
        ))
        conn.execute(text(
            "CREATE INDEX IF NOT EXISTS idx_fiches_domaine ON fiches (domaine)"
        ))
        conn.execute(text(
            "CREATE INDEX IF NOT EXISTS idx_fiches_search_vector ON fiches USING GIN(search_vector)"
        ))
        conn.commit()
    uploads_dir = os.getenv("UPLOADS_DIR", "/uploads")
    os.makedirs(uploads_dir, exist_ok=True)
    _seed_fiches_from_uploads(uploads_dir)
    _seed_demo_users_and_engagement()
    _seed_demo_realism(uploads_dir)
    yield


app = FastAPI(title="BABUS API", version="1.0.0", lifespan=lifespan)

_raw_origins = os.getenv("ALLOWED_ORIGINS", "*")
_allowed_origins = ["*"] if _raw_origins == "*" else [o.strip() for o in _raw_origins.split(",")]

app.add_middleware(
    CORSMiddleware,
    allow_origins=_allowed_origins,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["X-Total-Count"],
)

# Servir les fichiers uploadés statiquement
UPLOADS_DIR = os.getenv("UPLOADS_DIR", "/uploads")
app.mount("/uploads", StaticFiles(directory=UPLOADS_DIR), name="uploads")

app.include_router(fiches.router)
app.include_router(search.router)
app.include_router(auth.router)
app.include_router(favoris.router)
app.include_router(comments.router)
app.include_router(admin.router)
app.include_router(reports.router)


@app.get("/")
def root():
    return {"message": "BABUS API is running", "docs": "/docs"}
