"""Captcha maison, sans dépendance ni stockage serveur.

Principe : on génère une question arithmétique simple et un *token* signé HMAC
qui contient le hash de la réponse (jamais la réponse en clair → un bot ne peut
pas la lire en décodant le token) + une expiration. À la vérification, on
recalcule le hash de la réponse soumise et on compare. Stateless : survit aux
redémarrages et fonctionne même avec plusieurs workers.
"""
import os
import time
import json
import hmac
import base64
import random
import hashlib

SECRET_KEY = os.getenv("SECRET_KEY", "babus-secret-key-change-in-production")
CAPTCHA_TTL = 600  # 10 minutes


def _hash_answer(answer: str) -> str:
    norm = answer.strip().lower()
    return hashlib.sha256((norm + SECRET_KEY).encode()).hexdigest()


def _sign(payload: dict) -> str:
    raw = base64.urlsafe_b64encode(json.dumps(payload).encode()).decode()
    sig = hmac.new(SECRET_KEY.encode(), raw.encode(), hashlib.sha256).hexdigest()
    return f"{raw}.{sig}"


def _unsign(token: str) -> dict | None:
    try:
        raw, sig = token.rsplit(".", 1)
    except ValueError:
        return None
    expected = hmac.new(SECRET_KEY.encode(), raw.encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig, expected):
        return None
    try:
        payload = json.loads(base64.urlsafe_b64decode(raw.encode()))
    except Exception:
        return None
    if payload.get("exp", 0) < time.time():
        return None
    return payload


def generate_captcha() -> dict:
    a, b = random.randint(2, 9), random.randint(2, 9)
    op = random.choice(["+", "×"])
    if op == "+":
        answer = a + b
        question = f"Combien font {a} + {b} ?"
    else:
        answer = a * b
        question = f"Combien font {a} × {b} ?"
    token = _sign({"h": _hash_answer(str(answer)), "exp": time.time() + CAPTCHA_TTL})
    return {"question": question, "token": token}


def verify_captcha(token: str, answer: str) -> bool:
    payload = _unsign(token or "")
    if not payload:
        return False
    return hmac.compare_digest(payload.get("h", ""), _hash_answer(answer or ""))
