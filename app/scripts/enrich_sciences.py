#!/usr/bin/env python3
"""Passe d'enrichissement — cluster sciences. Réécrit les .md (servis depuis uploads/)."""
from pathlib import Path

UP = Path(__file__).resolve().parent.parent / "demo-content"
SUF = "-babbusteam_2026-06_v1.md"

FICHES = {}
def add(slug, body): FICHES[slug + SUF] = body.strip() + "\n"

# ── CHIMIE ────────────────────────────────────────────────────────────────────
add("chimie_acides-et-bases-ph", r"""
# Acides, bases et pH

> [!abstract] En bref
> Le **pH** quantifie la concentration en ions H⁺ d'une solution sur une échelle
> logarithmique de 0 à 14. Acide < 7 < basique. Un acide *donne* des protons,
> une base les *capte* (Brønsted-Lowry).

## 1. L'échelle de pH

```mermaid
flowchart LR
  A[0 · Acide fort] --> B[3 · Vinaigre] --> C[7 · Eau pure neutre] --> D[10 · Savon] --> E[14 · Soude]
```

Définition : **pH = -log₁₀[H⁺]**. Comme l'échelle est logarithmique, passer de
pH 5 à pH 3 multiplie l'acidité par **100** (deux unités = facteur 10²).

| pH | Nature | Exemple | [H⁺] (mol/L) |
|----|--------|---------|--------------|
| 1 | Acide fort | Acide chlorhydrique | 10⁻¹ |
| 3 | Acide | Vinaigre, jus de citron | 10⁻³ |
| 7 | Neutre | Eau pure | 10⁻⁷ |
| 9 | Base faible | Bicarbonate | 10⁻⁹ |
| 14 | Base forte | Soude (NaOH) | 10⁻¹⁴ |

## 2. Théorie de Brønsted-Lowry

- **Acide** = donneur de proton H⁺ (ex. HCl → H⁺ + Cl⁻)
- **Base** = accepteur de proton (ex. NH₃ + H⁺ → NH₄⁺)
- Un **couple acide/base** est lié par l'échange d'un proton (ex. CH₃COOH / CH₃COO⁻).

## 3. Neutralisation

La réaction acide + base produit un **sel + de l'eau** :

```
HCl + NaOH → NaCl + H₂O
```

À l'équivalence, les quantités d'H⁺ et d'OH⁻ se compensent exactement. C'est le
principe du **titrage**, qui mesure une concentration inconnue.

> [!warning] Piège classique
> pH 0 n'est pas « zéro acidité » mais l'acidité **maximale** courante. Et un pH
> peut être négatif ou > 14 pour des solutions très concentrées.

> [!tip] Mémo
> **A**cide = **A**joute des H⁺. Plus [H⁺] grimpe, plus le pH **descend**
> (relation inverse à cause du log).

> [!question] Révision
> - Quel facteur d'acidité sépare pH 6 et pH 2 ? → 10⁴ = 10 000.
> - Que produit une neutralisation ? → un sel + de l'eau.
""")

add("chimie_tableau-periodique", r"""
# Le tableau périodique des éléments

> [!abstract] En bref
> Classement des **118 éléments** par numéro atomique croissant (nombre de
> protons). Sa structure en lignes (périodes) et colonnes (groupes) reflète la
> configuration électronique — donc les propriétés chimiques.

## 1. Logique de lecture

```mermaid
flowchart LR
  A[Numéro atomique Z = nb de protons] --> B[Période = nb de couches électroniques]
  A --> C[Groupe = électrons de valence]
  C --> D[Propriétés chimiques similaires]
```

- **Périodes** (lignes, 1 à 7) : le numéro de période = nombre de couches.
- **Groupes** (colonnes, 1 à 18) : même nombre d'électrons de valence → réactivité proche.

## 2. Grandes familles

| Famille | Groupe | Trait marquant |
|---------|--------|----------------|
| Alcalins | 1 | Très réactifs, explosent dans l'eau |
| Alcalino-terreux | 2 | Réactifs (Ca, Mg) |
| Halogènes | 17 | Avides d'un électron, oxydants |
| Gaz nobles | 18 | Couche pleine → inertes |
| Métaux de transition | 3-12 | Conducteurs, plusieurs valences |

## 3. Tendances périodiques

- **Rayon atomique** : diminue de gauche à droite, augmente vers le bas.
- **Électronégativité** : augmente vers la droite et le haut (max : fluor).
- **Réactivité** : maximale aux extrémités (alcalins / halogènes).

> [!example] Lecture concrète
> Le sodium (Na, groupe 1) cède facilement 1 électron ; le chlore (Cl, groupe 17)
> en capte 1. D'où la formation explosive du sel **NaCl**.

> [!tip] Mémo
> Une colonne = une « famille » qui se comporte pareil. Connaître le groupe, c'est
> déjà prédire la réactivité.

> [!question] Révision
> - Pourquoi les gaz nobles sont-ils inertes ? → couche de valence saturée.
> - Où est l'élément le plus électronégatif ? → en haut à droite (fluor).
""")

# ── BIO ─────────────────────────────────────────────────────────────────────
add("bio_adn-et-genetique", r"""
# ADN et génétique

> [!abstract] En bref
> L'**ADN** est la molécule en double hélice qui stocke l'information héréditaire,
> codée par l'enchaînement de 4 bases (A, T, C, G). Gène → ARN → protéine :
> c'est le **dogme central** de la biologie moléculaire.

## 1. Structure de la molécule

- Double hélice de deux brins antiparallèles.
- Appariement strict : **A-T** (2 liaisons H) et **C-G** (3 liaisons H).
- L'ordre des bases = le « texte » génétique. 3 bases = 1 **codon** = 1 acide aminé.

## 2. Du gène à la protéine

```mermaid
flowchart LR
  A[ADN gène] -->|transcription| B[ARN messager]
  B -->|traduction ribosome| C[Protéine]
  C --> D[Fonction cellulaire]
```

- **Réplication** : copie de l'ADN avant chaque division (semi-conservative).
- **Transcription** : un gène est recopié en ARN messager.
- **Traduction** : le ribosome lit l'ARN par codons et assemble la protéine.

## 3. Hiérarchie du vivant

| Niveau | Définition |
|--------|------------|
| Gène | Séquence codant (souvent) une protéine |
| Chromosome | Long brin d'ADN compacté (46 chez l'humain) |
| Génome | Ensemble de l'ADN d'un organisme |
| Allèle | Variante d'un même gène |

## 4. Mutations

Modification de la séquence : **neutre**, **bénéfique** ou **pathogène**. Elles
sont la matière première de l'évolution par sélection naturelle.

> [!warning] Piège classique
> Un gène ≠ une protéine fixe : épissage alternatif et régulation font qu'un même
> gène peut produire plusieurs protéines selon le contexte.

> [!question] Révision
> - Quel est l'appariement de bases ? → A-T et C-G.
> - Quelles sont les 3 étapes du dogme central ? → réplication, transcription, traduction.
""")

add("bio_evolution-darwin", r"""
# L'évolution et la sélection naturelle (Darwin)

> [!abstract] En bref
> La **théorie de l'évolution** explique la diversité du vivant par descendance
> avec modification. Le moteur identifié par Darwin (1859) : la **sélection
> naturelle** agissant sur la variation héréditaire.

## 1. Le mécanisme darwinien

```mermaid
flowchart LR
  A[Variation héréditaire] --> B[Lutte pour la survie]
  B --> C[Sélection : les mieux adaptés se reproduisent]
  C --> D[Transmission des traits avantageux]
  D --> E[Évolution de la population]
```

Trois conditions suffisent : **variation** entre individus, **hérédité** des
traits, et **différence de reproduction** selon ces traits.

## 2. Concepts clés

| Terme | Sens |
|-------|------|
| Adaptation | Trait qui améliore survie/reproduction dans un milieu |
| Spéciation | Apparition d'une nouvelle espèce |
| Dérive génétique | Variations aléatoires des fréquences d'allèles |
| Ancêtre commun | Toutes les espèces partagent une origine |

## 3. Preuves

- **Fossiles** : formes de transition (ex. Tiktaalik, poisson-tétrapode).
- **Anatomie comparée** : organes homologues (membres des vertébrés).
- **Génétique** : ADN partagé entre espèces proportionnel à la parenté.

> [!warning] Piège classique
> L'évolution n'a **pas de but** ni de progrès vers le « parfait ». Elle ne
> sélectionne que ce qui marche *ici et maintenant*. « Survie du plus apte » =
> le plus adapté à son milieu, pas le plus fort.

> [!example] Cas d'école
> Les pinsons des Galápagos : la forme du bec s'adapte à la nourriture
> disponible île par île — observation fondatrice de Darwin.

> [!question] Révision
> - Quelles 3 conditions suffisent à la sélection naturelle ? → variation, hérédité, reproduction différentielle.
> - L'évolution a-t-elle un but ? → non, aucun.
""")

add("bio_systeme-nerveux", r"""
# Le système nerveux

> [!abstract] En bref
> Réseau de communication ultrarapide du corps. Le **neurone** transmet
> l'information sous forme d'impulsions électriques (potentiel d'action) relayées
> chimiquement aux synapses. Centre de commande : le cerveau.

## 1. Organisation

```mermaid
flowchart TD
  A[Système nerveux] --> B[Central : cerveau + moelle épinière]
  A --> C[Périphérique : nerfs]
  C --> D[Somatique : volontaire]
  C --> E[Autonome : involontaire]
  E --> F[Sympathique : alerte]
  E --> G[Parasympathique : repos]
```

## 2. Le neurone

- **Dendrites** : reçoivent les signaux.
- **Axone** : transmet l'impulsion (parfois sur >1 m).
- **Synapse** : jonction où des neurotransmetteurs (dopamine, sérotonine…)
  font passer le signal d'un neurone à l'autre.

L'influx est **électrique** dans le neurone, **chimique** entre deux neurones.

## 3. L'arc réflexe

Stimulus douloureux → récepteur → moelle épinière → réponse motrice, **sans
passer par le cerveau** : d'où la rapidité du retrait de la main d'une flamme.

> [!tip] Analogie
> Le système nerveux autonome, c'est l'accélérateur (sympathique : fuite/combat)
> et le frein (parasympathique : digestion/repos) du corps.

> [!question] Révision
> - Où est synthétisée la réponse d'un réflexe ? → moelle épinière.
> - Influx dans le neurone vs entre neurones ? → électrique / chimique.
""")

# ── PHYSIQUE ─────────────────────────────────────────────────────────────────
add("physique_electricite-bases", r"""
# Les bases de l'électricité

> [!abstract] En bref
> L'électricité, c'est le déplacement de charges (électrons). Trois grandeurs
> liées par la **loi d'Ohm** gouvernent tout circuit : tension U (V), intensité
> I (A), résistance R (Ω).

## 1. La trinité U, I, R

> [!tip] Analogie hydraulique
> - **Tension (U)** = la pression de l'eau dans le tuyau.
> - **Intensité (I)** = le débit qui circule.
> - **Résistance (R)** = l'étroitesse du tuyau qui freine le débit.

**Loi d'Ohm : U = R × I**

| Grandeur | Unité | Symbole |
|----------|-------|---------|
| Tension | Volt (V) | U |
| Intensité | Ampère (A) | I |
| Résistance | Ohm (Ω) | R |
| Puissance | Watt (W) | P |

**Puissance : P = U × I** (en watts).

## 2. Série vs parallèle

```mermaid
flowchart LR
  A[Série : un seul chemin] --> B[Mêmes I, tensions s'additionnent]
  C[Parallèle : plusieurs chemins] --> D[Même U, intensités s'additionnent]
```

- **Série** : si un composant lâche, tout s'éteint (vieilles guirlandes).
- **Parallèle** : chaque branche est indépendante (prises de la maison).

## 3. Courant continu vs alternatif

- **DC (continu)** : sens constant (batteries, USB).
- **AC (alternatif)** : sens qui s'inverse 50 fois/s (secteur 230 V en France).

> [!danger] Sécurité
> C'est **l'intensité** qui tue, pas la tension seule. Dès ~30 mA traversant le
> corps, le risque cardiaque est réel. D'où le disjoncteur différentiel.

> [!question] Révision
> - Énonce la loi d'Ohm. → U = R × I.
> - Calcule P pour U=230 V, I=0,5 A. → 115 W.
""")

add("physique_relativite-vulgarisee", r"""
# La relativité, vulgarisée

> [!abstract] En bref
> Einstein a montré que **le temps et l'espace ne sont pas absolus** mais relatifs
> à l'observateur. Relativité restreinte (1905) : vitesse constante. Relativité
> générale (1915) : la gravité = courbure de l'espace-temps.

## 1. Relativité restreinte (1905)

Deux postulats :
1. Les lois de la physique sont les mêmes dans tout référentiel inertiel.
2. La **vitesse de la lumière** (c ≈ 300 000 km/s) est constante pour tous.

Conséquences contre-intuitives :
- **Dilatation du temps** : une horloge en mouvement bat plus lentement.
- **Contraction des longueurs** : un objet rapide se raccourcit dans le sens du mouvement.
- **E = mc²** : masse et énergie sont équivalentes.

## 2. Relativité générale (1915)

```mermaid
flowchart LR
  A[Masse] --> B[Courbe l'espace-temps]
  B --> C[Les objets suivent cette courbure]
  C --> D[Ce qu'on perçoit comme gravité]
```

> [!tip] Analogie
> Pose une boule de bowling sur un trampoline : la toile se creuse, et une bille
> lancée à côté spirale vers la boule. La masse courbe le « tissu » de l'espace-temps.

## 3. Vérifications

- **GPS** : les satellites corrigent le temps (sinon ~10 km d'erreur/jour).
- **Lentilles gravitationnelles** : la lumière dévie près des galaxies massives.
- **Ondes gravitationnelles** : détectées en 2015 (LIGO).

> [!warning] Piège classique
> Rien ne va « plus vite que la lumière ». C'est une limite, pas un record à battre.

> [!question] Révision
> - Que dit E = mc² ? → masse et énergie sont équivalentes.
> - La gravité selon Einstein ? → une courbure de l'espace-temps.
""")

# ── MATHS ────────────────────────────────────────────────────────────────────
add("maths_trigonometrie", r"""
# Trigonométrie

> [!abstract] En bref
> La trigonométrie relie **angles et longueurs** dans un triangle. Trois rapports
> fondamentaux dans le triangle rectangle : sinus, cosinus, tangente.

## 1. Le triangle rectangle : SOH-CAH-TOA

> [!tip] Mnémotechnique
> **SOH** : sin = Opposé / Hypoténuse — **CAH** : cos = Adjacent / Hypoténuse —
> **TOA** : tan = Opposé / Adjacent.

| Rapport | Formule |
|---------|---------|
| sin(θ) | côté opposé / hypoténuse |
| cos(θ) | côté adjacent / hypoténuse |
| tan(θ) | opposé / adjacent = sin/cos |

## 2. Le cercle trigonométrique

Sur le cercle de rayon 1, un angle θ définit un point de coordonnées
**(cos θ, sin θ)**. D'où l'identité fondamentale :

```
cos²θ + sin²θ = 1
```

| Angle | 0° | 30° | 45° | 60° | 90° |
|-------|----|-----|-----|-----|-----|
| sin | 0 | 1/2 | √2/2 | √3/2 | 1 |
| cos | 1 | √3/2 | √2/2 | 1/2 | 0 |

## 3. Usages concrets

- Calculer une hauteur inaccessible (arbre, bâtiment) via un angle de visée.
- Décomposer une force en physique (plan incliné).
- Décrire toute oscillation : son, courant alternatif, ressort.

> [!warning] Piège classique
> Vérifier le mode de la calculatrice : **degrés vs radians**. 90° = π/2 rad.
> Une erreur de mode donne des résultats absurdes.

> [!question] Révision
> - Donne tan en fonction de sin et cos. → tan = sin/cos.
> - Que vaut cos²θ + sin²θ ? → 1.
""")

add("maths_statistiques-bases", r"""
# Statistiques : les bases

> [!abstract] En bref
> Les statistiques résument et interprètent des données. Deux familles d'outils :
> les indicateurs de **position** (moyenne, médiane) et de **dispersion**
> (écart-type, étendue).

## 1. Indicateurs de position

| Indicateur | Définition | Sensibilité |
|------------|------------|-------------|
| Moyenne | somme / effectif | très sensible aux extrêmes |
| Médiane | valeur centrale (50 %) | robuste aux extrêmes |
| Mode | valeur la plus fréquente | utile pour le qualitatif |

> [!example] Pourquoi médiane ≠ moyenne
> Salaires : 1500, 1600, 1700, 1800, **20000**. Moyenne ≈ 5320 € (trompeuse),
> médiane = 1700 € (réaliste). Un seul gros salaire tire la moyenne vers le haut.

## 2. Indicateurs de dispersion

- **Étendue** = max − min.
- **Variance** = moyenne des carrés des écarts à la moyenne.
- **Écart-type** = √variance : dispersion dans l'unité d'origine.

```mermaid
flowchart LR
  A[Données] --> B[Position : où se concentrent-elles ?]
  A --> C[Dispersion : sont-elles regroupées ou étalées ?]
```

## 3. Distribution normale

Beaucoup de phénomènes suivent une **courbe en cloche** : ~68 % des valeurs à
±1 écart-type de la moyenne, ~95 % à ±2.

> [!warning] Piège classique
> « La moyenne » seule ment souvent. Toujours la coupler à un indicateur de
> dispersion : deux jeux de même moyenne peuvent être radicalement différents.

> [!question] Révision
> - Quel indicateur résiste aux valeurs extrêmes ? → la médiane.
> - Que mesure l'écart-type ? → la dispersion autour de la moyenne.
""")

add("maths_fonctions-derivees", r"""
# Fonctions et dérivées

> [!abstract] En bref
> La **dérivée** d'une fonction mesure son taux de variation instantané — la pente
> de la tangente en un point. Outil central pour étudier croissance, extremums et
> optimisation.

## 1. Idée intuitive

> [!tip] Analogie
> Sur un compteur de voiture : la fonction = la distance parcourue, la dérivée =
> la **vitesse instantanée**. La dérivée de la vitesse = l'accélération.

La dérivée f′(x) est la limite du taux d'accroissement :

```
f′(x) = lim (f(x+h) − f(x)) / h   quand h → 0
```

## 2. Dérivées usuelles

| f(x) | f′(x) |
|------|-------|
| k (constante) | 0 |
| xⁿ | n·xⁿ⁻¹ |
| eˣ | eˣ |
| ln(x) | 1/x |
| sin(x) | cos(x) |

Règles : (u+v)′ = u′+v′ ; (u·v)′ = u′v + uv′.

## 3. Lecture du signe de f′

```mermaid
flowchart LR
  A[f' > 0] --> B[fonction croissante]
  C[f' < 0] --> D[fonction décroissante]
  E[f' = 0] --> F[extremum local : max ou min]
```

> [!warning] Piège classique
> f′(x) = 0 indique un point **candidat** à un extremum, pas une garantie : il
> faut étudier le changement de signe de f′ autour de ce point.

> [!question] Révision
> - Dérivée de x³ ? → 3x².
> - Que signifie f′ > 0 ? → la fonction croît.
""")

# ── ASTRO ────────────────────────────────────────────────────────────────────
add("astro_big-bang", r"""
# Le Big Bang

> [!abstract] En bref
> Le **Big Bang** est le modèle décrivant l'expansion de l'Univers depuis un état
> initial extrêmement dense et chaud, il y a ≈ **13,8 milliards d'années**. Ce
> n'est pas une explosion *dans* l'espace, mais une dilatation *de* l'espace.

## 1. La chronologie cosmique

```mermaid
flowchart LR
  A[t=0 · singularité] --> B[Inflation · expansion fulgurante]
  B --> C[Nucléosynthèse · H et He]
  C --> D[380 000 ans · 1ers atomes, lumière libérée]
  D --> E[Étoiles et galaxies]
```

| Époque | Événement |
|--------|-----------|
| 10⁻³² s | Inflation : expansion exponentielle |
| 3 min | Formation des noyaux légers (H, He) |
| 380 000 ans | Atomes neutres → libération du **fond diffus cosmologique** |
| 200 M ans | Premières étoiles |

## 2. Les preuves

- **Expansion (Hubble, 1929)** : les galaxies s'éloignent, d'autant plus vite
  qu'elles sont lointaines (décalage vers le rouge).
- **Fond diffus cosmologique** : rayonnement résiduel à 2,7 K, détecté partout.
- **Abondance des éléments légers** : ~75 % H, ~25 % He, conforme au modèle.

> [!warning] Piège classique
> Le Big Bang n'a pas de « centre » ni de « lieu ». Tout point voit les autres
> s'éloigner : c'est l'espace lui-même qui s'étire, comme les points sur un ballon
> qu'on gonfle.

> [!tip] Analogie
> Imagine un cake aux raisins qui lève au four : chaque raisin s'éloigne de tous
> les autres, sans qu'aucun ne soit le centre.

> [!question] Révision
> - Âge de l'Univers ? → ≈ 13,8 milliards d'années.
> - Que prouve le fond diffus cosmologique ? → l'état chaud et dense initial.
""")

# ── ENVIRONNEMENT ────────────────────────────────────────────────────────────
add("environnement_effet-de-serre", r"""
# L'effet de serre

> [!abstract] En bref
> Phénomène **naturel et vital** : certains gaz piègent la chaleur et maintiennent
> la Terre à +15 °C en moyenne (sinon -18 °C). Le problème est son **renforcement**
> par les émissions humaines de CO₂ et CH₄.

## 1. Le mécanisme

```mermaid
flowchart LR
  A[Rayonnement solaire] --> B[Sol chauffé]
  B --> C[Réémission infrarouge]
  C --> D[Gaz à effet de serre piègent la chaleur]
  D --> E[Atmosphère réchauffée]
```

Le sol renvoie de l'énergie en infrarouge ; les **GES** (CO₂, CH₄, vapeur d'eau,
N₂O) l'absorbent et la réémettent vers le bas — comme une couette thermique.

## 2. Les gaz en cause

| Gaz | Source principale | Pouvoir réchauffant |
|-----|-------------------|---------------------|
| CO₂ | Combustibles fossiles | Référence (1) |
| Méthane (CH₄) | Élevage, fuites gaz | ×~28 sur 100 ans |
| N₂O | Engrais agricoles | ×~265 |

## 3. Effet naturel vs renforcé

- **Naturel** : indispensable à la vie.
- **Renforcé** : depuis l'ère industrielle, le CO₂ est passé de ~280 à >420 ppm,
  d'où le réchauffement climatique global.

> [!warning] Piège classique
> L'effet de serre n'est pas « mauvais » en soi : sans lui, la Terre serait gelée.
> C'est son **intensification** d'origine humaine qui pose problème.

> [!question] Révision
> - Température terrestre sans effet de serre ? → environ -18 °C.
> - Principal GES d'origine humaine ? → le CO₂.
""")

def main():
    n = 0
    for name, body in FICHES.items():
        p = UP / name
        if not p.exists():
            print(f"!! introuvable, ignoré : {name}")
            continue
        p.write_text(body, encoding="utf-8")
        n += 1
        print(f"ok  {name}  ({len(body.splitlines())} lignes)")
    print(f"=== {n} fiches enrichies ===")

if __name__ == "__main__":
    main()
