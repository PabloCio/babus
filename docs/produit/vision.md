# 🎯 Vision & Périmètre Fonctionnel — Babbus

> Document de référence sur les intentions **fonctionnelles, stratégiques et conceptuelles** du projet.  
> Toute décision technique ou de design doit être cohérente avec ce document.

---

## 1. Description du Projet

**Babbus** est une plateforme web collaborative permettant à **tout le monde** de centraliser, partager et découvrir des fiches de connaissances — sur tous les sujets, sans barrière et sans friction.

### Proposition de valeur

> *"La base de connaissances collective — partagez une fiche, enrichissez tout le monde."*

### Le concept en une phrase

**Babbus, c'est Wikipedia rencontre Notion :**
- **Côté Wikipedia** : une encyclopédie ouverte où chacun contribue et tout le monde peut consulter
- **Côté Notion** : un espace personnel où chacun organise son propre savoir — upload de ses notes, accès à sa bibliothèque, en Markdown ou PDF

---

## 2. Problèmes Résolus

| Problème | Solution Babbus |
|---|---|
| On redemande les mêmes questions à l'IA à chaque fois | Fiches persistantes, retrouvables à tout moment |
| Les cours et notes sont dispersés (Drive, Discord, mails) | Centralisation dans un seul endroit structuré et cherchable |
| Impossible de retrouver une manipulation qu'on a déjà faite | Moteur de recherche full-text puissant sur toutes les fiches |
| On ne se souvient pas des notions apprises il y a 6 mois | Bibliothèque personnelle des fiches sauvegardées (favoris) |
| Les bonnes ressources ne circulent pas entre les promos | Partage communautaire ouvert — une fiche uploadée profite à tous |

---

## 3. Contexte Académique

| Champ | Valeur |
|---|---|
| Projet | Babbus (anciennement dans le cadre du cours Babbus — EPSI-WIS) |
| Établissement | EPSI-WIS Montpellier |
| Niveau | M1-B1 / M2-SN2 |
| Durée totale | 2 ans (Session 2025-2028) |
| Date de création | Novembre 2025 |
| Équipe | 5 membres |

---

## 4. Public Cible (Personas)

La plateforme est **généraliste et ouverte à tous** — étudiants, professionnels, passionnés — dans toutes les disciplines.

### 👩‍💻 Persona 1 — L'Étudiant IT (Emma, 22 ans)
- **Profil** : Étudiante en BUT Informatique, utilise ChatGPT à chaque création de VM ou configuration réseau
- **Besoin** : Retrouver rapidement une fiche sur le déploiement de VMs avec les bonnes pratiques, sans ré-interroger une IA
- **Frustration actuelle** : Ne retient pas les manipulations, repose les mêmes questions à l'IA en boucle, ses notes sont éparpillées
- **Réponse Babbus** : Elle cherche une fiche existante sur le sujet, ou importe sa propre fiche créée lors d'un TP — disponible à vie, retrouvable en 2 secondes

### �‍⚕️ Persona 2 — L'Étudiante en Médecine (Julie, 25 ans)
- **Profil** : Étudiante en 4e année de médecine, révise constamment des centaines de fiches de cours
- **Besoin** : Stocker ses propres fiches de révision et accéder aux fiches partagées par ses aînés
- **Frustration actuelle** : Tout est dans un Drive mal organisé, pas de moteur de recherche, impossible de retrouver une fiche de l'année passée
- **Réponse Babbus** : Elle upload ses fiches PDF ou Markdown, les retrouve par recherche, et accède aux fiches des promotions précédentes

### 👨‍� Persona 3 — Le Professionnel Contributeur (Marc, 35 ans)
- **Profil** : Ingénieur réseau senior, formateur occasionnel pour des alternants
- **Besoin** : Partager ses fiches de référence de manière pérenne et accessible
- **Frustration actuelle** : Envoie ses ressources par mail ou les poste sur Discord — impossible à retrouver, pas de mise à jour centralisée
- **Réponse Babbus** : Il upload une fois, met à jour la fiche si nécessaire — ses apprenants (anciens et nouveaux) retrouvent toujours la version à jour

### 🏫 Persona 4 — L'Enseignant (Christophe, 45 ans)
- **Profil** : Enseignant en cybersécurité, suit les productions de ses étudiants sur plusieurs promos
- **Besoin** : Avoir un espace où les étudiants partagent leurs travaux, accessibles à la promo suivante
- **Frustration actuelle** : Chaque promotion re-produit les mêmes fiches, pas de capitalisation entre les années
- **Réponse Babbus** : Un espace où le savoir s'accumule d'année en année, chaque promo enrichissant la base existante

---

## 5. Périmètre Fonctionnel

### Modules par version

| Module | POC (Avril 26) | Forum Juin 26 | Jalon V1 (2027) | Forum Final (2028) |
|---|---|---|---|---|
| **Consultation libre** | ✅ | ✅ | ✅ | ✅ |
| **Upload de fiches** (PDF, MD, TXT) | ✅ Authentifié | ✅ | ✅ | ✅ |
| **Mise à jour de fiches** | ✅ | ✅ | ✅ | ✅ |
| **Recherche full-text** | ✅ Basique | ✅ Améliorée | ✅ Avancée | ✅ |
| **Filtrage par tags** | ✅ | ✅ | ✅ Avancé | ✅ |
| **Authentification & Comptes** | ✅ Basique (JWT) | ✅ | ✅ Complet | ✅ |
| **Bibliothèque personnelle (Favoris)** | ✅ | ✅ | ✅ | ✅ |
| **Stats globales** (nb fiches, nb tags) | ✅ | ✅ | ✅ | ✅ |
| **Système de votes (étoiles)** | ❌ | ❌ | 🟡 | ✅ |
| **Stats de popularité** (vues, favoris) | ❌ | ❌ | 🟡 | ✅ |
| **Questions & Réponses** | ❌ | ❌ | 🟡 Basique | ✅ |
| **Flashcards / SRS** | ❌ | ❌ | ❌ | 🟡 Si base solide |
| **App Mobile** | ❌ | ❌ | ❌ | 🟡 |
| **Signalement de fiches** | ❌ | ❌ | 🟡 | ✅ |

### Rôles utilisateurs

| Rôle | Permissions |
|---|---|
| **Visiteur** (non connecté) | Consulter et rechercher toutes les fiches publiques |
| **Contributeur** (compte créé) | + Uploader des fiches, sauvegarder des favoris, voter |
| **Admin** | + Gérer les utilisateurs, supprimer des fiches signalées |

> **Note :** Pas de rôle "Validateur expert". La qualité est assurée par la communauté (votes ⭐, nombre de favoris, vues).

---

## 6. Ce qui nous différencie

| Concurrent | Limite | Avantage Babbus |
|---|---|---|
| **Wikipedia** | Contenu généraliste encyclopédique, impossible d'uploader ses propres notes | Personnel + communautaire : vos notes ET celles des autres |
| **Notion** | Outil personnel/d'équipe fermé, pas de partage public naturel | Partage ouvert par défaut, moteur de recherche global |
| **Google Drive** | Pas de recherche dans les contenus, pas de découverte communautaire | Recherche full-text, tags, découverte de fiches des autres |
| **Discord / Mail** | Éphémère, impossible à retrouver, pas structuré | Persistant, indexé, cherchable à vie |
| **ChatGPT** | Réponses non persistantes, À récréer à chaque fois, parfois incorrectes | Fiches vérifiées par l'usage (votes), toujours disponibles |
| **StackOverflow** | Q&A uniquement, pas de fiches de cours synthétiques | Fiches structurées + (à terme) Q&A liées |

---

## 7. Qualité du Contenu

Sans validation experte formelle, la qualité est assurée organiquement par :

| Mécanisme | Version | Description |
|---|---|---|
| **Votes ⭐** | V1 (2027) | Les utilisateurs notent les fiches de 1 à 5 étoiles |
| **Popularité** | V1 (2027) | Nombre de vues et de favoris visible sur chaque fiche |
| **Signalement** | V1 (2027) | Signaler une fiche incorrecte pour review admin |
| **Upload libre** | POC → | Pas de modération préalable — confiance par défaut |

> Pour le POC et le Forum Juin 2026 : upload libre, sans modération. La plateforme reste ouverte et sans friction.

---

## 8. Objectifs Mesurables

| Horizon | Objectif | Indicateur |
|---|---|---|
| Avril 2026 | Démo POC convaincante | Auth + upload + recherche + favoris fonctionnels, doc solide |
| Juin 2026 | Plateforme déployée et utilisable | 10+ fiches réelles, démo publique live sur Proxmox |
| Fin 2027 | Adoption communautaire | 50+ fiches, 50+ utilisateurs inscrits |
| 2028 | Maturité produit | Votes, stats avancées, Q&A opérationnels — Forum Final réussi |

---

## 9. Contraintes & Principes Directeurs

- **Zéro friction** : Consulter sans compte, uploader avec le minimum d'étapes
- **Ouvert à tous** : Toutes les disciplines, tous les niveaux, tous les formats (PDF, MD, TXT)
- **Privacy by Design** : Données minimalistes, hébergement auto sur Proxmox (UE)
- **RGPD** : Droit à l'oubli, consentement explicite, politique claire
- **Sécurité** : HTTPS/TLS, JWT, hachage bcrypt/Argon2, moindre privilège
- **Indépendance** : Hébergement auto-géré (Proxmox) — aucune dépendance cloud payant

---

*Document de référence — Version 2.1 — Avril 2026*  
*Mis à jour pour refléter l'avancement du POC : auth et favoris livrés en Sprint 1*
