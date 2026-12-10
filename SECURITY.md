# Sécurité

Signaler une faille : en message privé à un membre de l'équipe, jamais dans une issue publique. Le dépôt est public.

## Surface, état du code au 10/12/2026

| Point | Défense |
|---|---|
| `POST /api/auth/register` | captcha signé (10 min), 5 essais par IP en 5 minutes, mot de passe de 8 à 128 caractères, haché avec bcrypt |
| `POST /api/auth/login` | 10 essais par IP en 5 minutes, JWT HS256 valable 7 jours |
| `PATCH`, `DELETE /api/fiches/{id}` | réservés au rôle admin |
| commentaires | suppression par l'auteur du commentaire ou un admin |
| fichiers déposés | extensions `pdf`, `md`, `txt` ; nom de stockage aléatoire (UUID), sans le chemin d'origine |
| Markdown affiché | nettoyé par DOMPurify côté navigateur |
| base de données | requêtes par l'ORM SQLAlchemy ; base et API sur le réseau Docker interne |
| comptes de démo | créés seulement si `DEMO_PASSWORD` est défini, vide en production |
| transport | HTTPS par Caddy (Let's Encrypt), ports 80 et 443 seuls exposés |

## Limites connues

Chacune a sa tâche dans [`projet/plan.toml`](projet/plan.toml).

- **Dépôt anonyme** : `POST /api/fiches/upload` n'exige pas de compte. Seule l'extension est contrôlée, ni la taille ni le type réel (T71).
- **Pas d'auteur** : une fiche n'est pas rattachée à qui l'a déposée, donc aucun contrôle de propriété (T28).
- **Clé de signature** : sans `SECRET_KEY`, le code retombe sur une valeur connue écrite dans le dépôt. Une variable vide dans `.env` signe les jetons avec une clé vide (T74).
- **CORS** : `compose.prod.yaml` fixe `ALLOWED_ORIGINS` à `*` (T74).
- **Limiteur de tentatives** : en mémoire, remis à zéro au redémarrage. Il lit la première valeur de `X-Forwarded-For`, que le client peut forger pour le contourner.
- **Jetons** : un JWT reste valable 7 jours, sans révocation possible, même après un changement de mot de passe.
- **Journal** : aucune trace des connexions ni des actions sensibles (T53).
- **Tests** : aucun test automatisé ne vérifie ces défenses (T41).

## Règles du dépôt

- Aucun secret dans le dépôt : `.env*` est ignoré, sauf les fichiers `*.example` sans valeur.
- Aucun mot de passe par défaut utilisable en production.
- Audit OWASP avant le gel (T44). Ses constats s'ajoutent ici et deviennent des tâches.
