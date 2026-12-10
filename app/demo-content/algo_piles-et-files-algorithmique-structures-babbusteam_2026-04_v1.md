# Piles et Files — Structures de Données LIFO & FIFO

**Domaine :** Algorithmique  
**Tags :** Algorithmique, structures  
**Auteur :** BabbusTeam | **Date :** 2026-04 | **Version :** v1

---

> [!abstract] En bref
> **Pile** (LIFO, dernier entré premier sorti) et **file** (FIFO, premier entré premier sorti) sont deux structures de données linéaires fondamentales.

## 1. La Pile (Stack) — LIFO

**LIFO = Last In, First Out** (dernier entré, premier sorti)

Analogie : une pile d'assiettes — on pose et retire toujours par le dessus.

### Opérations fondamentales

| Opération | Description | Complexité |
|---|---|---|
| `push(x)` | Empiler un élément | O(1) |
| `pop()` | Dépiler le sommet | O(1) |
| `peek()` / `top()` | Lire le sommet sans retirer | O(1) |
| `is_empty()` | Vérifier si vide | O(1) |

### Implémentation Python

```python
class Pile:
    def __init__(self):
        self._data = []
    
    def push(self, element):
        self._data.append(element)
    
    def pop(self):
        if self.est_vide():
            raise IndexError("Pile vide")
        return self._data.pop()
    
    def peek(self):
        if self.est_vide():
            raise IndexError("Pile vide")
        return self._data[-1]
    
    def est_vide(self):
        return len(self._data) == 0
    
    def __len__(self):
        return len(self._data)

# Utilisation
p = Pile()
p.push(1)
p.push(2)
p.push(3)
print(p.pop())   # 3 — dernier entré, premier sorti
print(p.peek())  # 2 — lit sans retirer
```

### Cas d'usage des piles
- **Pile d'appels** (call stack) — gestion de la récursion
- **Annulation (undo/redo)** dans les éditeurs
- **Vérification de parenthèses** dans les parseurs
- **Évaluation d'expressions** mathématiques (notation postfixe)
- **Algorithme DFS** (parcours en profondeur)

---

## 2. Vérification de parenthèses avec une pile

```python
def parentheses_equilibrees(expression):
    pile = []
    ouvrants = "([{"
    fermants = ")]}"
    paires = {')': '(', ']': '[', '}': '{'}
    
    for char in expression:
        if char in ouvrants:
            pile.append(char)
        elif char in fermants:
            if not pile or pile[-1] != paires[char]:
                return False
            pile.pop()
    
    return len(pile) == 0

print(parentheses_equilibrees("([{}])"))  # True
print(parentheses_equilibrees("([)]"))    # False
```

---

## 3. La File (Queue) — FIFO

**FIFO = First In, First Out** (premier entré, premier sorti)

Analogie : une file d'attente — on entre par l'arrière, on sort par l'avant.

### Opérations fondamentales

| Opération | Description | Complexité |
|---|---|---|
| `enqueue(x)` | Enfiler à l'arrière | O(1) |
| `dequeue()` | Défiler depuis l'avant | O(1) |
| `front()` | Lire le premier | O(1) |
| `is_empty()` | Vérifier si vide | O(1) |

### Implémentation avec collections.deque

```python
from collections import deque

class File:
    def __init__(self):
        self._data = deque()
    
    def enfiler(self, element):
        self._data.append(element)        # ajout à droite
    
    def defiler(self):
        if self.est_vide():
            raise IndexError("File vide")
        return self._data.popleft()       # retrait à gauche — O(1)
    
    def front(self):
        return self._data[0]
    
    def est_vide(self):
        return len(self._data) == 0

# Utilisation
f = File()
f.enfiler("Alice")
f.enfiler("Bob")
f.enfiler("Charlie")
print(f.defiler())   # "Alice" — premier entré, premier sorti
print(f.front())     # "Bob"
```

> Pourquoi `deque` et pas `list` ? `list.pop(0)` est O(n) car il décale tous les éléments.
> `deque.popleft()` est O(1).

### Cas d'usage des files
- **Gestion des tâches** (job scheduling)
- **Parcours BFS** (en largeur) dans les graphes
- **Tampons d'entrée/sortie** (buffers)
- **Systèmes de messagerie** (queues de messages)
- **Gestion d'imprimantes** / serveurs web

---

## 4. File à deux extrémités (Deque)

La `deque` Python permet d'ajouter/retirer des deux côtés en O(1) :

```python
from collections import deque

d = deque()
d.append(1)        # ajoute à droite
d.appendleft(0)    # ajoute à gauche
d.pop()            # retire à droite
d.popleft()        # retire à gauche
```

---

## 5. Comparatif Pile vs File

| Critère | Pile (Stack) | File (Queue) |
|---|---|---|
| Ordre | LIFO | FIFO |
| Insertion | push() — sommet | enqueue() — arrière |
| Retrait | pop() — sommet | dequeue() — avant |
| Usage DFS/BFS | DFS (profondeur) | BFS (largeur) |


## En un schéma

```mermaid
flowchart LR
  A[Pile · LIFO] --> B[push/pop au sommet]
  C[File · FIFO] --> D[enfile en queue, défile en tête]
```

> [!tip] Où on les retrouve
> Pile : annuler/refaire (Ctrl+Z), appels de fonctions, parcours en profondeur. File : impressions, traitement de tâches, parcours en largeur.

> [!question] Révision
> - LIFO vs FIFO ? → pile (dernier entré sorti) vs file (premier entré sorti).
> - Quelle structure pour un Ctrl+Z ? → une pile.

---

*Fiche Babbus — BabbusTeam — avril 2026*
