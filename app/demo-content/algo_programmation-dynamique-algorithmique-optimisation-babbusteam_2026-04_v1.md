# Programmation Dynamique — Optimisation par Mémoïsation

**Domaine :** Algorithmique  
**Tags :** Algorithmique, optimisation  
**Auteur :** BabbusTeam | **Date :** 2026-04 | **Version :** v1

---

> [!abstract] En bref
> La **programmation dynamique** résout un problème en combinant les solutions de sous-problèmes qui se recoupent, en les **mémorisant** pour ne pas les recalculer.

## 1. Définition

La **programmation dynamique** (PD) est une technique d'optimisation qui résout des problèmes complexes en les décomposant en **sous-problèmes qui se chevauchent**, en stockant les résultats pour éviter de les recalculer.

**Conditions d'applicabilité :**
1. **Sous-structure optimale** : la solution optimale se compose de solutions optimales de sous-problèmes
2. **Chevauchement de sous-problèmes** : les mêmes sous-problèmes apparaissent plusieurs fois

---

## 2. Deux approches

### Top-Down (Mémoïsation)
- Résout récursivement, stocke les résultats dans un cache
- Naturel à écrire, paresseux (calcule seulement ce qui est nécessaire)

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)
# O(n) avec cache vs O(2ⁿ) sans cache
```

### Bottom-Up (Tabulation)
- Résout itérativement depuis les cas de base
- Plus efficace en mémoire, pas de pile d'appels

```python
def fibonacci(n):
    if n <= 1:
        return n
    dp = [0] * (n + 1)
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]
# Encore mieux : seulement O(1) d'espace
def fibonacci_opt(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
```

---

## 3. Problème du sac à dos (0/1 Knapsack)

**Problème :** n objets de poids `w[i]` et valeur `v[i]`, sac de capacité W.  
Maximiser la valeur sans dépasser la capacité.

```python
def sac_a_dos(poids, valeurs, capacite):
    n = len(poids)
    # dp[i][c] = valeur max avec les i premiers objets et capacité c
    dp = [[0] * (capacite + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for c in range(capacite + 1):
            # Ne pas prendre l'objet i
            dp[i][c] = dp[i-1][c]
            # Prendre l'objet i (si possible)
            if poids[i-1] <= c:
                valeur_avec = dp[i-1][c - poids[i-1]] + valeurs[i-1]
                dp[i][c] = max(dp[i][c], valeur_avec)
    
    return dp[n][capacite]

# Exemple
poids  = [2, 3, 4, 5]
valeurs = [3, 4, 5, 6]
capacite = 8
print(sac_a_dos(poids, valeurs, capacite))  # 10
```

**Complexité :** O(n × W) en temps et espace

---

## 4. Plus Longue Sous-Séquence Commune (LCS)

**Problème :** Trouver la plus longue sous-séquence commune à deux chaînes.

```python
def lcs(s1, s2):
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    
    return dp[m][n]

print(lcs("ABCBDAB", "BDCAB"))  # 4 (BCAB ou BDAB)
```

---

## 5. Comparatif avec d'autres approches

| Approche | Idée | Complexité | Usage |
|---|---|---|---|
| Brute force | Essayer toutes les solutions | Exponentielle | Petits problèmes |
| Glouton | Meilleur choix local | Linéaire | Problèmes avec propriété gloutonne |
| Diviser pour régner | Sous-problèmes indépendants | O(n log n) | Tri fusion, quicksort |
| Programmation dynamique | Sous-problèmes chevauchants | Polynomiale | Optimisation |

---

## 6. Problèmes classiques

| Problème | Complexité PD |
|---|---|
| Fibonacci | O(n) |
| Sac à dos (0/1) | O(n × W) |
| LCS | O(m × n) |
| Chemin minimum dans une grille | O(m × n) |
| Distance d'édition (Levenshtein) | O(m × n) |
| Partition de chaîne palindrome | O(n²) |


## En un schéma

```mermaid
flowchart LR
  A[Problème] --> B[Sous-problèmes qui se chevauchent]
  B --> C[Mémorisation des résultats]
  C --> D[Solution optimale recomposée]
```

> [!tip] Deux approches
> Top-down (récursion + mémoïsation) ou bottom-up (table remplie itérativement). Condition d'usage : sous-problèmes chevauchants + sous-structure optimale.

> [!question] Révision
> - Que mémorise-t-on en PD ? → les résultats des sous-problèmes déjà calculés.
> - Exemple classique ? → suite de Fibonacci, sac à dos.

---

*Fiche Babbus — BabbusTeam — avril 2026*
