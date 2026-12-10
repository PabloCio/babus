"""Réglages de sécurité lus au démarrage.

Sans APP_ENV=development, l'application se considère en production et refuse de
démarrer avec une configuration faible : un oubli ne doit pas ouvrir l'accès.
"""
import os

_DEV_SECRET_KEY = "babus-secret-key-change-in-production"
_MIN_SECRET_LENGTH = 32


def load_settings(env) -> tuple[str, list[str]]:
    """Renvoie (clé de signature, origines CORS autorisées), ou lève RuntimeError."""
    development = env.get("APP_ENV") == "development"
    secret = env.get("SECRET_KEY", "")
    origins = [o.strip() for o in env.get("ALLOWED_ORIGINS", "").split(",") if o.strip()]

    if development:
        return secret or _DEV_SECRET_KEY, origins or ["*"]

    if len(secret) < _MIN_SECRET_LENGTH or secret == _DEV_SECRET_KEY:
        raise RuntimeError(
            f"SECRET_KEY absente ou trop faible ({_MIN_SECRET_LENGTH} caractères minimum) : "
            "générer avec « openssl rand -hex 32 »."
        )
    if not origins or "*" in origins:
        raise RuntimeError("ALLOWED_ORIGINS doit lister le domaine public, jamais « * ».")
    return secret, origins


SECRET_KEY, ALLOWED_ORIGINS = load_settings(os.environ)
