#!/usr/bin/env python3
"""Conversion txt -> md enrichi.
 - écrit <slug>-babbusteam_2026-06_v1.md (corps riche : callouts, mermaid, tables, Révision)
 - supprime le .txt correspondant
 - met à jour seed.json (filename .txt->.md)
 - écrit /tmp/convert_txt.sql : UPDATE en base (préserve id/commentaires/likes)
doc_patch_* est laissé en txt (échantillon de doc texte brut).
"""
import json
from pathlib import Path

UP = Path(__file__).resolve().parent.parent / "demo-content"
SUFFIX = "-babbusteam_2026-06_v1"

FICHES = {}  # slug (sans suffixe ni extension) -> body md
def add(slug, body): FICHES[slug] = body.strip() + "\n"

# ── ASTRO ────────────────────────────────────────────────────────────────────
add("astro_cycle-de-vie-etoiles", r"""
# Le cycle de vie des étoiles

> [!abstract] En bref
> Une étoile naît d'un nuage de gaz, brille en fusionnant l'hydrogène, puis meurt
> d'une façon dictée par sa **masse** : naine blanche pour les petites, supernova
> puis trou noir pour les géantes.

## 1. Les grandes étapes

```mermaid
flowchart LR
  A[Nébuleuse] --> B[Protoétoile]
  B --> C[Séquence principale · fusion H]
  C --> D[Géante rouge]
  D --> E{Masse ?}
  E -->|faible| F[Naine blanche]
  E -->|forte| G[Supernova → étoile à neutrons / trou noir]
```

## 2. Le moteur : la fusion

L'étoile équilibre deux forces : la **gravité** qui la comprime et la **pression**
de la fusion nucléaire qui la dilate. Tant que le carburant (hydrogène) dure,
l'équilibre tient.

| Masse de l'étoile | Fin de vie |
|-------------------|-----------|
| ~comme le Soleil | Géante rouge → naine blanche |
| Très massive (>8 ☉) | Supernova → étoile à neutrons ou trou noir |

## 3. Le rôle cosmique

Les éléments lourds (carbone, fer…) sont forgés dans les étoiles et dispersés par
les supernovas. **Nous sommes faits de poussière d'étoiles.**

> [!warning] Piège classique
> Le destin d'une étoile dépend de sa **masse**, pas de sa taille apparente. Une
> étoile massive vit *moins* longtemps : elle brûle son carburant beaucoup plus vite.

> [!question] Révision
> - Qu'est-ce qui détermine la fin d'une étoile ? → sa masse.
> - D'où viennent les éléments lourds ? → de la fusion stellaire et des supernovas.
""")

add("astro_trous-noirs", r"""
# Les trous noirs

> [!abstract] En bref
> Un trou noir est une région où la gravité est si intense que **rien ne peut
> s'échapper**, pas même la lumière. Frontière de non-retour : l'horizon des événements.

## 1. Anatomie

```mermaid
flowchart LR
  A[Singularité · centre] --> B[Horizon des événements · point de non-retour]
  B --> C[Au-delà : la lumière s'échappe encore]
```

- **Singularité** : point central de densité théoriquement infinie.
- **Horizon des événements** : surface au-delà de laquelle la vitesse de libération
  dépasse celle de la lumière.

## 2. Origine et types

| Type | Masse | Origine |
|------|-------|---------|
| Stellaire | quelques ☉ | Effondrement d'une étoile massive |
| Supermassif | millions à milliards ☉ | Au centre des galaxies |

## 3. Comment les « voir » ?

On les détecte **indirectement** : disque d'accrétion brûlant, étoiles en orbite
autour d'un point invisible, ondes gravitationnelles de fusions. Première image
réelle : M87* (2019).

> [!warning] Piège classique
> Un trou noir n'« aspire » pas tout comme un aspirateur cosmique. À distance, sa
> gravité est celle d'un astre normal de même masse : remplacer le Soleil par un
> trou noir de même masse ne changerait pas l'orbite terrestre.

> [!question] Révision
> - Qu'est-ce que l'horizon des événements ? → la frontière de non-retour.
> - Comment détecte-t-on un trou noir ? → indirectement (disque, orbites, ondes).
""")

# ── BIO ──────────────────────────────────────────────────────────────────────
add("bio_classification-vivant", r"""
# La classification du vivant

> [!abstract] En bref
> Pour ordonner des millions d'espèces, la biologie utilise une **classification
> emboîtée** fondée sur la parenté évolutive : du plus large (domaine) au plus
> précis (espèce).

## 1. Les rangs taxonomiques

```mermaid
flowchart TD
  A[Domaine] --> B[Règne] --> C[Embranchement] --> D[Classe]
  D --> E[Ordre] --> F[Famille] --> G[Genre] --> H[Espèce]
```

> [!tip] Mnémotechnique
> **D**omaine, **R**ègne, **E**mbranchement, **C**lasse, **O**rdre, **F**amille,
> **G**enre, **E**spèce. L'humain : Eucaryotes → Animaux → Chordés → Mammifères →
> Primates → Hominidés → *Homo* → *Homo sapiens*.

## 2. Les trois domaines

| Domaine | Caractère |
|---------|-----------|
| Bactéries | Procaryotes (sans noyau) |
| Archées | Procaryotes des milieux extrêmes |
| Eucaryotes | Cellules à noyau (animaux, plantes, champignons) |

## 3. Nom d'espèce : la binomiale

Système de Linné : **Genre + espèce** en latin, italique (*Homo sapiens*,
*Canis lupus*). Universel, indépendant de la langue.

> [!warning] Piège classique
> La classification moderne suit la **phylogénie** (l'arbre évolutif réel), pas
> seulement la ressemblance. La baleine est un mammifère, pas un poisson.

> [!question] Révision
> - Quel est le rang le plus précis ? → l'espèce.
> - Qu'est-ce que la nomenclature binomiale ? → Genre + espèce en latin.
""")

add("bio_ecosystemes", r"""
# Les écosystèmes

> [!abstract] En bref
> Un écosystème = une communauté d'êtres vivants (biocénose) + leur milieu
> physique (biotope) + leurs interactions. L'énergie y circule, la matière y est
> recyclée.

## 1. Chaîne et flux d'énergie

```mermaid
flowchart LR
  A[Producteurs · plantes] --> B[Consommateurs primaires · herbivores]
  B --> C[Consommateurs secondaires · carnivores]
  C --> D[Décomposeurs · recyclent]
  D --> A
```

| Maillon | Rôle |
|---------|------|
| Producteurs | Captent l'énergie solaire (photosynthèse) |
| Consommateurs | Se nourrissent d'autres organismes |
| Décomposeurs | Recyclent la matière morte → sels minéraux |

## 2. Deux principes

- **L'énergie circule** (du soleil aux décomposeurs) et se dissipe : flux à sens unique.
- **La matière est recyclée** en boucle (cycles du carbone, de l'azote).

## 3. Équilibres et fragilité

Un écosystème est dynamique mais sensible : retirer un maillon (prédateur,
pollinisateur) peut déséquilibrer toute la chaîne (effet domino).

> [!warning] Piège classique
> L'énergie ne « tourne » pas : elle entre (soleil) et sort (chaleur). Seule la
> **matière** est recyclée en cycle. À chaque maillon, ~90 % de l'énergie est perdue.

> [!question] Révision
> - Différence biotope / biocénose ? → milieu physique vs communauté vivante.
> - Que recyclent les décomposeurs ? → la matière organique morte.
""")

# ── CHIMIE ───────────────────────────────────────────────────────────────────
add("chimie_etats-de-la-matiere", r"""
# Les états de la matière

> [!abstract] En bref
> La matière existe en trois états courants — solide, liquide, gaz — qui se
> distinguent par l'agitation et l'arrangement des particules. Les changements
> d'état dépendent de la température et de la pression.

## 1. Les transitions

```mermaid
flowchart LR
  S[Solide] -->|fusion| L[Liquide] -->|vaporisation| G[Gaz]
  G -->|liquéfaction| L -->|solidification| S
  S -->|sublimation| G
```

| État | Forme | Volume | Particules |
|------|-------|--------|------------|
| Solide | Fixe | Fixe | Serrées, ordonnées |
| Liquide | Variable | Fixe | Proches, mobiles |
| Gaz | Variable | Variable | Éloignées, agitées |

## 2. Le rôle de l'énergie

Chauffer = augmenter l'agitation des particules. À une température seuil, les
liaisons cèdent et l'état change. Pendant un changement d'état, la **température
reste constante** (toute l'énergie sert à rompre les liaisons).

## 3. Au-delà des trois états

Le **plasma** (gaz ionisé, étoiles, néons) est le 4e état le plus courant de
l'Univers.

> [!warning] Piège classique
> Pendant l'ébullition, l'eau reste à 100 °C même si on chauffe plus fort :
> l'énergie supplémentaire sert au changement d'état, pas à monter en température.

> [!question] Révision
> - Comment s'appelle solide → gaz directement ? → la sublimation.
> - Que fait la température pendant un changement d'état ? → elle stagne.
""")

add("chimie_reactions-chimiques", r"""
# Les réactions chimiques

> [!abstract] En bref
> Une réaction chimique transforme des **réactifs** en **produits** par
> réarrangement des atomes. Rien ne se crée : la matière (les atomes) est conservée.

## 1. Le schéma général

```mermaid
flowchart LR
  A[Réactifs] -->|réarrangement des liaisons| B[Produits]
```

Exemple — combustion du méthane :
```
CH₄ + 2 O₂ → CO₂ + 2 H₂O
```

## 2. La conservation : l'équilibrage

> [!tip] Loi de Lavoisier
> « Rien ne se perd, rien ne se crée, tout se transforme. » Le **nombre d'atomes
> de chaque élément** est identique avant et après : c'est pourquoi on équilibre
> les équations avec des coefficients.

## 3. Types de réactions

| Type | Exemple |
|------|---------|
| Combustion | Carburant + O₂ → CO₂ + H₂O |
| Acide-base | Acide + base → sel + eau |
| Oxydoréduction | Transfert d'électrons (rouille) |
| Synthèse | A + B → AB |

Une réaction libère (exothermique) ou absorbe (endothermique) de l'énergie.

> [!warning] Piège classique
> Équilibrer une équation ne change **jamais** les formules chimiques (indices),
> uniquement les **coefficients** devant les molécules.

> [!question] Révision
> - Que conserve une réaction chimique ? → les atomes (loi de Lavoisier).
> - Exo vs endothermique ? → libère vs absorbe de l'énergie.
""")

# ── CINEMA ───────────────────────────────────────────────────────────────────
add("cinema_histoire-du-cinema", r"""
# Petite histoire du cinéma

> [!abstract] En bref
> Du Cinématographe Lumière (1895) au numérique, le cinéma a connu des révolutions
> techniques majeures — le son, la couleur, le numérique — qui ont à chaque fois
> redéfini le langage filmique.

## 1. Frise des grandes ruptures

```mermaid
flowchart LR
  A[1895 · Lumière, muet] --> B[1927 · le parlant]
  B --> C[~1935 · la couleur]
  C --> D[Nouvelle Vague · années 60]
  D --> E[~2000 · numérique et CGI]
```

## 2. Repères

| Période | Apport |
|---------|--------|
| 1895-1927 | Cinéma muet, burlesque (Chaplin), montage (Eisenstein) |
| 1927+ | Le parlant bouleverse le jeu et le récit |
| Âge d'or hollywoodien | Studios, genres codifiés |
| Nouvelle Vague | Caméra légère, liberté, auteur (Godard, Truffaut) |
| Numérique | CGI, montage non linéaire, diffusion en streaming |

## 3. Frères Lumière vs Méliès

> [!tip] Deux ADN du cinéma
> **Lumière** = le réel, le documentaire (*L'Arrivée d'un train*). **Méliès** =
> la magie, la fiction, les trucages (*Le Voyage dans la Lune*). Tout le cinéma
> oscille encore entre ces deux pôles.

> [!question] Révision
> - Année du parlant ? → 1927.
> - Que représentent Lumière et Méliès ? → le réel documentaire vs la fiction à trucages.
""")

# ── CUISINE ──────────────────────────────────────────────────────────────────
add("cuisine_equilibre-alimentaire", r"""
# L'équilibre alimentaire

> [!abstract] En bref
> Bien manger = couvrir ses besoins en **macronutriments** (glucides, protéines,
> lipides) et **micronutriments** (vitamines, minéraux), en quantités adaptées et
> variées. Aucun aliment n'est complet à lui seul.

## 1. Les macronutriments

```mermaid
flowchart TD
  A[Énergie alimentaire] --> B[Glucides · carburant · 4 kcal/g]
  A --> C[Protéines · construction · 4 kcal/g]
  A --> D[Lipides · réserve, hormones · 9 kcal/g]
```

| Nutriment | Rôle | Sources |
|-----------|------|---------|
| Glucides | Énergie rapide/lente | Céréales, fruits, légumes |
| Protéines | Muscles, enzymes | Viande, œufs, légumineuses |
| Lipides | Énergie, membranes | Huiles, poissons gras, noix |
| Fibres | Transit, satiété | Légumes, complets |

## 2. Les bons réflexes

- **Variété** : aucun aliment ne contient tout.
- **Légumes et fruits** à chaque repas.
- **Limiter** sucres rapides ajoutés et ultra-transformés.
- **Hydratation** : ~1,5 L d'eau/jour.

> [!warning] Piège classique
> Les lipides ne sont pas « l'ennemi » : les bons gras (oméga-3, huile d'olive)
> sont essentiels. C'est l'**excès** et les gras trans transformés qui posent problème.

> [!question] Révision
> - Quel macronutriment apporte 9 kcal/g ? → les lipides.
> - Rôle principal des protéines ? → construction (muscles, enzymes).
""")

# ── DROIT ────────────────────────────────────────────────────────────────────
add("droit_types-de-contrats", r"""
# Les grands types de contrats

> [!abstract] En bref
> Un contrat est un **accord de volontés** créant des obligations. Le droit en
> distingue de nombreuses catégories selon la réciprocité, la forme et l'objet.

## 1. Conditions de validité

```mermaid
flowchart LR
  A[Consentement libre et éclairé] --> D[Contrat valable]
  B[Capacité juridique des parties] --> D
  C[Contenu licite et certain] --> D
```

Sans l'une de ces conditions, le contrat peut être **nul**.

## 2. Grandes catégories

| Critère | Types |
|---------|-------|
| Réciprocité | Synallagmatique (obligations mutuelles) vs unilatéral |
| Contrepartie | À titre onéreux vs gratuit |
| Durée | À durée déterminée (CDD) vs indéterminée (CDI) |
| Exemples courants | Vente, bail, travail, prestation de service |

## 3. La force obligatoire

> [!tip] Principe clé
> « Le contrat fait la loi des parties » (art. 1103 du Code civil). Une fois signé
> valablement, il s'impose : on ne peut s'en défaire unilatéralement, sauf clause
> ou accord.

> [!warning] Piège classique
> Un contrat n'a pas toujours besoin d'être écrit pour exister (l'achat d'un pain
> est un contrat de vente). L'écrit sert surtout de **preuve** et est exigé pour
> certains actes (vente immobilière).

> [!question] Révision
> - Quelles sont les 3 conditions de validité ? → consentement, capacité, contenu licite.
> - Que signifie « force obligatoire » ? → le contrat s'impose aux parties comme une loi.
""")

# ── ÉCO ──────────────────────────────────────────────────────────────────────
add("eco_inflation", r"""
# L'inflation

> [!abstract] En bref
> L'inflation est la **hausse générale et durable des prix**, qui érode le pouvoir
> d'achat de la monnaie. Mesurée par l'indice des prix à la consommation (IPC).

## 1. Les causes

```mermaid
flowchart TD
  A[Inflation] --> B[Par la demande · trop d'achats vs offre]
  A --> C[Par les coûts · matières/salaires en hausse]
  A --> D[Monétaire · trop de monnaie en circulation]
```

## 2. Effets

| Touché | Effet |
|--------|-------|
| Épargnants | Perte de valeur de l'argent dormant |
| Emprunteurs | Avantagés (remboursent en monnaie « dévaluée ») |
| Salariés | Perte si salaires ne suivent pas |

## 3. Le rôle des banques centrales

> [!tip] Le levier des taux
> Pour freiner l'inflation, la banque centrale **monte les taux directeurs** :
> le crédit coûte plus cher → moins de consommation/investissement → la pression
> sur les prix retombe. Cible usuelle : ~2 %/an.

> [!warning] Piège classique
> Un peu d'inflation (~2 %) est **sain** : elle huile l'économie. C'est l'inflation
> forte (ou la déflation, baisse des prix) qui est dangereuse.

> [!question] Révision
> - Qui est avantagé par l'inflation ? → les emprunteurs.
> - Quel outil contre l'inflation ? → la hausse des taux directeurs.
""")

add("eco_mondialisation", r"""
# La mondialisation

> [!abstract] En bref
> Processus d'**intégration croissante** des économies, cultures et populations à
> l'échelle planétaire, porté par le commerce, les transports et le numérique.

## 1. Les flux mondiaux

```mermaid
flowchart LR
  A[Marchandises] --> Z[Mondialisation]
  B[Capitaux] --> Z
  C[Informations] --> Z
  D[Personnes] --> Z
```

## 2. Moteurs et acteurs

| Moteur | Exemple |
|--------|---------|
| Baisse des coûts de transport | Conteneurisation |
| Numérique | Échanges instantanés, délocalisation de services |
| Libre-échange | Accords commerciaux, OMC |
| Acteurs | Firmes multinationales, États, ONG |

## 3. Atouts et critiques

- **Atouts** : croissance, accès aux biens, diffusion des savoirs.
- **Critiques** : inégalités, dépendances, impact environnemental, uniformisation culturelle.

> [!warning] Piège classique
> La mondialisation n'est ni « bonne » ni « mauvaise » en soi : elle crée des
> gagnants et des perdants. Le débat porte sur sa **régulation**, pas sur son existence.

> [!question] Révision
> - Cite deux flux de la mondialisation. → marchandises, capitaux (ou info, personnes).
> - Une critique majeure ? → creusement des inégalités / impact environnemental.
""")

# ── ENVIRONNEMENT ────────────────────────────────────────────────────────────
add("environnement_cycle-de-leau", r"""
# Le cycle de l'eau

> [!abstract] En bref
> L'eau circule en permanence entre océans, atmosphère et continents, sous l'effet
> du soleil et de la gravité. Un cycle fermé : la quantité totale d'eau sur Terre
> est quasi constante.

## 1. Les étapes

```mermaid
flowchart LR
  A[Évaporation · océans] --> B[Condensation · nuages]
  B --> C[Précipitations · pluie, neige]
  C --> D[Ruissellement / infiltration]
  D --> A
```

| Étape | Mécanisme |
|-------|-----------|
| Évaporation | Le soleil transforme l'eau liquide en vapeur |
| Condensation | La vapeur refroidit et forme les nuages |
| Précipitations | L'eau retombe (pluie, neige, grêle) |
| Ruissellement | Retour vers rivières, nappes, océans |

## 2. Réservoirs

97 % de l'eau est **salée** (océans). L'eau douce accessible (rivières, nappes)
ne représente qu'une infime fraction — d'où l'enjeu de sa préservation.

> [!tip] Le moteur
> Deux forces font tourner le cycle : le **soleil** (qui évapore) et la **gravité**
> (qui fait retomber et ruisseler). Sans énergie solaire, pas de cycle.

> [!question] Révision
> - Quelles sont les 4 grandes étapes ? → évaporation, condensation, précipitation, ruissellement.
> - Quelle part de l'eau est douce et accessible ? → une infime fraction (l'essentiel est salé).
""")

# ── GEO ──────────────────────────────────────────────────────────────────────
add("geo_fleuves-et-montagnes", r"""
# Fleuves et montagnes du monde

> [!abstract] En bref
> Les grands reliefs et cours d'eau structurent le climat, le peuplement et les
> frontières. Quelques repères suffisent à lire une carte physique du monde.

## 1. Les géants

| Catégorie | Records |
|-----------|---------|
| Plus long fleuve | Nil (~6650 km) / Amazone (débat) |
| Plus gros débit | Amazone (de loin) |
| Plus haut sommet | Everest (8849 m) |
| Plus longue chaîne | Cordillère des Andes (~7000 km) |

## 2. Fleuve : du amont à l'aval

```mermaid
flowchart LR
  A[Source · montagne] --> B[Cours · affluents] --> C[Embouchure · delta/estuaire]
```

- **Bassin versant** : toute la surface qui alimente un fleuve.
- **Affluent** : cours d'eau qui se jette dans un autre.

## 3. Rôle humain

Les vallées fluviales concentrent les premières civilisations (Nil, Mésopotamie) :
eau, transport, sols fertiles. Les montagnes, elles, font barrière et frontière.

> [!tip] Repère
> Une chaîne de montagnes crée souvent un **effet de foehn** : versant exposé
> arrosé, versant abrité sec. Le relief commande le climat local.

> [!question] Révision
> - Qu'est-ce qu'un bassin versant ? → la surface qui alimente un fleuve.
> - Plus haute montagne du monde ? → l'Everest (8849 m).
""")

add("geo_urbanisation-mondiale", r"""
# L'urbanisation dans le monde

> [!abstract] En bref
> Depuis 2007, **plus de la moitié** de l'humanité vit en ville. L'urbanisation
> redessine territoires, économies et environnement, surtout dans les pays du Sud.

## 1. Le basculement

```mermaid
flowchart LR
  A[Exode rural] --> B[Croissance des villes]
  B --> C[Métropoles, mégapoles >10 M hab.]
  C --> D[Étalement urbain · périurbanisation]
```

## 2. Notions clés

| Terme | Sens |
|-------|------|
| Taux d'urbanisation | Part de la population vivant en ville |
| Métropole | Ville majeure concentrant fonctions et pouvoir |
| Mégapole | Agglomération de plus de 10 millions d'habitants |
| Périurbanisation | Extension des villes vers les campagnes |

## 3. Enjeux

Logement, transports, pollution, inégalités (bidonvilles), mais aussi
concentration des emplois et des innovations.

> [!warning] Piège classique
> L'urbanisation la plus rapide se passe désormais en **Asie et Afrique**, pas dans
> les vieux pays industrialisés (déjà très urbanisés et stabilisés).

> [!question] Révision
> - Qu'est-ce qu'une mégapole ? → une agglomération de plus de 10 M d'habitants.
> - Où l'urbanisation est-elle la plus rapide ? → Asie et Afrique.
""")

# ── GESTION ──────────────────────────────────────────────────────────────────
add("gestion_marketing-4p", r"""
# Le marketing mix (les 4P)

> [!abstract] En bref
> Le marketing mix est la combinaison des leviers d'action d'une entreprise pour
> vendre un produit, résumée par les **4P** : Product, Price, Place, Promotion.

## 1. Les 4P

```mermaid
flowchart TD
  A[Marketing mix] --> B[Product · l'offre]
  A --> C[Price · le prix]
  A --> D[Place · la distribution]
  A --> E[Promotion · la communication]
```

| P | Question clé |
|---|--------------|
| Product | Quel produit/service, quelles caractéristiques ? |
| Price | À quel prix, quelle stratégie tarifaire ? |
| Place | Par quels canaux le client l'obtient ? |
| Promotion | Comment le faire connaître et désirer ? |

## 2. Cohérence d'ensemble

> [!tip] Le mix doit être cohérent
> Un produit luxe (Product) avec un prix bas (Price), vendu en supermarché (Place)
> et en spots tapageurs (Promotion) sonne faux. Les 4P doivent raconter la **même
> histoire de marque**.

## 3. Au-delà des 4P

Pour les services, on ajoute parfois 3P : **People** (personnel), **Process**,
**Physical evidence** (preuves matérielles).

> [!question] Révision
> - Que désignent les 4P ? → Product, Price, Place, Promotion.
> - Pourquoi viser la cohérence ? → pour transmettre un positionnement de marque clair.
""")

# ── HISTOIRE ─────────────────────────────────────────────────────────────────
add("histoire_decolonisation", r"""
# La décolonisation

> [!abstract] En bref
> Processus par lequel les colonies d'Afrique et d'Asie accèdent à l'indépendance,
> surtout après 1945. Tantôt négociée, tantôt arrachée par la guerre.

## 1. Le contexte d'après-guerre

```mermaid
flowchart LR
  A[1945 · Europe affaiblie] --> B[Montée des nationalismes]
  B --> C{Voie ?}
  C -->|négociée| D[Indépendance pacifique · Inde, 1947]
  C -->|conflit| E[Guerre · Algérie, Indochine]
```

## 2. Deux modèles

| Voie | Exemples |
|------|----------|
| Pacifique / négociée | Inde (1947), colonies britanniques d'Afrique |
| Conflictuelle | Indochine (1954), Algérie (1962) |

## 3. Héritages

Naissance du **Tiers-Monde**, frontières héritées de la colonisation (souvent
sources de conflits), liens économiques persistants (néocolonialisme).

> [!warning] Piège classique
> La décolonisation n'efface pas les dépendances : indépendance politique ≠
> indépendance économique. Les structures héritées pèsent longtemps.

> [!question] Révision
> - Date d'indépendance de l'Inde ? → 1947.
> - Quels sont les deux grands modèles ? → négocié vs conflictuel (guerre).
""")

add("histoire_empire-romain", r"""
# L'Empire romain

> [!abstract] En bref
> De la République à l'Empire, Rome a dominé le bassin méditerranéen pendant des
> siècles, léguant droit, langue, urbanisme et institutions à l'Occident.

## 1. Trois grandes phases

```mermaid
flowchart LR
  A[Royauté · -753] --> B[République · -509]
  B --> C[Empire · -27 Auguste]
  C --> D[476 · chute de l'Empire d'Occident]
```

| Phase | Trait |
|-------|-------|
| République | Sénat, consuls, conquêtes |
| Empire | Pouvoir d'un empereur, Pax Romana |
| Déclin | Crises, invasions, partition (395) |

## 2. La force de Rome

- **Armée** disciplinée (légions) et réseau **routier**.
- **Droit romain** : socle du droit occidental.
- **Romanisation** : langue (latin), citoyenneté, urbanisme (forum, aqueducs).

## 3. La chute

Pressions barbares, crises économiques et politiques : l'Empire d'Occident tombe
en **476**. L'Empire d'Orient (Byzance) survit jusqu'en 1453.

> [!warning] Piège classique
> Rome ne « tombe » pas en un jour : c'est un déclin de plusieurs siècles. Et seul
> l'Empire d'**Occident** chute en 476 — l'Orient perdure 1000 ans de plus.

> [!question] Révision
> - Premier empereur romain ? → Auguste (-27).
> - Que devient l'Empire d'Orient ? → il survit jusqu'en 1453 (Byzance).
""")

# ── LANGUES ──────────────────────────────────────────────────────────────────
add("langues_allemand-bases", r"""
# Allemand : les bases

> [!abstract] En bref
> L'allemand se distingue par ses **déclinaisons** (4 cas), ses 3 genres et la
> place du verbe. Maîtriser la logique des cas débloque toute la grammaire.

## 1. Les 4 cas

| Cas | Fonction | Article (masc.) |
|-----|----------|-----------------|
| Nominatif | Sujet | der |
| Accusatif | COD | den |
| Datif | COI | dem |
| Génitif | Possession | des |

## 2. La place du verbe

```mermaid
flowchart LR
  A[Phrase simple · verbe en position 2] --> B[Ich gehe heute ins Kino]
  C[Subordonnée · verbe à la fin] --> D[...weil ich müde bin]
```

> [!tip] Règle d'or
> Verbe conjugué en **2e position** dans une principale, **rejeté à la fin** dans
> une subordonnée. C'est la clé du rythme allemand.

## 3. Politesse et bases

- *Guten Tag* (bonjour), *Danke* (merci), *Bitte* (s'il vous plaît / de rien).
- Vouvoiement : **Sie** (toujours majuscule).

> [!warning] Piège classique
> Tous les noms communs prennent une **majuscule** en allemand (*das Haus*), pas
> seulement les noms propres.

> [!question] Révision
> - Combien de cas en allemand ? → 4 (nominatif, accusatif, datif, génitif).
> - Où va le verbe dans une subordonnée ? → à la fin.
""")

add("langues_espagnol-bases", r"""
# Espagnol : les bases

> [!abstract] En bref
> Langue romane proche du français, l'espagnol se prend vite en main. Points de
> vigilance : les deux « être » (ser/estar) et les accents toniques.

## 1. Ser vs Estar

```mermaid
flowchart LR
  A[Ser · essence, permanent] --> B[Soy profesor · origine, identité]
  C[Estar · état, lieu, temporaire] --> D[Estoy cansado · ici et maintenant]
```

> [!tip] L'astuce
> **Ser** = ce que tu *es* durablement (nationalité, métier, caractère). **Estar**
> = ton *état* ou ta *position* du moment (humeur, lieu, en train de…).

## 2. Bases utiles

| Français | Espagnol |
|----------|----------|
| Bonjour | Hola / Buenos días |
| Merci | Gracias |
| S'il vous plaît | Por favor |
| Je voudrais | Quisiera / Quiero |

## 3. Prononciation

- *j* et *g* (devant e/i) = son raclé « rota ».
- *ñ* = « gn ». *ll* ≈ « y ». Le *h* est muet.

> [!warning] Piège classique
> *Estar* pour les lieux **et** *ser* pour les événements : *El concierto es en
> Madrid* (événement) mais *Madrid está en España* (situation géographique).

> [!question] Révision
> - Ser vs estar ? → essence/permanent vs état/temporaire.
> - Comment se prononce « ñ » ? → comme « gn ».
""")

# ── MATHS ────────────────────────────────────────────────────────────────────
add("maths_logarithmes", r"""
# Logarithmes et exponentielles

> [!abstract] En bref
> Le **logarithme** est la fonction réciproque de l'**exponentielle** : il répond à
> « à quelle puissance élever la base pour obtenir ce nombre ? ». Outil clé des
> échelles (pH, décibels, Richter).

## 1. La relation fondamentale

```mermaid
flowchart LR
  A[exponentielle · b^x = y] <--> B[logarithme · log_b(y) = x]
```

> [!tip] À retenir
> log₁₀(1000) = 3 car 10³ = 1000. Le log « compte les zéros » (en base 10).

## 2. Propriétés magiques

| Propriété | Formule |
|-----------|---------|
| Produit → somme | log(a·b) = log a + log b |
| Quotient → diff. | log(a/b) = log a − log b |
| Puissance → produit | log(aⁿ) = n·log a |

C'est ce qui transforme des multiplications en additions — base des règles à calcul.

## 3. Pourquoi des échelles log ?

Pour représenter des grandeurs qui varient sur des **ordres de grandeur** énormes :
pH, magnitude sismique (Richter), son (décibels). Chaque unité = un facteur ×10.

> [!warning] Piège classique
> Sur une échelle log, passer de 3 à 4 n'ajoute pas « 1 » mais **multiplie par 10**.
> Un séisme de magnitude 6 libère ~32× plus d'énergie qu'un magnitude 5.

> [!question] Révision
> - Que vaut log₁₀(100) ? → 2.
> - log(a·b) = ? → log a + log b.
""")

add("maths_probabilites-bases", r"""
# Les bases des probabilités

> [!abstract] En bref
> Une probabilité mesure la **chance qu'un événement se produise**, entre 0
> (impossible) et 1 (certain). Pour des cas équiprobables : favorables / possibles.

## 1. Le calcul de base

```
P(événement) = nombre de cas favorables / nombre de cas possibles
```

| Exemple | Calcul | P |
|---------|--------|---|
| Pile à un lancer | 1/2 | 0,5 |
| Un 6 au dé | 1/6 | ~0,17 |
| Tirer un as (jeu de 52) | 4/52 | ~0,077 |

## 2. Combiner des événements

```mermaid
flowchart LR
  A[ET · événements indépendants] --> B[on multiplie : P(A) × P(B)]
  C[OU · événements incompatibles] --> D[on additionne : P(A) + P(B)]
```

- **Indépendants** : un tirage n'influence pas l'autre.
- **Événement contraire** : P(non A) = 1 − P(A).

## 3. L'espérance

L'**espérance** est la valeur moyenne attendue sur le long terme (somme des
valeurs × leurs probabilités). Cœur des jeux et des assurances.

> [!warning] Piège classique
> Le « biais du joueur » : après 5 piles, la pièce n'a **pas** plus de chances de
> faire face. Chaque lancer reste indépendant à 1/2.

> [!question] Révision
> - P d'un événement certain ? → 1.
> - P(A et B) pour A, B indépendants ? → P(A) × P(B).
""")

# ── PHILO ────────────────────────────────────────────────────────────────────
add("philo_argumentation-logique", r"""
# Argumentation et logique

> [!abstract] En bref
> Argumenter, c'est soutenir une **thèse** par des **arguments** valides. La
> logique fournit les règles qui distinguent un raisonnement correct d'un sophisme.

## 1. La structure d'un argument

```mermaid
flowchart LR
  A[Prémisses] --> B[Raisonnement] --> C[Conclusion]
```

| Type | Mouvement |
|------|-----------|
| Déduction | Du général au particulier (certain si prémisses vraies) |
| Induction | Du particulier au général (probable) |
| Analogie | Transfert d'un cas à un cas semblable |

Exemple de syllogisme : *Tous les hommes sont mortels ; Socrate est un homme ;
donc Socrate est mortel.*

## 2. Validité vs vérité

> [!tip] Distinction cruciale
> Un raisonnement peut être **valide** (bien construit) mais **faux** si une
> prémisse est fausse. Valide = la conclusion découle des prémisses ; vrai = les
> prémisses correspondent à la réalité.

## 3. Sophismes courants

- **Homme de paille** : déformer la thèse adverse pour la réfuter.
- **Ad hominem** : attaquer la personne, pas l'argument.
- **Pente glissante** : enchaîner des conséquences exagérées.

> [!warning] Piège classique
> Un argument qui « sonne » convaincant n'est pas forcément logiquement valide.
> Méfiance face aux raccourcis émotionnels.

> [!question] Révision
> - Déduction vs induction ? → général→particulier (certain) vs particulier→général (probable).
> - Validité ≠ vérité : pourquoi ? → un raisonnement bien construit peut partir de prémisses fausses.
""")

# ── PHOTO ────────────────────────────────────────────────────────────────────
add("photo_composition-photo", r"""
# Les règles de composition photo

> [!abstract] En bref
> Composer, c'est **organiser les éléments dans le cadre** pour guider le regard.
> Quelques règles simples transforment un cliché banal en image lisible.

## 1. Les règles clés

```mermaid
flowchart TD
  A[Composition] --> B[Règle des tiers]
  A --> C[Lignes directrices]
  A --> D[Cadre dans le cadre]
  A --> E[Équilibre / espace négatif]
```

| Règle | Principe |
|-------|----------|
| Règle des tiers | Placer le sujet sur les lignes/intersections d'une grille 3×3 |
| Lignes directrices | Des lignes mènent l'œil vers le sujet |
| Profondeur | Avant-plan / sujet / arrière-plan |
| Espace négatif | Du vide pour respirer et isoler le sujet |

## 2. Pourquoi ça marche

> [!tip] Le regard n'aime pas le centre
> Centrer systématiquement le sujet fige l'image. Le décaler (tiers) crée une
> tension dynamique et laisse de la place au contexte ou au mouvement.

## 3. Les règles se transgressent

La symétrie centrée peut être puissante (reflets, architecture). Connaître la
règle permet de la briser **volontairement**, pas par hasard.

> [!warning] Piège classique
> Trop d'éléments tuent la composition. Se demander : « qu'est-ce que je peux
> **retirer** ? » est souvent plus utile que d'ajouter.

> [!question] Révision
> - En quoi consiste la règle des tiers ? → placer le sujet sur une grille 3×3.
> - À quoi sert l'espace négatif ? → isoler et mettre en valeur le sujet.
""")

# ── PHYSIQUE ─────────────────────────────────────────────────────────────────
add("physique_energie-et-puissance", r"""
# Énergie et puissance

> [!abstract] En bref
> L'**énergie** est la capacité à produire un travail (en joules). La **puissance**
> est l'énergie consommée/produite **par unité de temps** (en watts). Ne pas confondre.

## 1. La distinction clé

```mermaid
flowchart LR
  A[Énergie · joules · ce qu'on dépense] --> B[Puissance · watts · à quelle vitesse]
  B --> C[P = E / temps]
```

> [!tip] Analogie
> L'énergie, c'est la quantité d'eau dans le réservoir. La puissance, c'est le
> **débit** du robinet. Deux choses différentes !

## 2. Formes d'énergie

| Forme | Exemple |
|-------|---------|
| Cinétique | Mouvement (½mv²) |
| Potentielle | Hauteur, ressort |
| Thermique | Chaleur |
| Électrique | Courant |
| Chimique | Aliments, carburant |

**Conservation** : l'énergie ne se crée ni ne se détruit, elle se **transforme**.

## 3. Unités utiles

- 1 W = 1 J/s. Une ampoule de 60 W consomme 60 J chaque seconde.
- Le **kWh** (facture EDF) = une énergie : 1000 W pendant 1 heure.

> [!warning] Piège classique
> Le kWh est une **énergie**, pas une puissance, malgré le « W » dans le nom. Watt
> = puissance ; watt-heure = puissance × temps = énergie.

> [!question] Révision
> - Unité d'énergie / de puissance ? → joule / watt.
> - 1 W = ? → 1 joule par seconde.
""")

add("physique_ondes-et-son", r"""
# Les ondes et le son

> [!abstract] En bref
> Une **onde** transporte de l'énergie sans transporter de matière. Le **son** est
> une onde mécanique : une vibration qui se propage dans un milieu (air, eau, solide).

## 1. Caractéristiques d'une onde

```mermaid
flowchart LR
  A[Fréquence · Hz · aigu/grave] --> Z[Onde]
  B[Amplitude · fort/faible] --> Z
  C[Longueur d'onde] --> Z
```

| Grandeur | Perception (son) |
|----------|------------------|
| Fréquence (Hz) | Hauteur : aigu (élevée) / grave (basse) |
| Amplitude | Volume : fort / faible |
| Vitesse | ~340 m/s dans l'air |

## 2. Le son a besoin d'un milieu

> [!warning] Piège classique
> Dans le **vide, le son ne se propage pas** (pas de matière à vibrer) — d'où le
> silence de l'espace. La lumière, elle, traverse le vide. Le son est mécanique,
> la lumière électromagnétique.

## 3. Audible et au-delà

Oreille humaine : ~20 Hz à 20 000 Hz. En dessous = infrasons, au-dessus =
ultrasons (échographie, sonar). L'**effet Doppler** explique la sirène qui change
de ton en passant.

> [!question] Révision
> - Que détermine la fréquence d'un son ? → sa hauteur (aigu/grave).
> - Le son se propage-t-il dans le vide ? → non, il lui faut un milieu matériel.
""")

# ── SANTE ────────────────────────────────────────────────────────────────────
add("sante_sommeil", r"""
# Le sommeil et ses cycles

> [!abstract] En bref
> Le sommeil n'est pas une mise en veille passive : il s'organise en **cycles** de
> ~90 min alternant sommeil lent et paradoxal, essentiels à la mémoire et à la récupération.

## 1. Un cycle de sommeil

```mermaid
flowchart LR
  A[Endormissement] --> B[Sommeil léger]
  B --> C[Sommeil lent profond · récup physique]
  C --> D[Sommeil paradoxal · rêves, mémoire]
  D --> A
```

Une nuit = 4 à 6 cycles d'environ 90 minutes.

| Phase | Rôle |
|-------|------|
| Lent profond | Récupération physique, sécrétion hormonale |
| Paradoxal (REM) | Rêves, consolidation de la mémoire |

## 2. L'horloge interne

Le rythme circadien (~24 h) est réglé par la lumière via la **mélatonine**. La
lumière bleue des écrans le soir retarde l'endormissement.

> [!tip] Bonnes pratiques
> Horaires réguliers, chambre fraîche et sombre, pas d'écran ni de caféine en fin
> de journée. Se réveiller en fin de cycle (pas en plein sommeil profond) = réveil
> moins difficile.

> [!warning] Piège classique
> Le manque de sommeil ne se « rattrape » pas totalement le week-end : la dette
> chronique altère mémoire, humeur et immunité.

> [!question] Révision
> - Durée d'un cycle de sommeil ? → ~90 minutes.
> - Quelle hormone règle l'endormissement ? → la mélatonine.
""")

# ── SOCIO ────────────────────────────────────────────────────────────────────
add("socio_socialisation", r"""
# La socialisation

> [!abstract] En bref
> La socialisation est le **processus par lequel un individu intègre les normes,
> valeurs et rôles** de sa société. Elle fait de nous des êtres sociaux.

## 1. Deux grandes étapes

```mermaid
flowchart LR
  A[Socialisation primaire · enfance · famille, école] --> B[Socialisation secondaire · adulte · travail, couple]
```

| Étape | Période | Instances |
|-------|---------|-----------|
| Primaire | Enfance | Famille, école, pairs |
| Secondaire | Âge adulte | Travail, conjoint, groupes |

## 2. Les instances de socialisation

Famille, école, groupe de pairs, médias, monde professionnel : chacune transmet
des normes, parfois contradictoires.

> [!tip] Intériorisation
> La socialisation réussie, c'est quand les règles deviennent « évidentes »,
> intériorisées : on les suit sans y penser, comme une seconde nature.

## 3. Reproduction et changement

La socialisation **reproduit** souvent les positions sociales (capital culturel,
Bourdieu), mais elle n'est pas un déterminisme absolu : trajectoires et ruptures existent.

> [!warning] Piège classique
> La socialisation ne « fabrique » pas des clones : l'individu reçoit, mais aussi
> réinterprète, résiste, combine. Ce n'est pas un conditionnement mécanique.

> [!question] Révision
> - Primaire vs secondaire ? → enfance (famille/école) vs âge adulte (travail/couple).
> - Qu'est-ce qu'intérioriser une norme ? → la suivre comme une évidence, sans y penser.
""")

# ── SPORT ────────────────────────────────────────────────────────────────────
add("sport_regles-football", r"""
# Les règles de base du football

> [!abstract] En bref
> Le football oppose deux équipes de **11 joueurs** sur deux mi-temps de 45 min.
> But : marquer plus de buts que l'adversaire en envoyant le ballon dans ses cages.

## 1. Le cadre

| Élément | Valeur |
|---------|--------|
| Joueurs | 11 par équipe (dont 1 gardien) |
| Durée | 2 × 45 min + arrêts de jeu |
| Terrain | ~105 × 68 m |
| But validé | Ballon entièrement franchi la ligne |

## 2. Les règles clés

```mermaid
flowchart TD
  A[Règles] --> B[Hors-jeu]
  A --> C[Fautes → coup franc / penalty]
  A --> D[Cartons · jaune avertissement, rouge exclusion]
```

> [!tip] Le hors-jeu en une phrase
> Un attaquant est hors-jeu s'il est **plus proche de la ligne de but adverse que
> l'avant-dernier défenseur** au moment où le ballon lui est passé. Règle la plus
> mal comprise du jeu.

## 3. Sanctions

- **Coup franc** : faute classique.
- **Penalty** : faute dans la surface de réparation.
- **Carton jaune** = avertissement ; deux jaunes ou un **rouge** = exclusion.

> [!warning] Piège classique
> On n'est pas hors-jeu sur une **remise en touche**, ni dans son propre camp, ni
> si on est à la même hauteur que l'avant-dernier défenseur.

> [!question] Révision
> - Combien de joueurs par équipe ? → 11.
> - Quand siffle-t-on un penalty ? → faute dans la surface de réparation.
""")

def write_all(sql_lines):
    n = 0
    for slug, body in FICHES.items():
        old_txt = f"{slug}{SUFFIX}.txt"
        new_md = f"{slug}{SUFFIX}.md"
        (UP / new_md).write_text(body, encoding="utf-8")
        txt_path = UP / old_txt
        if txt_path.exists():
            txt_path.unlink()
        sql_lines.append(
            f"UPDATE fiches SET filename='{new_md}', original_filename='{new_md}', "
            f"filetype='md' WHERE filename='{old_txt}';"
        )
        n += 1
        print(f"ok  {old_txt} -> {new_md}  ({len(body.splitlines())} l.)")
    return n

def update_seed():
    seed_path = UP / "seed.json"
    d = json.loads(seed_path.read_text(encoding="utf-8"))
    by_slug = {s + SUFFIX + ".txt": s for s in FICHES}
    changed = 0
    for f in d["files"]:
        if f.get("filename") in by_slug:
            f["filename"] = by_slug[f["filename"]] + SUFFIX + ".md"
            changed += 1
    seed_path.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"seed.json : {changed} entrées migrées vers .md")

def main():
    sql = []
    n = write_all(sql)
    update_seed()
    Path("/tmp/convert_txt.sql").write_text("\n".join(sql) + "\n", encoding="utf-8")
    print(f"=== {n} fiches converties. SQL -> /tmp/convert_txt.sql ===")

if __name__ == "__main__":
    main()
