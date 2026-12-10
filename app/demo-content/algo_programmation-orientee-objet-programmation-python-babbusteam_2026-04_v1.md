# Programmation Orientée Objet (POO) — Concepts Fondamentaux

**Domaine :** Programmation  
**Tags :** Programmation, Python  
**Auteur :** BabbusTeam | **Date :** 2026-04 | **Version :** v1

---

> [!abstract] En bref
> La **POO** organise le code autour d'**objets** regroupant données (attributs) et comportements (méthodes). Quatre piliers : encapsulation, héritage, polymorphisme, abstraction.

## 1. Les 4 piliers de la POO

| Pilier | Description |
|---|---|
| **Encapsulation** | Regrouper données et comportements dans un objet |
| **Abstraction** | Masquer la complexité interne |
| **Héritage** | Réutiliser et étendre des classes existantes |
| **Polymorphisme** | Une même interface, plusieurs comportements |

---

## 2. Classe et Objet

```python
class Etudiant:
    # Attribut de classe (partagé par toutes les instances)
    etablissement = "EPSI-WIS"
    
    def __init__(self, nom, prenom, niveau):
        # Attributs d'instance
        self.nom = nom
        self.prenom = prenom
        self.niveau = niveau
        self._notes = []       # _ : convention "protégé"
    
    def ajouter_note(self, note):
        if 0 <= note <= 20:
            self._notes.append(note)
    
    def moyenne(self):
        if not self._notes:
            return 0
        return sum(self._notes) / len(self._notes)
    
    def __str__(self):
        return f"{self.prenom} {self.nom} ({self.niveau})"
    
    def __repr__(self):
        return f"Etudiant('{self.nom}', '{self.prenom}', '{self.niveau}')"

# Création d'instances (objets)
pablo = Etudiant("Guercio", "Pablo", "M1")
pablo.ajouter_note(15)
pablo.ajouter_note(17)
print(pablo)           # Pablo (M1)
print(pablo.moyenne()) # 16.0
```

---

## 3. Encapsulation — Propriétés (@property)

```python
class CompteBancaire:
    def __init__(self, solde_initial):
        self.__solde = solde_initial   # __ : attribut privé
    
    @property
    def solde(self):
        return self.__solde
    
    @solde.setter
    def solde(self, montant):
        if montant < 0:
            raise ValueError("Le solde ne peut pas être négatif")
        self.__solde = montant
    
    def deposer(self, montant):
        if montant <= 0:
            raise ValueError("Montant invalide")
        self.__solde += montant

compte = CompteBancaire(1000)
print(compte.solde)     # 1000 — via le getter
compte.solde = 500      # via le setter
# compte.__solde        # AttributeError — attribut privé
```

---

## 4. Héritage

```python
class Animal:
    def __init__(self, nom):
        self.nom = nom
    
    def parler(self):
        return "..."
    
    def __str__(self):
        return f"{self.__class__.__name__}({self.nom})"

class Chien(Animal):
    def parler(self):
        return "Woof!"
    
    def rapporter(self):
        return f"{self.nom} rapporte la balle"

class Chat(Animal):
    def parler(self):
        return "Miaou!"

# Héritage multiple
class ChienGuide(Chien):
    def __init__(self, nom, proprietaire):
        super().__init__(nom)          # appel du constructeur parent
        self.proprietaire = proprietaire

rex = Chien("Rex")
print(rex.parler())    # Woof!
print(isinstance(rex, Animal))  # True — rex EST un Animal
```

---

## 5. Polymorphisme

```python
animaux = [Chien("Rex"), Chat("Mimi"), Chien("Buddy")]

# Même interface parler(), comportements différents
for animal in animaux:
    print(f"{animal.nom} dit : {animal.parler()}")

# Rex dit : Woof!
# Mimi dit : Miaou!
# Buddy dit : Woof!
```

---

## 6. Classes abstraites

```python
from abc import ABC, abstractmethod

class Forme(ABC):
    @abstractmethod
    def aire(self) -> float:
        pass
    
    @abstractmethod
    def perimetre(self) -> float:
        pass
    
    def description(self):
        return f"Aire={self.aire():.2f}, Périmètre={self.perimetre():.2f}"

class Rectangle(Forme):
    def __init__(self, largeur, hauteur):
        self.largeur = largeur
        self.hauteur = hauteur
    
    def aire(self):
        return self.largeur * self.hauteur
    
    def perimetre(self):
        return 2 * (self.largeur + self.hauteur)

class Cercle(Forme):
    import math
    def __init__(self, rayon):
        self.rayon = rayon
    
    def aire(self):
        import math
        return math.pi * self.rayon ** 2
    
    def perimetre(self):
        import math
        return 2 * math.pi * self.rayon

# Forme()  # TypeError : impossible d'instancier une classe abstraite
r = Rectangle(4, 5)
print(r.description())  # Aire=20.00, Périmètre=18.00
```

---

## 7. Méthodes spéciales (Dunder methods)

| Méthode | Déclenchée par |
|---|---|
| `__init__` | Création de l'objet |
| `__str__` | `print(obj)`, `str(obj)` |
| `__repr__` | Représentation debug |
| `__len__` | `len(obj)` |
| `__eq__` | `obj1 == obj2` |
| `__lt__` | `obj1 < obj2` |
| `__add__` | `obj1 + obj2` |
| `__iter__` | `for x in obj` |


## En un schéma

```mermaid
flowchart TD
  A[POO] --> B[Encapsulation · masquer l'interne]
  A --> C[Héritage · réutiliser/spécialiser]
  A --> D[Polymorphisme · une interface, N formes]
  A --> E[Abstraction · l'essentiel]
```

> [!tip] Classe vs objet
> La **classe** est le plan (la recette) ; l'**objet** est une instance concrète (le plat). Une classe → autant d'objets qu'on veut.

> [!question] Révision
> - Cite les 4 piliers de la POO. → encapsulation, héritage, polymorphisme, abstraction.
> - Classe vs objet ? → modèle vs instance.

---

*Fiche Babbus — BabbusTeam — avril 2026*
