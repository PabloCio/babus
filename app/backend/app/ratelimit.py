"""Rate-limiter minimaliste en mémoire (suffisant pour un POC mono-backend).

Fenêtre glissante par IP + clé d'action. Derrière Caddy/Cloudflare, l'IP réelle
arrive dans X-Forwarded-For — on prend la première valeur.
"""
import time
from collections import defaultdict
from fastapi import Request, HTTPException

_hits: dict[str, list[float]] = defaultdict(list)


def _client_ip(request: Request) -> str:
    fwd = request.headers.get("x-forwarded-for")
    if fwd:
        return fwd.split(",")[0].strip()
    return request.client.host if request.client else "unknown"


def check_rate(request: Request, key: str, limit: int, window: int) -> None:
    bucket = f"{key}:{_client_ip(request)}"
    now = time.time()
    _hits[bucket] = [t for t in _hits[bucket] if now - t < window]
    if len(_hits[bucket]) >= limit:
        raise HTTPException(status_code=429, detail="Trop de tentatives, réessaie dans une minute")
    _hits[bucket].append(now)
