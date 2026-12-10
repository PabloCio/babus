# SPEC

Le **quoi** de la version finale, présentée au Forum de l'Innovation le 23/06/2027. Fait foi pour le code et pour la `priorite` des tâches de [`projet/plan.toml`](projet/plan.toml). Même périmètre que le CDC, chapitre 4.1.

Priorités, méthode MoSCoW :

| Priorité | Sens | Règle |
|---|---|---|
| **Must** | indispensable : sans elle, la version finale n'est pas présentable | livrée avant le gel du 02/06/2027 |
| **Should** | importante mais pas vitale | faite s'il reste du temps avant le gel, coupée sinon |
| **Could** | bonus | seulement si tout le Should est fait |
| **Won't** | pas cette année | perspective après le cursus, dans le CDC et le pitch |

Déplacer une story d'une priorité à une autre est une décision d'équipe : une ligne dans `[[decisions]]` du plan, puis une ADR dans [`docs/decisions/`](docs/decisions/README.md).

## Livré (POC 2026)

| Story | Ce que voit l'utilisateur |
|---|---|
| S01 | Consulter une fiche sans compte, visionneuse PDF, Markdown et TXT |
| S02 | Recherche plein texte tolérante (accents, casse, multi-mots, synonymes), filtres domaine et tag, tri, Ctrl+K |
| S03 | Déposer une fiche (glisser-déposer, tags) ou la rédiger dans l'éditeur Markdown |
| S04 | Comptes : inscription avec captcha, connexion, profil, rôles standard et admin |
| S05 | Favoris en dossiers, partage public d'un dossier par lien |
| S06 | Likes, commentaires, vues, fiches similaires, mode sombre, tableau de bord admin |

## Must

| Story | Ce que voit l'utilisateur | Tâches |
|---|---|---|
| S10 | Chaque fiche a un auteur, une page « Mes fiches », seul l'auteur ou un modérateur la modifie | T28 |
| S11 | Rôles lecteur, contributeur, modérateur, admin | T27, T31 |
| S12 | Signaler une fiche, la modérer après publication (pas de validation préalable) | T29 |
| S13 | Voter de 1 à 5 étoiles, voir l'historique des versions d'une fiche | T72, T32 |
| S14 | Recherche avancée : filtres combinés, tri par pertinence | T73 |
| S15 | Politique de confidentialité, export et suppression de son compte | T36 |
| S16 | Déposer une fiche exige un compte ; taille et type réel du fichier vérifiés | T71 |
| S17 | Écrans principaux utilisables sur téléphone et au clavier | T37 |
| S18 | Service en HTTPS, sauvegardé, redéployable, testé en CI | T40 à T42, T50, T51, T53, T74 |

## Should

| Story | Ce que voit l'utilisateur | Tâches |
|---|---|---|
| S20 | Poser une question sur une fiche, y répondre | T33 |
| S21 | Générer des flashcards depuis une fiche (démonstration du Premium) | T34 |

## Could

| Story | Ce que voit l'utilisateur | Tâches |
|---|---|---|
| S30 | Filtrer par niveau et difficulté | T30 |

## Won't, perspectives après le cursus

Répétition espacée (SM-2), quiz et suivi de progression (offre Premium complète) ; espaces Campus et SSO ; application mobile ; module de veille (T35).

## Invariants

| Id | Règle | Où c'est vérifié |
|---|---|---|
| I1 | Aucun secret ni mot de passe par défaut utilisable en production | [SECURITY.md](SECURITY.md), CI |
| I2 | Une fiche publiée se lit sans compte | S01 |
| I3 | Seul l'auteur ou un modérateur modifie ou supprime une fiche | S10, tests de l'API |
| I4 | Données hébergées dans l'Union européenne, aucun pisteur | CDC ch. 4.2 |
| I5 | Le dépôt ne contient ni nom de famille, ni document de l'école, ni contenu de tiers | [AGENTS.md](AGENTS.md) |
