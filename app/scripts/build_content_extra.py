#!/usr/bin/env python3
"""Extension du contenu de démo BABUS (vague 2).

Ajoute de nouveaux domaines + approfondit les existants, avec génération de
VRAIS PDF (fpdf2 + police DejaVu) pour diversifier les formats hors-IT.

Lancer (PDF = fpdf2 nécessaire) :
    uv run --with fpdf2 -- python build_content_extra.py

Idempotent : n'écrit que les fichiers absents et ne rajoute dans seed.json que
les entrées dont le filename n'y est pas déjà. Fusionne dans le seed.json
produit par build_content.py.
"""
import os
import json
import textwrap

UPLOADS = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "demo-content"))
FONT_REG = "/usr/share/fonts/TTF/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"

NEW = []

def add(domain, slug, ext, titre, description, tags, body):
    NEW.append({
        "domain": domain, "slug": slug, "ext": ext,
        "titre": titre, "description": description, "tags": tags,
        "body": textwrap.dedent(body).strip() + "\n",
    })

# ── HISTOIRE ──────────────────────────────────────────────────────────────────
add("histoire", "egypte-ancienne", "pdf", "L'Égypte ancienne",
    "Civilisation pharaonique : organisation, écriture hiéroglyphique, religion et grandes réalisations sur près de 3000 ans.",
    ["Histoire", "Antiquité"], """
    L'Égypte ancienne est l'une des plus anciennes civilisations, née il y a
    plus de 5000 ans le long du Nil, dont les crues annuelles fertilisaient les
    terres et rendaient l'agriculture possible.

    ## Organisation
    À sa tête, le pharaon, à la fois roi et dieu vivant, gouvernait avec l'aide
    de scribes et de prêtres. La société était fortement hiérarchisée.

    ## Écriture et savoirs
    Les Égyptiens utilisaient les hiéroglyphes, un système d'écriture mêlant
    signes-images et sons. Ils maîtrisaient une géométrie avancée, un calendrier
    solaire et la médecine.

    ## Religion et monuments
    Polythéistes, ils croyaient en une vie après la mort, d'où la momification et
    la construction de tombeaux monumentaux. Les pyramides de Gizeh et les temples
    de Louxor et Karnak témoignent de leur génie architectural.

    Le déchiffrement des hiéroglyphes par Champollion en 1822, grâce à la pierre
    de Rosette, a ouvert la connaissance moderne de cette civilisation.
    """)

add("histoire", "moyen-age-feodalite", "md", "Le Moyen Âge et la féodalité",
    "Organisation féodale, société des trois ordres et grandes évolutions de l'Europe médiévale (Ve-XVe siècle).",
    ["Histoire", "Moyen Âge"], """
    # Le Moyen Âge et la féodalité

    Le Moyen Âge s'étend de la chute de l'Empire romain d'Occident (476) à la
    Renaissance (XVe siècle).

    ## La société féodale
    Reposant sur des liens personnels : le **seigneur** accorde une terre (le
    fief) et sa protection au **vassal**, qui lui doit fidélité et service
    militaire.

    ## Les trois ordres
    | Ordre | Rôle |
    |-------|------|
    | Clergé | Ceux qui prient |
    | Noblesse | Ceux qui combattent |
    | Tiers état | Ceux qui travaillent (paysans, artisans) |

    La période voit l'essor des villes, des cathédrales gothiques, des
    universités, mais aussi les croisades et la peste noire (1347-1352).
    """)

add("histoire", "guerre-froide", "md", "La Guerre froide",
    "Affrontement idéologique USA/URSS de 1947 à 1991 : blocs, dissuasion nucléaire et grandes crises.",
    ["Histoire", "XXe siècle"], """
    # La Guerre froide (1947-1991)

    Après 1945, le monde se divise en deux blocs antagonistes :
    - **Bloc de l'Ouest** : États-Unis, capitalisme, démocratie libérale (OTAN).
    - **Bloc de l'Est** : URSS, communisme, parti unique (pacte de Varsovie).

    C'est une « guerre froide » car les deux superpuissances ne s'affrontent
    jamais directement (équilibre de la terreur nucléaire), mais par pays
    interposés et par la course aux armements et à l'espace.

    ## Crises majeures
    - Blocus de Berlin (1948), construction du Mur (1961)
    - Crise des missiles de Cuba (1962) — point culminant
    - Guerres de Corée et du Vietnam

    Fin : chute du mur de Berlin (1989) et effondrement de l'URSS (1991).
    """)

add("histoire", "decolonisation", "txt", "La décolonisation",
    "Processus d'accession à l'indépendance des anciennes colonies au XXe siècle et ses conséquences.",
    ["Histoire", "XXe siècle"], """
    LA DÉCOLONISATION

    Après la Seconde Guerre mondiale, les empires coloniaux européens
    s'effondrent. Les peuples colonisés revendiquent leur indépendance, portés
    par le droit des peuples à disposer d'eux-mêmes.

    Deux voies principales :
    - Pacifique / négociée : Inde (1947, Gandhi et la non-violence)
    - Conflits armés : Indochine, Algérie (guerre de 1954-1962)

    Vague principale : années 1950-1960, notamment en Afrique (1960 = « année de
    l'Afrique », 17 pays indépendants).

    Conséquences : émergence du « Tiers-Monde », nouvelles nations, mais aussi
    frontières héritées contestées et difficultés économiques post-coloniales.
    """)

# ── GEOGRAPHIE ────────────────────────────────────────────────────────────────
add("geo", "tectonique-des-plaques", "md", "La tectonique des plaques",
    "Dérive des continents, mouvements des plaques et leur lien avec séismes, volcans et reliefs.",
    ["Géographie", "Géologie"], """
    # La tectonique des plaques

    La couche externe rigide de la Terre (lithosphère) est fragmentée en une
    douzaine de **plaques** qui se déplacent lentement (quelques cm/an) sur le
    manteau plus visqueux.

    ## Types de frontières
    | Frontière | Mouvement | Conséquence |
    |-----------|-----------|-------------|
    | Divergente | Les plaques s'écartent | Dorsales océaniques |
    | Convergente | Les plaques se rapprochent | Montagnes, fosses, volcans |
    | Transformante | Les plaques glissent | Séismes (faille de San Andreas) |

    Cette théorie, confirmée dans les années 1960, explique la formation des
    chaînes de montagnes, les tremblements de terre et le volcanisme.
    """)

add("geo", "urbanisation-mondiale", "txt", "L'urbanisation dans le monde",
    "Croissance des villes, métropolisation et défis du développement urbain durable.",
    ["Géographie", "Société"], """
    L'URBANISATION DANS LE MONDE

    Depuis 2007, plus de la moitié de l'humanité vit en ville. Ce taux dépasse
    80 % dans les pays développés et continue de croître dans les pays en
    développement.

    Métropolisation : concentration des populations, des activités et du pouvoir
    dans de grandes métropoles (Tokyo, Delhi, Shanghai dépassent 25 millions
    d'habitants).

    Défis :
    - Logement et bidonvilles
    - Transports et congestion
    - Pollution et étalement urbain
    - Inégalités sociales

    La ville durable cherche à concilier densité, mobilités douces, espaces verts
    et sobriété énergétique.
    """)

add("geo", "demographie", "pdf", "Les bases de la démographie",
    "Indicateurs démographiques clés, transition démographique et enjeux du vieillissement.",
    ["Géographie", "Démographie"], """
    La démographie étudie les populations humaines : leur taille, leur structure
    et leur évolution.

    ## Indicateurs clés
    - Taux de natalité : naissances pour 1000 habitants par an.
    - Taux de mortalité : décès pour 1000 habitants par an.
    - Solde naturel : différence entre les deux.
    - Indice de fécondité : nombre moyen d'enfants par femme (2,1 pour le
      renouvellement des générations).
    - Espérance de vie : durée de vie moyenne à la naissance.

    ## La transition démographique
    Passage d'un régime ancien (forte natalité, forte mortalité) à un régime
    moderne (faible natalité, faible mortalité), en passant par une phase de
    forte croissance.

    ## Enjeux actuels
    Les pays développés font face au vieillissement et au déclin de population,
    tandis que plusieurs pays d'Afrique connaissent encore une forte croissance.
    """)

# ── BIOLOGIE ──────────────────────────────────────────────────────────────────
add("bio", "evolution-darwin", "md", "L'évolution et la sélection naturelle",
    "Théorie de l'évolution de Darwin, sélection naturelle et origine de la biodiversité.",
    ["Biologie", "Évolution"], """
    # L'évolution et la sélection naturelle

    Formalisée par **Charles Darwin** (1859), la théorie de l'évolution explique
    la diversité du vivant par la **descendance avec modification**.

    ## Le mécanisme : la sélection naturelle
    1. Les individus d'une espèce présentent des **variations** (héritables).
    2. Les ressources sont limitées → **lutte pour la survie**.
    3. Les individus les mieux **adaptés** survivent et se reproduisent davantage.
    4. Leurs caractères se répandent dans la population au fil des générations.

    Sur de longues durées, ce processus produit de nouvelles espèces. Les preuves
    sont nombreuses : fossiles, anatomie comparée, génétique (ADN commun).
    """)

add("bio", "photosynthese", "pdf", "La photosynthèse",
    "Processus par lequel les plantes convertissent la lumière en énergie chimique, et son rôle pour la vie.",
    ["Biologie", "Végétaux"], """
    La photosynthèse est le processus par lequel les plantes, les algues et
    certaines bactéries produisent leur matière organique à partir de lumière.

    ## Le principe
    Grâce à la chlorophylle (pigment vert des feuilles), la plante capte
    l'énergie lumineuse et transforme le dioxyde de carbone (CO2) et l'eau (H2O)
    en glucose (sucre) et en dioxygène (O2).

    Équation simplifiée :
    6 CO2 + 6 H2O + lumière -> C6H12O6 + 6 O2

    ## Pourquoi c'est essentiel
    - La photosynthèse produit le dioxygène que nous respirons.
    - Elle est à la base de presque toutes les chaînes alimentaires.
    - Elle capte du CO2, jouant un rôle dans la régulation du climat.

    Elle se déroule principalement dans les chloroplastes des cellules végétales,
    surtout le jour quand la lumière est disponible.
    """)

add("bio", "systeme-nerveux", "md", "Le système nerveux",
    "Organisation du système nerveux, rôle des neurones et transmission de l'influx nerveux.",
    ["Biologie", "Anatomie"], """
    # Le système nerveux

    Le système nerveux commande et coordonne l'organisme. Il se divise en :
    - **Système nerveux central** : cerveau et moelle épinière (traitement).
    - **Système nerveux périphérique** : nerfs (transmission des informations).

    ## Le neurone
    Cellule de base, composée d'un corps cellulaire, de dendrites (réception) et
    d'un axone (émission). L'information circule sous forme d'**influx nerveux**
    (signal électrique), puis se transmet d'un neurone à l'autre via des
    **synapses** grâce à des messagers chimiques (neurotransmetteurs).

    Le cerveau humain compte environ 86 milliards de neurones, formant un réseau
    d'une complexité inégalée.
    """)

add("bio", "classification-vivant", "txt", "La classification du vivant",
    "Comment les êtres vivants sont classés : des règnes aux espèces, et la notion de parenté évolutive.",
    ["Biologie"], """
    LA CLASSIFICATION DU VIVANT

    Classer le vivant = regrouper les espèces selon leurs caractères communs et
    leur parenté évolutive.

    Niveaux (du plus large au plus précis) :
    Règne > Embranchement > Classe > Ordre > Famille > Genre > Espèce

    Exemple pour l'humain :
    Animal > Chordés > Mammifères > Primates > Hominidés > Homo > Homo sapiens

    La classification moderne (phylogénétique) regroupe les espèces partageant un
    ancêtre commun, à partir de critères anatomiques et surtout génétiques (ADN).
    Le nom scientifique en latin (genre + espèce) est universel : Homo sapiens,
    Canis lupus.
    """)

# ── CHIMIE ────────────────────────────────────────────────────────────────────
add("chimie", "acides-et-bases-ph", "md", "Acides, bases et pH",
    "Notions d'acide et de base, échelle de pH et réactions de neutralisation.",
    ["Chimie"], """
    # Acides, bases et pH

    Le **pH** mesure l'acidité d'une solution, sur une échelle de 0 à 14 :
    - pH < 7 : solution **acide** (jus de citron, vinaigre)
    - pH = 7 : **neutre** (eau pure)
    - pH > 7 : solution **basique** (savon, eau de Javel)

    Un acide libère des ions H⁺ ; une base les capte (ou libère des OH⁻).

    La **neutralisation** est la réaction entre un acide et une base, qui produit
    de l'eau et un sel. L'échelle de pH est **logarithmique** : une unité de pH
    correspond à un facteur 10 d'acidité.
    """)

add("chimie", "etats-de-la-matiere", "txt", "Les états de la matière",
    "Les trois états principaux, leurs changements et l'interprétation à l'échelle des molécules.",
    ["Chimie", "Physique"], """
    LES ÉTATS DE LA MATIÈRE

    Trois états principaux :
    - SOLIDE : forme et volume propres, molécules serrées et ordonnées
    - LIQUIDE : volume propre mais épouse la forme du récipient
    - GAZEUX : ni forme ni volume propres, molécules très dispersées

    Changements d'état :
    - Fusion (solide -> liquide), Solidification (liquide -> solide)
    - Vaporisation (liquide -> gaz), Liquéfaction (gaz -> liquide)
    - Sublimation (solide -> gaz directement)

    Ces transformations dépendent de la température et de la pression. La masse se
    conserve toujours lors d'un changement d'état (seule la disposition des
    molécules change).
    """)

# ── PHYSIQUE ──────────────────────────────────────────────────────────────────
add("physique", "electricite-bases", "md", "Les bases de l'électricité",
    "Tension, intensité, résistance et loi d'Ohm : les grandeurs fondamentales d'un circuit électrique.",
    ["Physique", "Électricité"], """
    # Les bases de l'électricité

    Un courant électrique est un déplacement de charges (électrons) dans un
    conducteur. Trois grandeurs clés :

    | Grandeur | Symbole | Unité |
    |----------|---------|-------|
    | Tension | U | volt (V) |
    | Intensité | I | ampère (A) |
    | Résistance | R | ohm (Ω) |

    ## La loi d'Ohm
    $$ U = R \\times I $$

    Analogie hydraulique : la tension est la pression, l'intensité le débit, la
    résistance l'étroitesse du tuyau. En série, les résistances s'additionnent ;
    en parallèle, c'est l'inverse des résistances qui s'additionne.
    """)

add("physique", "ondes-et-son", "txt", "Les ondes et le son",
    "Notion d'onde, fréquence, longueur d'onde et propriétés du son.",
    ["Physique"], """
    LES ONDES ET LE SON

    Une onde est une perturbation qui se propage en transportant de l'énergie,
    sans transport de matière.

    Caractéristiques :
    - Fréquence (Hz) : nombre d'oscillations par seconde
    - Longueur d'onde : distance entre deux crêtes
    - Amplitude : intensité de la perturbation

    Le SON est une onde mécanique qui a besoin d'un milieu pour se propager (air,
    eau, solide) — pas de son dans le vide. Sa vitesse dans l'air est d'environ
    340 m/s. L'oreille humaine perçoit de 20 Hz à 20 000 Hz.

    La lumière, elle, est une onde électromagnétique qui se propage même dans le
    vide, à environ 300 000 km/s.
    """)

add("physique", "thermodynamique", "pdf", "Introduction à la thermodynamique",
    "Chaleur, température, énergie interne et premiers principes de la thermodynamique.",
    ["Physique", "Énergie"], """
    La thermodynamique étudie les échanges d'énergie sous forme de chaleur et de
    travail.

    ## Température et chaleur
    La température mesure l'agitation des molécules (en kelvin ou degrés Celsius).
    La chaleur est un transfert d'énergie d'un corps chaud vers un corps froid.
    Ce ne sont pas la même chose : la chaleur circule, la température est un état.

    ## Premier principe
    L'énergie d'un système isolé se conserve. La variation d'énergie interne égale
    la chaleur reçue plus le travail reçu. C'est une forme du principe de
    conservation de l'énergie.

    ## Deuxième principe
    Les transferts spontanés vont du chaud vers le froid, jamais l'inverse sans
    apport d'énergie. La notion d'entropie traduit le désordre croissant d'un
    système isolé.

    Applications : moteurs thermiques, réfrigérateurs, pompes à chaleur.
    """)

add("physique", "relativite-vulgarisee", "md", "La relativité d'Einstein (vulgarisée)",
    "Idées clés de la relativité restreinte et générale, expliquées simplement.",
    ["Physique", "Astronomie"], """
    # La relativité d'Einstein (vulgarisée)

    ## Relativité restreinte (1905)
    - La vitesse de la lumière est la même pour tous les observateurs (~300 000 km/s).
    - Conséquence surprenante : le temps et les distances ne sont pas absolus. À
      très grande vitesse, le temps ralentit (**dilatation du temps**).
    - L'équivalence masse-énergie : **E = mc²**.

    ## Relativité générale (1915)
    La gravité n'est pas une force « classique » mais une **courbure de
    l'espace-temps** causée par la masse. Une planète tourne autour du Soleil car
    le Soleil déforme l'espace autour de lui, comme une boule sur un drap tendu.

    Vérifiée par de nombreuses observations (déviation de la lumière, GPS, ondes
    gravitationnelles).
    """)

# ── MATHEMATIQUES ─────────────────────────────────────────────────────────────
add("maths", "statistiques-bases", "md", "Les bases des statistiques",
    "Moyenne, médiane, étendue et écart-type pour décrire un ensemble de données.",
    ["Mathématiques", "Statistiques"], """
    # Les bases des statistiques

    Décrire une série de données avec quelques indicateurs :

    | Indicateur | Définition |
    |------------|------------|
    | Moyenne | Somme des valeurs / nombre de valeurs |
    | Médiane | Valeur centrale (50 % au-dessus, 50 % en dessous) |
    | Étendue | Différence entre la plus grande et la plus petite valeur |
    | Écart-type | Mesure de la dispersion autour de la moyenne |

    La médiane est plus robuste que la moyenne face aux valeurs extrêmes : un
    salaire très élevé tire la moyenne vers le haut, mais pas la médiane. Bien
    choisir son indicateur est essentiel pour ne pas être trompé par les chiffres.
    """)

add("maths", "equation-second-degre", "pdf", "L'équation du second degré",
    "Résolution des équations du type ax² + bx + c = 0 grâce au discriminant.",
    ["Mathématiques", "Algèbre"], """
    Une équation du second degré s'écrit sous la forme :
    a*x^2 + b*x + c = 0  (avec a non nul).

    ## Le discriminant
    On calcule d'abord le discriminant, noté delta :
    delta = b^2 - 4*a*c

    Trois cas se présentent :
    - Si delta > 0 : deux solutions réelles distinctes.
      x1 = (-b - racine(delta)) / (2a)   et   x2 = (-b + racine(delta)) / (2a)
    - Si delta = 0 : une solution double, x = -b / (2a).
    - Si delta < 0 : aucune solution réelle.

    ## Interprétation
    Les solutions sont les points où la parabole d'équation y = ax^2 + bx + c
    coupe l'axe des abscisses. Le signe de a indique si la parabole est tournée
    vers le haut (a > 0) ou vers le bas (a < 0).

    Exemple : x^2 - 5x + 6 = 0, delta = 25 - 24 = 1, solutions x = 2 et x = 3.
    """)

add("maths", "trigonometrie", "md", "Introduction à la trigonométrie",
    "Sinus, cosinus et tangente dans le triangle rectangle et sur le cercle trigonométrique.",
    ["Mathématiques", "Géométrie"], """
    # Introduction à la trigonométrie

    Dans un triangle rectangle, pour un angle donné :

    - **sinus** = côté opposé / hypoténuse
    - **cosinus** = côté adjacent / hypoténuse
    - **tangente** = côté opposé / côté adjacent

    Moyen mnémotechnique : **SOH-CAH-TOA**.

    Le **cercle trigonométrique** (rayon 1) généralise ces notions à tous les
    angles : un point du cercle a pour coordonnées (cos θ, sin θ). La
    trigonométrie est essentielle en physique (ondes), en navigation et en
    informatique graphique (rotations).
    """)

add("maths", "logarithmes", "txt", "Logarithmes et exponentielles",
    "Notion de logarithme, lien avec l'exponentielle et exemples d'échelles logarithmiques.",
    ["Mathématiques"], """
    LOGARITHMES ET EXPONENTIELLES

    Le logarithme répond à la question : « à quelle puissance faut-il élever la
    base pour obtenir ce nombre ? »
    Exemple (base 10) : log(1000) = 3, car 10^3 = 1000.

    Le logarithme est la fonction RÉCIPROQUE de l'exponentielle :
    si y = 10^x, alors x = log(y).

    Propriété clé : log(a x b) = log(a) + log(b). Le logarithme transforme les
    multiplications en additions.

    Échelles logarithmiques courantes : le pH (chimie), les décibels (son), la
    magnitude des séismes (échelle de Richter). Sur ces échelles, +1 correspond
    à un facteur 10.
    """)

# ── ASTRONOMIE ────────────────────────────────────────────────────────────────
add("astro", "big-bang", "md", "Le Big Bang et l'origine de l'Univers",
    "Théorie du Big Bang, expansion de l'Univers et preuves observationnelles.",
    ["Astronomie", "Cosmologie"], """
    # Le Big Bang et l'origine de l'Univers

    Selon la théorie du **Big Bang**, l'Univers est né il y a environ **13,8
    milliards d'années** à partir d'un état extrêmement dense et chaud, puis n'a
    cessé de se dilater et de se refroidir.

    Attention : ce n'est pas une « explosion » dans l'espace, mais une **expansion
    de l'espace lui-même**.

    ## Preuves
    - L'**expansion de l'Univers** : les galaxies s'éloignent les unes des autres
      (loi de Hubble).
    - Le **fond diffus cosmologique** : un rayonnement résiduel détecté en 1965,
      « écho » du Big Bang.
    - L'**abondance des éléments légers** (hydrogène, hélium) conforme aux prédictions.
    """)

add("astro", "trous-noirs", "txt", "Les trous noirs",
    "Qu'est-ce qu'un trou noir, comment il se forme et pourquoi même la lumière n'en sort pas.",
    ["Astronomie"], """
    LES TROUS NOIRS

    Un trou noir est une région de l'espace où la gravité est si intense que rien
    ne peut s'en échapper, pas même la lumière — d'où son nom.

    Formation : à la mort d'une étoile très massive, son cœur s'effondre sur
    lui-même, concentrant une énorme masse dans un volume minuscule.

    L'horizon des événements est la « frontière » au-delà de laquelle aucun retour
    n'est possible. Au centre se trouverait une singularité, où les lois connues
    de la physique ne s'appliquent plus.

    En 2019, la première « image » d'un trou noir (celui de la galaxie M87) a été
    obtenue. Des trous noirs supermassifs occupent le centre de la plupart des
    galaxies, dont la nôtre (Sagittarius A*).
    """)

# ── ECONOMIE / FINANCE ────────────────────────────────────────────────────────
add("eco", "pib-et-croissance", "md", "PIB et croissance économique",
    "Définition du PIB, ce qu'il mesure (et ne mesure pas) et notion de croissance.",
    ["Économie"], """
    # PIB et croissance économique

    Le **Produit Intérieur Brut (PIB)** mesure la valeur de toutes les richesses
    (biens et services) produites dans un pays sur une année.

    - La **croissance** est l'augmentation du PIB d'une période à l'autre (en %).
    - Le **PIB par habitant** donne une idée du niveau de vie moyen.

    ## Limites
    Le PIB ne dit rien sur :
    - les inégalités de répartition ;
    - le bien-être, la santé, l'éducation ;
    - l'impact environnemental (il compte même la « réparation » des dégâts).

    D'où des indicateurs complémentaires comme l'IDH (Indice de Développement
    Humain).
    """)

add("eco", "mondialisation", "txt", "La mondialisation",
    "Intégration croissante des économies mondiales, ses moteurs et ses effets contrastés.",
    ["Économie", "Société"], """
    LA MONDIALISATION

    La mondialisation est l'intégration croissante des économies et des sociétés
    à l'échelle planétaire : échanges de biens, de services, de capitaux,
    d'informations et de personnes.

    Moteurs :
    - Baisse des coûts de transport (conteneurisation)
    - Révolution numérique et Internet
    - Libéralisation des échanges (accords commerciaux)

    Effets positifs : baisse des prix, accès à de nouveaux marchés, sortie de la
    pauvreté pour des centaines de millions de personnes.

    Effets contestés : délocalisations, creusement de certaines inégalités,
    dépendance des chaînes d'approvisionnement, impact environnemental.
    """)

add("eco", "blockchain-crypto", "md", "Blockchain et cryptomonnaies",
    "Principe de la blockchain, fonctionnement des cryptomonnaies et notion de décentralisation.",
    ["Économie", "Finance", "Blockchain"], """
    # Blockchain et cryptomonnaies

    Une **blockchain** est un registre numérique partagé, infalsifiable et
    **décentralisé** : les transactions sont regroupées en « blocs » liés les uns
    aux autres par cryptographie, et copiés sur des milliers d'ordinateurs.

    ## Cryptomonnaies
    Le **Bitcoin** (2009) est la première application : une monnaie numérique sans
    banque centrale, dont les transactions sont validées par le réseau (« mineurs »).

    ## Atouts et limites
    - **+** : transparence, pas d'intermédiaire, résistance à la censure.
    - **−** : volatilité, consommation énergétique (preuve de travail), usages
      spéculatifs et frauduleux.

    Au-delà des monnaies, la blockchain sert aussi aux contrats intelligents
    (*smart contracts*) et à la traçabilité.
    """)

add("eco", "budget-personnel", "pdf", "Gérer son budget personnel",
    "Méthode simple pour suivre ses revenus et dépenses, épargner et éviter le surendettement.",
    ["Finance", "Vie pratique"], """
    Gérer son budget, c'est garder le contrôle de son argent en suivant ce qui
    entre et ce qui sort.

    ## Les étapes
    1. Lister ses revenus mensuels (salaire, aides, etc.).
    2. Lister ses dépenses fixes (loyer, abonnements, crédits).
    3. Estimer ses dépenses variables (courses, loisirs, transports).
    4. Calculer le reste à vivre = revenus - dépenses.

    ## La règle 50/30/20
    Une répartition simple du revenu :
    - 50 % pour les besoins essentiels
    - 30 % pour les envies (loisirs, sorties)
    - 20 % pour l'épargne et le remboursement de dettes

    ## Bonnes pratiques
    Se constituer une épargne de précaution (3 à 6 mois de dépenses), automatiser
    un virement d'épargne en début de mois, et éviter les crédits à la
    consommation coûteux.
    """)

# ── DROIT ─────────────────────────────────────────────────────────────────────
add("droit", "droits-fondamentaux", "md", "Les droits fondamentaux",
    "Notion de droits fondamentaux, libertés individuelles et textes qui les garantissent.",
    ["Droit"], """
    # Les droits fondamentaux

    Les droits fondamentaux sont les droits essentiels reconnus à toute personne,
    protégés par des textes de valeur supérieure.

    ## Exemples
    - Liberté d'expression, de conscience, de réunion
    - Droit à la vie privée
    - Égalité devant la loi, non-discrimination
    - Droit à un procès équitable

    ## Textes de référence
    - Déclaration des droits de l'homme et du citoyen (1789)
    - Déclaration universelle des droits de l'homme (ONU, 1948)
    - Convention européenne des droits de l'homme (1950)

    En France, le Conseil constitutionnel veille à ce que les lois respectent ces
    droits.
    """)

# ── PHILOSOPHIE ───────────────────────────────────────────────────────────────
add("philo", "ethique-morale", "md", "Éthique et morale",
    "Distinction entre éthique et morale et présentation des grandes approches éthiques.",
    ["Philosophie", "Éthique"], """
    # Éthique et morale

    - **Morale** : ensemble de règles du bien et du mal, souvent héritées d'une
      société ou d'une tradition.
    - **Éthique** : réflexion critique sur ces règles, sur la manière de bien agir.

    ## Trois grandes approches
    | Approche | Critère du « bien agir » |
    |----------|--------------------------|
    | Conséquentialisme | Les conséquences de l'acte (utilitarisme) |
    | Déontologie | Le respect du devoir et de règles (Kant) |
    | Éthique des vertus | Le caractère vertueux de la personne (Aristote) |

    Ces approches s'appliquent aujourd'hui à la bioéthique, à l'écologie ou à
    l'intelligence artificielle.
    """)

# ── LANGUES ───────────────────────────────────────────────────────────────────
add("langues", "anglais-vocabulaire-pro", "md", "Anglais : vocabulaire professionnel",
    "Expressions et vocabulaire courants en anglais dans un contexte professionnel.",
    ["Langues", "Anglais"], """
    # Anglais : vocabulaire professionnel

    ## Réunions
    - *to schedule a meeting* : planifier une réunion
    - *agenda* : ordre du jour
    - *minutes* : compte-rendu
    - *deadline* : échéance

    ## Emails
    - *Please find attached…* : veuillez trouver ci-joint…
    - *Looking forward to your reply* : dans l'attente de votre réponse
    - *Best regards* : cordialement

    ## Faux-amis fréquents
    | Anglais | ≠ Faux sens | Vrai sens |
    |---------|-------------|-----------|
    | *eventually* | éventuellement | finalement |
    | *actually* | actuellement | en fait |
    | *to attend* | attendre | assister à |
    """)

add("langues", "allemand-bases", "txt", "Allemand : les bases",
    "Salutations, présent de quelques verbes et particularité des articles allemands.",
    ["Langues", "Allemand"], """
    ALLEMAND : LES BASES

    Salutations : Hallo (bonjour), Guten Tag (bonjour, formel), Danke (merci),
    Bitte (s'il vous plaît / de rien), Tschüss (salut, au revoir).

    Présent du verbe "sein" (être) :
        ich bin, du bist, er/sie/es ist,
        wir sind, ihr seid, sie/Sie sind

    Particularité : trois genres pour les articles définis -> der (masculin),
    die (féminin), das (neutre). Et surtout, l'allemand utilise des CAS
    (nominatif, accusatif, datif, génitif) qui modifient les articles selon la
    fonction du mot dans la phrase. Les noms communs prennent toujours une
    majuscule.
    """)

add("langues", "conjugaison-francaise", "md", "Français : les temps de l'indicatif",
    "Présent, imparfait, passé composé et futur : repères pour bien employer les temps de l'indicatif.",
    ["Langues", "Français"], """
    # Français : les temps de l'indicatif

    | Temps | Usage | Exemple (parler) |
    |-------|-------|------------------|
    | Présent | Action actuelle, vérité générale | *je parle* |
    | Imparfait | Action en cours dans le passé, habitude | *je parlais* |
    | Passé composé | Action passée achevée | *j'ai parlé* |
    | Futur simple | Action à venir | *je parlerai* |

    **Piège classique** : imparfait vs passé composé. L'imparfait pose le décor
    ou décrit une habitude (« il pleuvait, je lisais ») ; le passé composé
    rapporte un événement précis et ponctuel (« soudain, le téléphone a sonné »).
    """)

# ── CINEMA / AUDIOVISUEL ──────────────────────────────────────────────────────
add("cinema", "langage-cinematographique", "md", "Le langage cinématographique",
    "Plans, angles et mouvements de caméra : la grammaire visuelle du cinéma.",
    ["Cinéma", "Audiovisuel"], """
    # Le langage cinématographique

    Le cinéma raconte par l'image grâce à un vocabulaire précis.

    ## Les échelles de plan
    | Plan | Cadre | Effet |
    |------|-------|-------|
    | Plan large | Décor entier | Situer, immersion |
    | Plan moyen | Personnage en pied | Action, relation |
    | Gros plan | Visage | Émotion, intensité |
    | Très gros plan | Détail (œil, objet) | Dramatisation |

    ## Angles et mouvements
    - **Plongée** (vue du dessus) : écrase, rend vulnérable.
    - **Contre-plongée** (vue du dessous) : grandit, donne de la puissance.
    - **Travelling**, **panoramique**, **zoom** : accompagnent ou révèlent.

    Le choix du plan oriente l'émotion et le sens : c'est la base de la mise en
    scène.
    """)

add("cinema", "histoire-du-cinema", "txt", "Petite histoire du cinéma",
    "Des frères Lumière au numérique : les grandes étapes de l'évolution du 7e art.",
    ["Cinéma", "Histoire"], """
    PETITE HISTOIRE DU CINÉMA

    1895 : les frères Lumière organisent la première projection publique payante
    (L'Arrivée d'un train en gare). Le cinéma est né.

    Grandes étapes :
    - Cinéma muet (jusqu'aux années 1920) : Chaplin, Méliès et ses effets spéciaux
    - Arrivée du parlant (1927, "Le Chanteur de jazz")
    - Couleur (généralisée dans les années 1950)
    - Nouvelle Vague française (années 1960)
    - Blockbusters et effets spéciaux (depuis les années 1970-80)
    - Révolution numérique : tournage, montage et images de synthèse (CGI),
      puis diffusion en streaming

    Le cinéma est à la fois un art, une industrie et un langage universel.
    """)

add("cinema", "montage-video", "pdf", "Les bases du montage vidéo",
    "Principes du montage, raccords et rythme pour donner du sens à une suite d'images.",
    ["Cinéma", "Audiovisuel"], """
    Le montage consiste à assembler les plans tournés pour construire un récit
    cohérent et rythmé. C'est souvent là que naît véritablement un film.

    ## Notions clés
    - Le RACCORD : la transition logique entre deux plans (raccord dans le
      mouvement, sur le regard, etc.) pour que l'œil ne soit pas perdu.
    - Le RYTHME : la durée des plans. Des plans courts accélèrent et tendent
      l'action ; des plans longs installent une atmosphère.
    - Le CHAMP / CONTRECHAMP : alterner entre deux personnages lors d'un dialogue.

    ## L'effet Koulechov
    Une expérience célèbre montre que le sens d'un plan dépend de ce qui
    l'entoure : un même visage neutre paraît triste, affamé ou attendri selon le
    plan qui le suit. Le montage crée donc du sens par juxtaposition.

    ## En pratique
    Dérushage (tri des prises), ours (premier assemblage), puis affinage du
    rythme, étalonnage des couleurs et mixage du son.
    """)

# ── PHOTOGRAPHIE ──────────────────────────────────────────────────────────────
add("photo", "exposition-triangle", "md", "Le triangle d'exposition",
    "Ouverture, vitesse et ISO : les trois réglages qui déterminent l'exposition d'une photo.",
    ["Photographie"], """
    # Le triangle d'exposition

    Une photo bien exposée résulte de l'équilibre entre trois réglages :

    | Réglage | Contrôle | Effet secondaire |
    |---------|----------|------------------|
    | Ouverture (f/) | Quantité de lumière | Profondeur de champ (flou d'arrière-plan) |
    | Vitesse d'obturation | Durée d'exposition | Figer ou filer le mouvement |
    | ISO | Sensibilité du capteur | Bruit numérique si trop élevé |

    Modifier l'un oblige à compenser avec un autre. Par exemple, une grande
    ouverture (f/1.8) laisse entrer beaucoup de lumière et crée un beau flou, mais
    impose une vitesse plus rapide pour ne pas surexposer.
    """)

add("photo", "composition-photo", "txt", "Les règles de composition photo",
    "Règle des tiers, lignes directrices et cadrage pour des images plus percutantes.",
    ["Photographie", "Art"], """
    LES RÈGLES DE COMPOSITION PHOTO

    Composer = organiser les éléments dans le cadre pour guider le regard.

    Règle des tiers : on divise l'image en 3x3. Placer les sujets importants sur
    les lignes ou à leurs intersections crée un équilibre plus dynamique qu'un
    sujet centré.

    Autres principes :
    - Lignes directrices : routes, rails, regards qui mènent l'œil vers le sujet
    - Cadrage naturel : une fenêtre, une arche qui encadre le sujet
    - Espace négatif : laisser du vide pour mettre en valeur le sujet
    - Premier plan / arrière-plan : créer de la profondeur

    Ces règles sont des guides : les connaître permet aussi de les transgresser
    volontairement pour un effet précis.
    """)

# ── SPORT ─────────────────────────────────────────────────────────────────────
add("sport", "bienfaits-activite-physique", "md", "Les bienfaits de l'activité physique",
    "Effets de l'exercice régulier sur le corps et l'esprit, et recommandations de base.",
    ["Sport", "Santé"], """
    # Les bienfaits de l'activité physique

    Bouger régulièrement agit sur tout l'organisme :

    - **Cœur** : renforce le muscle cardiaque, réduit le risque cardio-vasculaire.
    - **Muscles et os** : entretient la masse musculaire et la densité osseuse.
    - **Cerveau** : libère des endorphines, réduit le stress et améliore le sommeil.
    - **Métabolisme** : aide à réguler le poids et la glycémie.

    L'OMS recommande au moins **150 minutes** d'activité modérée par semaine
    (marche rapide, vélo) pour un adulte, complétées par du renforcement
    musculaire. L'important est la régularité plus que l'intensité.
    """)

add("sport", "regles-football", "txt", "Les règles de base du football",
    "Principes essentiels du football : déroulé d'un match, hors-jeu et fautes courantes.",
    ["Sport"], """
    LES RÈGLES DE BASE DU FOOTBALL

    Deux équipes de 11 joueurs s'affrontent pour marquer dans le but adverse.
    Un match dure 2 x 45 minutes. Seul le gardien peut toucher le ballon avec les
    mains, dans sa surface de réparation.

    Le HORS-JEU : un attaquant est hors-jeu s'il est plus proche de la ligne de
    but adverse que le ballon ET que l'avant-dernier défenseur au moment de la
    passe.

    Fautes et sanctions :
    - Coup franc en cas de faute
    - Penalty si la faute a lieu dans la surface
    - Carton jaune (avertissement), carton rouge (exclusion)

    Le football est le sport le plus populaire au monde, avec la Coupe du Monde
    comme compétition phare tous les 4 ans.
    """)

# ── GEOPOLITIQUE ──────────────────────────────────────────────────────────────
add("geopolitique", "onu-organisations", "md", "L'ONU et les organisations internationales",
    "Rôle de l'ONU et des principales organisations internationales dans la gouvernance mondiale.",
    ["Géopolitique", "Société"], """
    # L'ONU et les organisations internationales

    Créée en **1945** après la Seconde Guerre mondiale, l'**Organisation des
    Nations Unies** vise à maintenir la paix et la sécurité internationales.

    ## Organes principaux
    - **Assemblée générale** : tous les États membres (193).
    - **Conseil de sécurité** : 15 membres dont 5 permanents avec droit de veto
      (USA, Russie, Chine, France, Royaume-Uni).
    - Agences spécialisées : OMS (santé), UNESCO (éducation/culture), UNICEF (enfance).

    ## Autres organisations
    OTAN (défense), OMC (commerce), FMI et Banque mondiale (finance), Union
    européenne (intégration régionale). Elles structurent la coopération mais
    sont parfois critiquées pour leur efficacité limitée.
    """)

# ── SOCIOLOGIE ────────────────────────────────────────────────────────────────
add("socio", "socialisation", "txt", "La socialisation",
    "Comment l'individu intègre les normes et valeurs de sa société, et le rôle des agents de socialisation.",
    ["Sociologie"], """
    LA SOCIALISATION

    La socialisation est le processus par lequel un individu apprend et intègre
    les normes, valeurs et rôles de sa société, devenant un membre à part entière.

    On distingue :
    - Socialisation primaire : durant l'enfance, surtout par la famille
    - Socialisation secondaire : à l'âge adulte (travail, groupes, conjoint)

    Agents de socialisation : la famille, l'école, les pairs (amis), les médias
    et le monde professionnel.

    Cette notion explique pourquoi nos comportements, goûts et façons de penser
    sont en partie façonnés par notre milieu social, sans être totalement
    déterminés : chacun garde une marge de liberté.
    """)

# ── MYTHOLOGIE ────────────────────────────────────────────────────────────────
add("mythologie", "mythologie-grecque", "md", "La mythologie grecque",
    "Principaux dieux de l'Olympe, héros et fonction des mythes dans la Grèce antique.",
    ["Mythologie", "Histoire"], """
    # La mythologie grecque

    Les Grecs anciens expliquaient le monde par les récits de dieux et de héros.

    ## Les dieux de l'Olympe
    | Dieu | Domaine |
    |------|---------|
    | Zeus | Roi des dieux, ciel et foudre |
    | Héra | Mariage, reine des dieux |
    | Poséidon | Mers et océans |
    | Athéna | Sagesse et guerre stratégique |
    | Arès | Guerre |
    | Aphrodite | Amour et beauté |

    ## Héros et mythes
    Héraclès et ses douze travaux, Ulysse et son odyssée, Persée et la Méduse…
    Ces récits transmettaient des valeurs, expliquaient les phénomènes naturels et
    ont nourri toute la culture occidentale (art, littérature, langue).
    """)

# ── MANAGEMENT / GESTION ──────────────────────────────────────────────────────
add("gestion", "gestion-de-projet-agile", "md", "La gestion de projet agile",
    "Principes de l'agilité, méthode Scrum et différence avec la gestion en cascade.",
    ["Gestion", "Management"], """
    # La gestion de projet agile

    L'**agilité** privilégie l'adaptation continue plutôt qu'un plan rigide fixé
    d'avance. On livre par petits incréments réguliers, en intégrant les retours.

    ## Cascade vs Agile
    - **Cascade** : étapes séquentielles (analyse → conception → développement →
      test). Rigide, peu tolérant au changement.
    - **Agile** : cycles courts (itérations), feedback fréquent, priorités revues.

    ## Scrum (cadre agile populaire)
    - **Sprint** : itération de 1 à 4 semaines.
    - **Product Backlog** : liste priorisée des fonctionnalités.
    - **Rôles** : Product Owner (le quoi), Scrum Master (le cadre), équipe (le comment).
    - Rituels : daily, revue de sprint, rétrospective.
    """)

add("gestion", "marketing-4p", "txt", "Le marketing mix (les 4P)",
    "Les quatre piliers du marketing mix : produit, prix, place et promotion.",
    ["Gestion", "Marketing"], """
    LE MARKETING MIX (LES 4P)

    Le marketing mix décrit les leviers d'action pour commercialiser un produit.
    Quatre composantes, les « 4P » :

    1. PRODUCT (Produit) : caractéristiques, qualité, design, gamme, marque.
    2. PRICE (Prix) : stratégie tarifaire, remises, positionnement.
    3. PLACE (Distribution) : canaux de vente, logistique, points de contact.
    4. PROMOTION (Communication) : publicité, réseaux sociaux, relations presse.

    L'enjeu est la COHÉRENCE entre ces 4 leviers et leur adéquation à la cible.
    Un produit haut de gamme à prix bas vendu en hard-discount enverrait un
    message contradictoire. Certaines approches ajoutent 3P (People, Process,
    Physical evidence) pour les services.
    """)

# ── PREMIERS SECOURS ──────────────────────────────────────────────────────────
add("secours", "gestes-premiers-secours", "pdf", "Les gestes de premiers secours",
    "Conduite à tenir face à une urgence : alerter, et gestes de base (PLS, arrêt cardiaque, étouffement).",
    ["Santé", "Vie pratique"], """
    Connaître quelques gestes simples peut sauver une vie en attendant les
    secours. Ce document est une introduction et ne remplace pas une vraie
    formation (PSC1).

    ## 1. Protéger, Alerter, Secourir
    - PROTÉGER : sécuriser les lieux pour éviter un suraccident.
    - ALERTER : appeler les secours. En France, le 15 (SAMU), le 18 (pompiers) ou
      le 112 (numéro d'urgence européen). Donner l'adresse précise et l'état de
      la victime.
    - SECOURIR : agir selon la situation.

    ## 2. Victime inconsciente qui respire
    La mettre en Position Latérale de Sécurité (PLS) : sur le côté, pour libérer
    les voies respiratoires et éviter l'étouffement.

    ## 3. Arrêt cardiaque (inconsciente, ne respire plus)
    Lancer le massage cardiaque : compressions au centre du thorax, environ 100 à
    120 par minute. Utiliser un défibrillateur (DAE) si disponible, en suivant ses
    instructions vocales.

    ## 4. Étouffement
    Si la personne ne peut plus parler ni respirer : 5 claques dans le dos, puis
    si besoin 5 compressions abdominales (méthode de Heimlich).
    """)

# ── PSYCHOLOGIE ───────────────────────────────────────────────────────────────
add("psycho", "memoire-apprentissage", "md", "Mémoire et apprentissage",
    "Types de mémoire et techniques efficaces pour mieux apprendre et retenir.",
    ["Psychologie", "Apprentissage"], """
    # Mémoire et apprentissage

    ## Les types de mémoire
    - **Mémoire sensorielle** : très brève (une fraction de seconde).
    - **Mémoire à court terme / de travail** : quelques secondes, capacité limitée.
    - **Mémoire à long terme** : durable, capacité quasi illimitée.

    ## Techniques d'apprentissage efficaces
    | Technique | Principe |
    |-----------|----------|
    | Répétition espacée | Réviser à intervalles croissants |
    | Rappel actif | Se tester plutôt que relire |
    | Élaboration | Relier la nouvelle info à ce qu'on sait déjà |
    | Sommeil | Consolide la mémoire après l'apprentissage |

    Relire passivement est l'une des méthodes les **moins** efficaces, malgré sa
    popularité.
    """)

# ──────────────────────────────────────────────────────────────────────────────
# Rendu PDF (fpdf2 + DejaVu) — corps SANS tableaux markdown.
# ──────────────────────────────────────────────────────────────────────────────
def render_pdf(titre: str, body: str, path: str):
    from fpdf import FPDF
    from fpdf.enums import XPos, YPos

    pdf = FPDF(format="A4", unit="mm")
    pdf.set_margins(20, 20, 20)
    pdf.set_auto_page_break(True, margin=20)
    pdf.add_font("DejaVu", "", FONT_REG)
    pdf.add_font("DejaVu", "B", FONT_BOLD)
    pdf.add_page()
    w = pdf.epw

    def block(text, style="", size=11, h=6, gap=2.0):
        pdf.set_font("DejaVu", style, size)
        # new_x=LMARGIN : chaque bloc repart à la marge gauche (sinon fpdf2
        # repositionne le curseur à droite → texte qui déborde de la page).
        pdf.multi_cell(w=w, h=h, text=text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        if gap:
            pdf.ln(gap)

    block(titre, "B", 18, 9, gap=3)

    # On regroupe les lignes physiques d'un même paragraphe (séparé par une
    # ligne vide) en un seul bloc, pour un retour à la ligne propre.
    para: list[str] = []

    def flush():
        if para:
            block(" ".join(p.strip() for p in para), "", 11, 6, gap=2)
            para.clear()

    for raw in body.splitlines():
        s = raw.strip()
        if not s:
            flush()
            continue
        if s.startswith("## "):
            flush(); block(s[3:].strip(), "B", 13, 7, gap=1)
        elif s.startswith("# "):
            flush(); block(s[2:].strip(), "B", 15, 8, gap=1)
        elif s.startswith("- "):
            flush(); block("•  " + s[2:].strip().replace("**", ""), "", 11, 6, gap=1)
        else:
            para.append(s.replace("**", ""))
    flush()
    pdf.output(path)


def main():
    os.makedirs(UPLOADS, exist_ok=True)

    # Charger le seed.json existant (produit par build_content.py)
    seed_path = os.path.join(UPLOADS, "seed.json")
    if os.path.exists(seed_path):
        with open(seed_path, encoding="utf-8") as fh:
            seed = json.load(fh)
    else:
        seed = {"version": 2, "defaults": {"description": "Fiche de la base communautaire BABUS"}, "files": []}

    existing_names = {f["filename"] for f in seed.get("files", [])}

    written, added = 0, 0
    for f in NEW:
        filename = f"{f['domain']}_{f['slug']}-babbusteam_2026-06_v1.{f['ext']}"
        path = os.path.join(UPLOADS, filename)
        if not os.path.exists(path):
            if f["ext"] == "pdf":
                render_pdf(f["titre"], f["body"], path)
            else:
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(f["body"])
            written += 1
        if filename not in existing_names:
            seed["files"].append({"filename": filename, "titre": f["titre"],
                                  "description": f["description"], "tags": f["tags"]})
            existing_names.add(filename)
            added += 1

    seed["files"].sort(key=lambda x: x["filename"])
    with open(seed_path, "w", encoding="utf-8") as fh:
        json.dump(seed, fh, ensure_ascii=False, indent=2)
        fh.write("\n")

    print(f"[ok] {written} fichiers écrits, {added} entrées ajoutées, total seed = {len(seed['files'])}")


if __name__ == "__main__":
    main()
