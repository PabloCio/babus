"""Schéma initial, et reprise des bases créées avant Alembic.

Toutes les opérations sont conditionnelles : sur une base vierge elles créent le
schéma, sur une base existante elles ajoutent seulement ce qui manque, sans
toucher aux données. Les migrations suivantes n'ont pas besoin de ces précautions.

Revision ID: 0001
Revises:
"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def _id():
    return sa.Column("id", sa.Integer, primary_key=True)


def _ref(name, target, **kw):
    kw.setdefault("nullable", False)
    return sa.Column(name, sa.Integer, sa.ForeignKey(target, ondelete=kw.pop("ondelete", None)), **kw)


def _created_at():
    return sa.Column("created_at", sa.DateTime)


TABLES = {
    "users": lambda: [
        _id(),
        sa.Column("username", sa.String(100), nullable=False),
        sa.Column("email", sa.String(255), nullable=False),
        sa.Column("hashed_password", sa.String(255), nullable=False),
        sa.Column("role", sa.String(20), nullable=False, server_default="contributeur"),
        _created_at(),
    ],
    "fiches": lambda: [
        _id(),
        sa.Column("titre", sa.String(255), nullable=False),
        sa.Column("description", sa.Text, nullable=False),
        sa.Column("tags", postgresql.ARRAY(sa.String), nullable=False),
        sa.Column("domaine", sa.String(50)),
        sa.Column("filename", sa.String(255), nullable=False),
        sa.Column("original_filename", sa.String(255)),
        sa.Column("filetype", sa.String(10), nullable=False),
        sa.Column("views", sa.Integer, nullable=False, server_default="0"),
        _created_at(),
        sa.Column("search_vector", postgresql.TSVECTOR),
        _ref("user_id", "users.id", nullable=True, ondelete="SET NULL"),
    ],
    "favoris_dossiers": lambda: [
        _id(),
        _ref("user_id", "users.id"),
        sa.Column("nom", sa.String(100), nullable=False),
        sa.Column("public", sa.Boolean, nullable=False, server_default=sa.false()),
        sa.Column("share_token", sa.String(36)),
        _created_at(),
        sa.UniqueConstraint("share_token", name="favoris_dossiers_share_token_key"),
    ],
    "favoris_dossiers_fiches": lambda: [
        _id(),
        _ref("dossier_id", "favoris_dossiers.id"),
        _ref("fiche_id", "fiches.id"),
        _created_at(),
    ],
    "comments": lambda: [
        _id(),
        _ref("fiche_id", "fiches.id"),
        _ref("user_id", "users.id"),
        sa.Column("contenu", sa.Text, nullable=False),
        _created_at(),
    ],
    "likes": lambda: [
        _id(),
        _ref("fiche_id", "fiches.id"),
        _ref("user_id", "users.id"),
    ],
    "reports": lambda: [
        _id(),
        _ref("fiche_id", "fiches.id"),
        _ref("user_id", "users.id"),
        sa.Column("motif", sa.Text, nullable=False),
        _created_at(),
        sa.Column("resolved_at", sa.DateTime),
    ],
}

# Colonnes apparues après la première version : absentes des plus vieilles bases.
LEGACY_COLUMNS = [
    ("users", "role VARCHAR(20) NOT NULL DEFAULT 'contributeur'"),
    ("fiches", "views INTEGER NOT NULL DEFAULT 0"),
    ("fiches", "original_filename VARCHAR(255)"),
    ("fiches", "domaine VARCHAR(50)"),
    ("fiches", "user_id INTEGER REFERENCES users(id) ON DELETE SET NULL"),
    ("favoris_dossiers", "public BOOLEAN NOT NULL DEFAULT FALSE"),
    ("favoris_dossiers", "share_token VARCHAR(36)"),
]

# (nom, table, colonnes, options)
INDEXES = [
    *[(f"ix_{t}_id", t, ["id"], {}) for t in TABLES],
    ("ix_users_username", "users", ["username"], {"unique": True}),
    ("ix_users_email", "users", ["email"], {"unique": True}),
    ("ix_fiches_domaine", "fiches", ["domaine"], {}),
    ("ix_fiches_user_id", "fiches", ["user_id"], {}),
    ("idx_fiches_search_vector", "fiches", ["search_vector"], {"postgresql_using": "gin"}),
    ("uq_likes_fiche_user", "likes", ["fiche_id", "user_id"], {"unique": True}),
    ("ix_reports_fiche_id", "reports", ["fiche_id"], {}),
]


def upgrade() -> None:
    # Recherche insensible aux accents : « demo » trouve « démographie ».
    op.execute("CREATE EXTENSION IF NOT EXISTS unaccent")

    inspector = sa.inspect(op.get_bind())
    existing = set(inspector.get_table_names())
    for name, columns in TABLES.items():
        if name not in existing:
            op.create_table(name, *columns())

    for table, column in LEGACY_COLUMNS:
        op.execute(f"ALTER TABLE {table} ADD COLUMN IF NOT EXISTS {column}")
    op.execute("ALTER TABLE users ALTER COLUMN role SET DEFAULT 'contributeur'")
    # Ancien rôle unique « standard »
    op.execute("UPDATE users SET role = 'contributeur' WHERE role = 'standard'")

    for name, table, columns, options in INDEXES:
        op.create_index(name, table, columns, if_not_exists=True, **options)
    op.execute("DROP INDEX IF EXISTS idx_fiches_domaine")  # doublon de ix_fiches_domaine

    uniques = sa.inspect(op.get_bind()).get_unique_constraints("favoris_dossiers")
    if not any(u["column_names"] == ["share_token"] for u in uniques):
        op.create_unique_constraint("favoris_dossiers_share_token_key", "favoris_dossiers", ["share_token"])


def downgrade() -> None:
    raise RuntimeError("Le schéma initial ne se défait pas : cela supprimerait toutes les données.")
