# Complexité Algorithmique — Notation Big-O

**Domaine :** Algorithmique  
**Tags :** Algorithmique, BigO  
**Auteur :** BabbusTeam | **Date :** 2026-04 | **Version :** v1

---

> [!abstract] En bref
> La **notation Big-O** décrit comment le temps (ou la mémoire) d'un algorithme croît avec la taille des données. C'est le langage de l'efficacité algorithmique.

## 1. Qu'est-ce que la complexité ?

La complexité algorithmique mesure la quantité de **ressources** (temps ou mémoire) consommée par un algorithme en fonction de la **taille de l'entrée n**.

On distingue :
- **Complexité temporelle** : nombre d'opérations effectuées
- **Complexité spatiale** : quantité de mémoire utilisée

---

## 2. La notation Big-O

La notation **O(f(n))** décrit le comportement **dans le pire cas** quand n tend vers l'infini.  
On ignore les constantes et les termes dominés : `3n² + 5n + 2` → **O(n²)**

### Complexités courantes (du plus rapide au plus lent)

| Notation | Nom | Exemple |
|---|---|---|
| O(1) | Constante | Accès à un tableau par index |
| O(log n) | Logarithmique | Recherche dichotomique |
| O(n) | Linéaire | Parcours d'une liste |
| O(n log n) | Quasi-linéaire | Tri fusion (merge sort) |
| O(n²) | Quadratique | Tri à bulles, boucles imbriquées |
| O(2ⁿ) | Exponentielle | Sous-ensembles, backtracking naïf |
| O(n!) | Factorielle | Permutations (voyageur de commerce) |

---

## 3. Règles de calcul

### Règle de la somme (séquences)
```
f(n) = O(g(n))  →  O(f) + O(g) = O(max(f, g))
```
Exemple : une boucle O(n) suivie d'une autre O(n²) → **O(n²)**

### Règle du produit (boucles imbriquées)
```
for i in range(n):          # O(n)
    for j in range(n):      # O(n)
        operation()         # O(1)
# Total : O(n × n) = O(n²)
```

### Boucles logarithmiques
```python
i = n
while i > 1:
    i = i // 2   # on divise par 2 à chaque tour
# Nombre d'itérations : log₂(n) → O(log n)
```

---

## 4. Exemples concrets en Python

### O(1) — Accès direct
```python
def premier_element(liste):
    return liste[0]  # toujours 1 opération
```

### O(n) — Recherche linéaire
```python
def chercher(liste, cible):
    for element in liste:
        if element == cible:
            return True
    return False
```

### O(n²) — Vérification des doublons (naïf)
```python
def a_doublon(liste):
    for i in range(len(liste)):
        for j in range(i + 1, len(liste)):
            if liste[i] == liste[j]:
                return True
    return False
# Mieux : O(n) avec un set
```

### O(log n) — Recherche dichotomique
```python
def recherche_dichotomique(liste, cible):
    gauche, droite = 0, len(liste) - 1
    while gauche <= droite:
        milieu = (gauche + droite) // 2
        if liste[milieu] == cible:
            return milieu
        elif liste[milieu] < cible:
            gauche = milieu + 1
        else:
            droite = milieu - 1
    return -1
```

---

## 5. Complexité spatiale

| Algorithme | Espace |
|---|---|
| Tri par insertion | O(1) — en place |
| Tri fusion | O(n) — tableau auxiliaire |
| Récursion profonde | O(n) — pile d'appels |
| Tableau 2D n×n | O(n²) |

---

## 6. Bonnes pratiques

- Toujours analyser la complexité **avant** d'optimiser
- Préférer les structures adaptées : `set` pour O(1) de recherche vs list O(n)
- Un algorithme O(n log n) est souvent le meilleur atteignable pour le tri
- La complexité spatiale compte autant que temporelle sur de grands volumes


## En un schéma

```mermaid
flowchart LR
  A[O(1) constant] --> B[O(log n)] --> C[O(n)] --> D[O(n log n)] --> E[O(n²)] --> F[O(2ⁿ)]
```

> [!warning] Piège classique
> Big-O décrit le comportement **asymptotique** (grandes données). Pour de petites entrées, un algo « moins bon » en Big-O peut être plus rapide (constantes cachées).

> [!question] Révision
> - Complexité d'une recherche dichotomique ? → O(log n).
> - O(n²), c'est typiquement quoi ? → des boucles imbriquées.

---

*Fiche Babbus — BabbusTeam — avril 2026*
