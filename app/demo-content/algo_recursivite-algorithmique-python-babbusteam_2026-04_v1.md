# Récursivité — Principes et Applications

**Domaine :** Algorithmique  
**Tags :** Algorithmique, Python  
**Auteur :** BabbusTeam | **Date :** 2026-04 | **Version :** v1

---

> [!abstract] En bref
> La **récursivité** est une fonction qui s'appelle elle-même, en réduisant le problème jusqu'à un **cas de base**. Élégante pour les structures auto-similaires (arbres, fractales).

## 1. Définition

Une fonction est **récursive** si elle s'appelle elle-même dans sa définition.

Toute fonction récursive comporte obligatoirement :
1. **Un cas de base** — condition d'arrêt (sinon récursion infinie)
2. **Un appel récursif** — sur un problème de taille réduite

```
f(n) = f(n-1) + ... jusqu'au cas de base f(0)
```

---

## 2. Structure type

```python
def fonction_recursive(n):
    # Cas de base — arrêt
    if n == 0:
        return valeur_base
    
    # Appel récursif sur n-1 (problème plus petit)
    return traitement(fonction_recursive(n - 1))
```

---

## 3. Exemples classiques

### Factorielle — n!
```python
def factorielle(n):
    if n == 0:          # cas de base
        return 1
    return n * factorielle(n - 1)

# factorielle(4) = 4 × 3 × 2 × 1 = 24
```

**Trace d'exécution pour factorielle(4) :**
```
factorielle(4)
  → 4 × factorielle(3)
        → 3 × factorielle(2)
              → 2 × factorielle(1)
                    → 1 × factorielle(0)
                          → 1   ← cas de base
                    ← 1 × 1 = 1
              ← 2 × 1 = 2
        ← 3 × 2 = 6
  ← 4 × 6 = 24
```

### Suite de Fibonacci
```python
def fibonacci(n):
    if n <= 1:          # cas de base : fib(0)=0, fib(1)=1
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

# fibonacci(6) = 8
# Attention : complexité O(2ⁿ) — à optimiser !
```

### Fibonacci optimisé (mémoïsation)
```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
# Complexité : O(n) avec le cache
```

### Parcours d'arbre
```python
def parcours_prefixe(noeud):
    if noeud is None:   # cas de base
        return
    print(noeud.valeur)          # traitement du noeud
    parcours_prefixe(noeud.gauche)   # sous-arbre gauche
    parcours_prefixe(noeud.droit)    # sous-arbre droit
```

---

## 4. La pile d'appels (call stack)

Chaque appel récursif empile un **frame** en mémoire.

```
[factorielle(4)]  ← actif
[factorielle(3)]
[factorielle(2)]
[factorielle(1)]
[factorielle(0)]  ← cas de base, début du dépilage
```

- Python limite la profondeur par défaut à **1000** niveaux (`sys.getrecursionlimit()`)
- Risque de `RecursionError` si la profondeur est dépassée

---

## 5. Récursion terminale (tail recursion)

La récursion est **terminale** si l'appel récursif est la **dernière opération** de la fonction (pas de calcul après).

```python
# Non terminale (calcul après l'appel)
def fact(n):
    return n * fact(n-1)   # multiplication après l'appel

# Terminale (accumulateur)
def fact_tail(n, acc=1):
    if n == 0:
        return acc
    return fact_tail(n - 1, n * acc)  # dernier appel = appel récursif
```

Python ne l'optimise PAS automatiquement (contrairement à Scheme ou Haskell).

---

## 6. Quand utiliser la récursion ?

| Situation | Récursion | Itération |
|---|---|---|
| Structures arborescentes | Naturelle | Complexe |
| Algorithmes diviser pour régner | Idéale | Possible |
| Profondeur de pile limitée | Risquée | Préférable |
| Performance critique | Moins efficace | Plus rapide |

**Règle :** Si un problème peut se décomposer naturellement en sous-problèmes identiques, la récursion est élégante. Sinon, préférer l'itération.

---

## 7. Erreurs courantes

```python
# ERREUR : pas de cas de base → récursion infinie
def infini(n):
    return infini(n - 1)  # RecursionError !

# ERREUR : cas de base jamais atteint
def faux(n):
    if n == 0:
        return 0
    return faux(n + 1)  # n grossit → jamais 0 !
```


## En un schéma

```mermaid
flowchart TD
  A[factorielle n] --> B{n == 0 ?}
  B -->|oui · cas de base| C[retourne 1]
  B -->|non| D[n × factorielle n-1]
```

> [!danger] Piège mortel
> Oublier ou mal poser le **cas de base** → récursion infinie → débordement de pile (stack overflow). Toujours garantir que chaque appel se rapproche du cas de base.

> [!question] Révision
> - Que doit toujours contenir une fonction récursive ? → un cas de base.
> - Risque d'une récursion mal bornée ? → stack overflow.

---

*Fiche Babbus — BabbusTeam — avril 2026*
