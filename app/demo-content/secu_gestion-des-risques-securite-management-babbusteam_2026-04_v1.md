# Gestion des Risques en Sécurité Informatique

**Domaine :** Sécurité Informatique  
**Tags :** Sécurité, management  
**Auteur :** BabbusTeam | **Date :** 2026-04 | **Version :** v1

---

> [!abstract] En bref
> La **gestion des risques** identifie, évalue et traite les menaces pesant sur un SI. Le risque se mesure : impact × probabilité.

## 1. Définitions fondamentales

| Terme | Définition |
|---|---|
| **Actif** | Tout bien de valeur à protéger (données, serveurs, réputation) |
| **Menace** | Évènement potentiel pouvant causer un préjudice |
| **Vulnérabilité** | Faiblesse exploitable par une menace |
| **Risque** | Probabilité d'une menace × Impact |
| **Contrôle** | Mesure atténuant un risque (technique ou organisationnel) |

**Formule du risque :**
```
Risque = Probabilité × Impact
```

---

## 2. La triade CIA

La sécurité informatique repose sur 3 piliers :

```
       Confidentialité
          /\
         /  \
        /    \
       /______\
  Intégrité  Disponibilité
```

| Pilier | Description | Exemple de menace |
|---|---|---|
| **Confidentialité** | L'information n'est accessible qu'aux autorisés | Fuite de données, espionnage |
| **Intégrité** | L'information n'est pas altérée sans autorisation | Corruption, falsification |
| **Disponibilité** | Les services sont accessibles quand nécessaire | DDoS, panne système |

---

## 3. Processus de gestion des risques (ISO 27005)

```
1. IDENTIFICATION
   Identifier les actifs, menaces, vulnérabilités

2. EVALUATION
   Estimer probabilité et impact de chaque risque
   → Matrice de risque

3. TRAITEMENT
   Choisir une stratégie pour chaque risque

4. ACCEPTATION
   Valider les risques résiduels avec la direction

5. COMMUNICATION
   Documenter et communiquer les résultats

6. SURVEILLANCE
   Réviser périodiquement
```

---

## 4. Matrice de risque

```
         │ Faible │ Moyen │ Élevé │
IMPACT   │        │       │       │
─────────┼────────┼───────┼───────┤
  Élevé  │  Moyen │ Élevé │Critique│
─────────┼────────┼───────┼───────┤
  Moyen  │ Faible │ Moyen │ Élevé │
─────────┼────────┼───────┼───────┤
  Faible │ Faible │Faible │ Moyen │
         └────────┴───────┴───────┘
              PROBABILITÉ
```

---

## 5. Stratégies de traitement des risques

| Stratégie | Description | Exemple |
|---|---|---|
| **Réduire** (Mitigate) | Mettre en place des contrôles | Installer un pare-feu |
| **Transférer** | Déléguer le risque | Souscrire une cyber-assurance |
| **Éviter** | Supprimer l'activité risquée | Ne pas stocker de données sensibles |
| **Accepter** | Vivre avec le risque résiduel | Risque faible jugé acceptable |

---

## 6. Normes et frameworks

| Standard | Domaine | Description |
|---|---|---|
| **ISO 27001** | SGSI | Système de management de la sécurité |
| **ISO 27005** | Risques | Gestion des risques SSI |
| **NIST CSF** | Framework | Identifier, Protéger, Détecter, Répondre, Récupérer |
| **EBIOS Risk Manager** | Méthode FR | Méthode officielle ANSSI |
| **MEHARI** | Méthode FR | Harmonisation des risques |
| **OWASP** | AppSec | Risques applicatifs web |

---

## 7. Plan de Continuité d'Activité (PCA)

| Indicateur | Définition |
|---|---|
| **RTO** (Recovery Time Objective) | Durée max d'interruption acceptable |
| **RPO** (Recovery Point Objective) | Perte de données maximale acceptable |
| **MTTR** | Mean Time To Repair — temps moyen de réparation |
| **MTBF** | Mean Time Between Failures — fiabilité |

**Exemple :**
```
Système de paiement :
  RTO = 1 heure   (indisponibilité max : 1h)
  RPO = 0         (aucune perte de transaction acceptable)

Blog interne :
  RTO = 24 heures
  RPO = 24 heures
```

---

## 8. Principes de sécurité par conception

| Principe | Description |
|---|---|
| **Défense en profondeur** | Plusieurs couches de sécurité |
| **Moindre privilège** | Droits minimaux nécessaires |
| **Séparation des privilèges** | Pas de compte admin pour les tâches quotidiennes |
| **Security by default** | Configuration sécurisée par défaut |
| **Fail securely** | En cas d'erreur, refuser l'accès |


## En un schéma

```mermaid
flowchart LR
  A[Identifier] --> B[Évaluer · impact × probabilité]
  B --> C[Traiter · éviter/réduire/transférer/accepter]
  C --> D[Surveiller]
```

> [!tip] Les 4 traitements du risque
> Éviter (supprimer l'activité), Réduire (contre-mesures), Transférer (assurance), Accepter (résiduel assumé).

> [!question] Révision
> - Comment se mesure un risque ? → impact × probabilité.
> - Cite les 4 options de traitement. → éviter, réduire, transférer, accepter.

---

*Fiche Babbus — BabbusTeam — avril 2026*
