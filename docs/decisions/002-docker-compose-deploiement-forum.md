# ADR 002 : Docker Compose, local jusqu'au Forum, déploiement public pour le Forum

- Date : 10/12/2026
- Statut : acceptée
- Décision du plan : Q8

## Contexte

Les consignes demandent une application finale déposée en archives .zip, une par partie, qui permettent de la reconstruire et de l'installer, avec une documentation d'installation. Personne ne paiera d'hébergement pendant des mois.

## Décision

- La solution reste un **Docker Compose simple**, pour que l'archive finale soit installable et testable par le jury.
- Elle tourne **en local** jusqu'au Forum : aucun hébergement payé pendant des mois.
- Pour le **Forum** du 23/06/2027 : déploiement sur l'hébergement de notre choix, avec une URL publique fonctionnelle.

## Conséquences

- Les démonstrations des suivis se font sur l'application qui tourne en local.
- Les tâches qui supposent une production en ligne avant le Forum (T50, T52) sont à revoir par l'équipe.
