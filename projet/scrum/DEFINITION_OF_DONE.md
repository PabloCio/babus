# ✅ Definition of Done — Babbus

> La **Definition of Done (DoD)** est le contrat qualité de l'équipe. Une User Story n'est **jamais** considérée comme terminée si l'un de ces critères n'est pas rempli.

---

## 📌 DoD — User Story (Feature)

Une User Story est **Done** quand :

- [ ] **Le code fonctionne** : la fonctionnalité répond au critère d'acceptation défini dans la US
- [ ] **Testé manuellement** : le développeur a vérifié la fonctionnalité dans l'environnement Docker (`docker compose up`)
- [ ] **Pas de régression** : les fonctionnalités existantes ne sont pas cassées
- [ ] **Code committé** : la branche feature est mergée sur `develop` via une Pull/Merge Request
- [ ] **Nommage respecté** : la branche suit la convention `feat/nom-court` (voir [CONVENTIONS.md](CONVENTIONS.md))
- [ ] **Pas de secret dans le code** : aucun mot de passe, token ou clé API en dur
- [ ] **Documentation à jour** : si l'endpoint API change → `03_API_REFERENCE.md` mis à jour

---

## 📌 DoD — Sprint

Un Sprint est **Done** quand :

- [ ] Toutes les US du sprint respectent la DoD User Story
- [ ] Un fichier `SPRINT_XX.md` est à jour avec le bilan (vélocité, ce qui a bien marché, ce qui doit s'améliorer)
- [ ] La démo du sprint est préparée (scénario de démo écrit ou répété)
- [ ] Le Backlog est re-priorisé pour le prochain sprint

---

## 📌 DoD — Milestone (Démo / Présentation)

Un Milestone est **Done** quand :

- [ ] Tous les livrables listés dans la ROADMAP pour ce milestone sont terminés
- [ ] L'application tourne dans l'environnement cible (Docker local pour Avril, Proxmox pour Juin)
- [ ] Un parcours utilisateur complet peut être démontré sans bug bloquant
- [ ] La documentation est à jour (README, Docs/, Scrum/)
- [ ] L'équipe a fait une répétition de la démo au moins une fois

---

## 🚫 Ce qui n'est PAS dans la DoD (pour ce POC)

Afin de rester pragmatique avec notre rythme de travail, ces éléments sont **hors scope pour le POC et Sprint 1** :

- Tests unitaires automatisés (pas de pytest/vitest requis avant Juin)
- Couverture de code
- Gestion des edge cases et des erreurs utilisateur complexes
- Pipeline CI/CD automatisée

> Ces éléments feront partie de la DoD de la V1 (2027).

---

*DoD validée par l'équipe — Mars 2026*
