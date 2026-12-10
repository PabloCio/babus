#!/usr/bin/env python3
"""Génère le contenu de démo BABUS.

- Écrit des fiches multi-domaines (hors IT) en .md / .txt dans ../uploads
- Reconstruit ../uploads/seed.json avec des titres + descriptions + tags
  propres pour TOUTES les fiches (IT existantes + nouvelles).

Lancer depuis n'importe où :  python build_content.py
Le seed du backend (main.py) relit seed.json au boot et importe les nouveaux
fichiers (idempotent par nom de fichier).
"""
import os
import json
import textwrap

UPLOADS = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "demo-content"))

# ──────────────────────────────────────────────────────────────────────────────
# 1) Métadonnées propres pour les fiches IT DÉJÀ présentes dans /uploads.
#    (titre lisible + description réelle + tags). Remplace les "Import auto (POC)".
# ──────────────────────────────────────────────────────────────────────────────
EXISTING = {
  "algo_algebre-de-boole-algorithmique-logique-collectif_2024-01_v2.pdf":
    ("Algèbre de Boole et logique", "Opérateurs logiques, tables de vérité et simplification d'expressions booléennes — socle de la logique numérique et des conditions en programmation.", ["Algorithmique", "Logique"]),
  "algo_arbres-et-graphes-algorithmique-structures-babbusteam_2026-04_v1.pdf":
    ("Arbres et graphes", "Structures arborescentes, parcours (DFS/BFS), graphes orientés et pondérés, et leurs algorithmes fondamentaux.", ["Algorithmique", "Structures"]),
  "algo_caracteres-et-chaines-algorithmique-programmation-collectif_2024-01_v1.pdf":
    ("Caractères et chaînes de caractères", "Encodage des caractères, manipulation de chaînes et algorithmes de recherche de motifs.", ["Algorithmique", "Programmation"]),
  "algo_complexite-big-o-algorithmique-bigo-babbusteam_2026-04_v1.md":
    ("Complexité algorithmique (Big-O)", "Notation asymptotique O(n), comparaison des coûts temps/mémoire et choix d'algorithmes selon l'échelle des données.", ["Algorithmique", "Big-O", "Complexité"]),
  "algo_piles-et-files-algorithmique-structures-babbusteam_2026-04_v1.md":
    ("Piles et files", "Structures LIFO et FIFO : principes, opérations, et cas d'usage (pile d'appels, file de tâches).", ["Algorithmique", "Structures"]),
  "algo_programmation-dynamique-algorithmique-optimisation-babbusteam_2026-04_v1.md":
    ("Programmation dynamique", "Découper un problème en sous-problèmes chevauchants, mémoïsation et tabulation pour optimiser le temps de calcul.", ["Algorithmique", "Optimisation"]),
  "algo_programmation-orientee-objet-programmation-python-babbusteam_2026-04_v1.md":
    ("Programmation orientée objet en Python", "Classes, objets, héritage, encapsulation et polymorphisme illustrés en Python.", ["Programmation", "Python"]),
  "algo_python-bases-syntaxe-programmation-python-babbusteam_2026-04_v1.pdf":
    ("Python — les bases de la syntaxe", "Variables, types, conditions, boucles et fonctions : la syntaxe fondamentale de Python.", ["Programmation", "Python"]),
  "algo_recursivite-algorithmique-python-babbusteam_2026-04_v1.md":
    ("La récursivité", "Fonctions récursives, cas de base, pile d'appels et comparaison avec l'itératif.", ["Algorithmique", "Python", "Récursivité"]),
  "algo_structures-de-controles-algorithmique-programmation-collectif_2024-01_v1.pdf":
    ("Structures de contrôle", "Conditions, boucles et branchements : le contrôle du flux d'exécution d'un programme.", ["Algorithmique", "Programmation"]),
  "algo_structures-donnees-listes-algorithmique-structures-babbusteam_2026-04_v1.pdf":
    ("Structures de données : les listes", "Listes chaînées et tableaux dynamiques : insertion, suppression, accès et complexités associées.", ["Algorithmique", "Structures"]),
  "algo_tri-et-recherche-algorithmique-tri-babbusteam_2026-04_v1.pdf":
    ("Algorithmes de tri et de recherche", "Tri à bulles, tri rapide, tri fusion et recherche dichotomique avec leurs complexités.", ["Algorithmique"]),
  "algo_types-donnees-non-standards-algorithmique-structures-collectif_2024-01_v1.pdf":
    ("Types de données non standards", "Dictionnaires, ensembles, tuples et types composés au-delà des primitives.", ["Algorithmique", "Structures"]),
  "devops_api-rest-design-guide-devops-api-babbusteam_2026-04_v1.md":
    ("Concevoir une API REST", "Principes REST, verbes HTTP, ressources, codes de statut et bonnes pratiques de versioning.", ["DevOps", "API"]),
  "devops_ci-cd-pipeline-github-actions-devops-ci-cd-babbusteam_2026-04_v1.pdf":
    ("Pipeline CI/CD avec GitHub Actions", "Automatiser build, tests et déploiement via des workflows GitHub Actions.", ["DevOps", "CI/CD"]),
  "devops_docker-compose-guide-devops-docker-babbusteam_2026-04_v1.pdf":
    ("Guide Docker Compose", "Orchestrer plusieurs conteneurs avec un fichier compose : services, réseaux, volumes.", ["DevOps", "Docker"]),
  "devops_docker-introduction-devops-docker-babbusteam_2026-04_v1.md":
    ("Introduction à Docker", "Images, conteneurs, Dockerfile et isolation : les fondamentaux de la conteneurisation.", ["DevOps", "Docker"]),
  "devops_git-branching-strategies-devops-git-babbusteam_2026-04_v1.md":
    ("Stratégies de branches Git", "Git Flow, GitHub Flow et trunk-based : organiser le travail collaboratif sur un dépôt.", ["DevOps", "Git"]),
  "devops_infrastructure-as-code-terraform-devops-iac-babbusteam_2026-04_v1.pdf":
    ("Infrastructure as Code avec Terraform", "Déclarer et provisionner une infrastructure de façon reproductible avec Terraform.", ["DevOps", "Terraform"]),
  "devops_kubernetes-concepts-base-devops-kubernetes-babbusteam_2026-04_v1.md":
    ("Kubernetes — concepts de base", "Pods, déploiements, services et orchestration de conteneurs à l'échelle.", ["DevOps", "Kubernetes"]),
  "devops_linux-bash-scripting-linux-bash-babbusteam_2026-04_v1.pdf":
    ("Scripting Bash sous Linux", "Variables, conditions, boucles et automatisation de tâches en Bash.", ["Linux", "DevOps"]),
  "devops_monitoring-et-observabilite-devops-monitoring-babbusteam_2026-04_v1.md":
    ("Monitoring et observabilité", "Métriques, logs et traces : les trois piliers pour surveiller un système distribué.", ["DevOps", "Monitoring"]),
  "doc_git-cours-partie1-et-2-devops-git-collectif_2024-01_v1.pdf":
    ("Cours Git (parties 1 et 2)", "Versioning, commits, branches, fusion et résolution de conflits avec Git.", ["DevOps", "Git"]),
  "doc_patch_2026-04_v1.txt":
    ("Notes de patch — exemple", "Exemple de note de version documentant les changements d'une mise à jour logicielle.", ["DevOps"]),
  "doc_rgpd-support-1_2026-04_v1.pdf":
    ("RGPD — support d'introduction", "Principes du Règlement Général sur la Protection des Données : consentement, droits, responsabilités.", ["Sécurité", "Droit"]),
  "intro_introduction-a-informatique-systeme-intro-collectif_2024-01_v1.pdf":
    ("Introduction à l'informatique", "Composants matériels, logiciels, et grands principes du fonctionnement d'un ordinateur.", ["Système"]),
  "reseau_adressage-ipv4-subnetting-reseau-ipv4-babbusteam_2026-04_v1.md":
    ("Adressage IPv4 et subnetting", "Classes d'adresses, masques de sous-réseau, CIDR et découpage en sous-réseaux.", ["Réseau", "IPv4"]),
  "reseau_cours-reseau-cisco-reseau-cisco-collectif_2024-01_v1.pdf":
    ("Cours réseau Cisco", "Fondamentaux des réseaux d'entreprise vus à travers l'écosystème Cisco.", ["Réseau", "Cisco"]),
  "reseau_dns-fonctionnement-reseau-dns-babbusteam_2026-04_v1.md":
    ("Fonctionnement du DNS", "Résolution de noms, types d'enregistrements, hiérarchie des serveurs et cache.", ["Réseau", "DNS"]),
  "reseau_firewall-et-filtrage-reseau-securite-babbusteam_2026-04_v1.pdf":
    ("Pare-feu et filtrage réseau", "Règles de filtrage, pare-feu stateful/stateless et politiques de sécurité réseau.", ["Réseau", "Sécurité"]),
  "reseau_http-et-https-reseau-http-babbusteam_2026-04_v1.md":
    ("HTTP et HTTPS", "Requêtes/réponses, méthodes, codes de statut et apport du chiffrement TLS dans HTTPS.", ["Réseau", "HTTP", "HTTPS"]),
  "reseau_ipv6-migration-reseau-ipv6-babbusteam_2026-04_v1.pdf":
    ("Migration vers IPv6", "Notation, avantages d'IPv6 et stratégies de transition depuis IPv4.", ["Réseau", "IPv6"]),
  "reseau_modele-tcp-ip-reseau-protocoles-babbusteam_2026-04_v1.md":
    ("Le modèle TCP/IP", "Les quatre couches du modèle TCP/IP et leur rôle dans la communication réseau.", ["Réseau", "Protocoles"]),
  "reseau_reseaux-principes-fondamentaux-reseau-collectif_2024-01_v1.pdf":
    ("Principes fondamentaux des réseaux", "Topologies, équipements, protocoles et notions de base de la mise en réseau.", ["Réseau"]),
  "reseau_routage-et-commutation-reseau-cisco-babbusteam_2026-04_v1.pdf":
    ("Routage et commutation", "Différence routeur/switch, tables de routage et commutation de niveau 2/3.", ["Réseau", "Cisco"]),
  "reseau_vlans-et-trunking-reseau-cisco-babbusteam_2026-04_v1.md":
    ("VLANs et trunking", "Segmentation logique d'un réseau en VLANs et transport multi-VLAN via le trunking 802.1Q.", ["Réseau", "Cisco"]),
  "reseau_wireshark-guide-pratique-reseau-outils-babbusteam_2026-04_v1.pdf":
    ("Wireshark — guide pratique", "Capturer et analyser le trafic réseau paquet par paquet avec Wireshark.", ["Réseau", "Outils"]),
  "secu_attaques-injection-sql-securite-owasp-babbusteam_2026-04_v1.md":
    ("Attaques par injection SQL", "Principe de l'injection SQL, exemples d'exploitation et défenses (requêtes paramétrées).", ["Sécurité", "OWASP", "SQL"]),
  "secu_authentification-jwt-securite-jwt-babbusteam_2026-04_v1.md":
    ("Authentification par JWT", "Structure d'un JSON Web Token, signature, expiration et bonnes pratiques d'usage.", ["Sécurité", "JWT"]),
  "secu_chiffrement-symetrique-asymetrique-securite-cryptographie-babbusteam_2026-04_v1.pdf":
    ("Chiffrement symétrique et asymétrique", "AES vs RSA : clés partagées contre paires de clés, et leurs usages combinés.", ["Sécurité", "Cryptographie"]),
  "secu_cryptographie-bases-securite-cryptographie-babbusteam_2026-04_v1.md":
    ("Bases de la cryptographie", "Confidentialité, intégrité, hachage, chiffrement et signatures numériques.", ["Sécurité", "Cryptographie"]),
  "secu_gestion-des-risques-securite-management-babbusteam_2026-04_v1.md":
    ("Gestion des risques en sécurité", "Identifier, évaluer et traiter les risques : méthode et matrice probabilité/impact.", ["Sécurité", "Management"]),
  "secu_hardening-linux-linux-securite-babbusteam_2026-04_v1.md":
    ("Hardening d'un système Linux", "Durcissement : comptes, SSH, services, pare-feu et journalisation.", ["Linux", "Sécurité"]),
  "secu_owasp-top10-2021-securite-owasp-babbusteam_2026-04_v1.pdf":
    ("OWASP Top 10 (2021)", "Les dix risques de sécurité applicative web les plus critiques selon l'OWASP.", ["Sécurité", "OWASP"]),
  "secu_pentest-methodologie-securite-pentest-babbusteam_2026-04_v1.pdf":
    ("Méthodologie de test d'intrusion", "Phases d'un pentest : reconnaissance, scan, exploitation, post-exploitation, rapport.", ["Sécurité", "Pentest"]),
  "secu_pki-et-certificats-ssl-securite-cryptographie-babbusteam_2026-04_v1.pdf":
    ("PKI et certificats SSL/TLS", "Autorités de certification, chaîne de confiance et fonctionnement des certificats.", ["Sécurité", "Cryptographie"]),
  "sys_representation-de-information-systeme-binaire-collectif_2024-01_v1.pdf":
    ("Représentation binaire de l'information", "Binaire, hexadécimal, codage des entiers et des caractères dans un ordinateur.", ["Système"]),
}

# ──────────────────────────────────────────────────────────────────────────────
# 2) NOUVELLES fiches multi-domaines (hors IT) — contenu rédigé, factuel.
#    Chaque entrée : (domain, slug, ext, titre, description, tags, corps)
# ──────────────────────────────────────────────────────────────────────────────
NEW = []

def add(domain, slug, ext, titre, description, tags, body):
    NEW.append({
        "domain": domain, "slug": slug, "ext": ext,
        "titre": titre, "description": description, "tags": tags,
        "body": textwrap.dedent(body).strip() + "\n",
    })

# ── HISTOIRE ──────────────────────────────────────────────────────────────────
add("histoire", "revolution-francaise", "md", "La Révolution française (1789-1799)",
    "Causes, grandes étapes et héritage de la Révolution française, de la prise de la Bastille au coup d'État de Bonaparte.",
    ["Histoire", "France"], """
    # La Révolution française (1789-1799)

    ## Contexte
    À la fin du XVIIIᵉ siècle, la France de l'Ancien Régime est marquée par une
    crise financière profonde, une société divisée en trois ordres (clergé,
    noblesse, tiers état) et l'influence des idées des Lumières.

    ## Étapes clés
    | Date | Événement |
    |------|-----------|
    | 5 mai 1789 | Réunion des États généraux |
    | 14 juillet 1789 | Prise de la Bastille |
    | 26 août 1789 | Déclaration des droits de l'homme et du citoyen |
    | 1792 | Proclamation de la Première République |
    | 1793-1794 | La Terreur (Robespierre) |
    | 1799 | Coup d'État du 18 brumaire (Napoléon Bonaparte) |

    ## Héritage
    Fin de la monarchie absolue, principes d'égalité devant la loi, souveraineté
    de la nation et droits fondamentaux qui inspireront de nombreuses
    démocraties modernes.
    """)

add("histoire", "seconde-guerre-mondiale", "md", "La Seconde Guerre mondiale",
    "Origines, principaux théâtres d'opérations et bilan du conflit le plus meurtrier de l'histoire (1939-1945).",
    ["Histoire", "XXe siècle"], """
    # La Seconde Guerre mondiale (1939-1945)

    Conflit mondial opposant les Alliés (Royaume-Uni, URSS, États-Unis, France
    libre…) aux forces de l'Axe (Allemagne nazie, Italie fasciste, Japon
    impérial).

    ## Repères
    - **1939** : invasion de la Pologne, déclenchement de la guerre en Europe.
    - **1941** : opération Barbarossa (URSS) et attaque de Pearl Harbor (entrée des États-Unis).
    - **1944** : débarquement de Normandie (6 juin).
    - **1945** : capitulation allemande (8 mai), bombes atomiques sur Hiroshima et Nagasaki, capitulation japonaise.

    ## Bilan
    Entre 50 et 70 millions de morts, la Shoah, et une recomposition géopolitique
    majeure : création de l'ONU, début de la Guerre froide.
    """)

add("histoire", "empire-romain", "txt", "L'Empire romain",
    "De la fondation de Rome à la chute de l'Empire d'Occident : institutions, expansion et héritage de la civilisation romaine.",
    ["Histoire", "Antiquité"], """
    L'EMPIRE ROMAIN

    Fondée selon la légende en 753 av. J.-C., Rome passe de la royauté à la
    République (509 av. J.-C.) puis à l'Empire (27 av. J.-C., avec Auguste).

    Apogée : sous Trajan (IIe siècle), l'Empire s'étend de la Bretagne à la
    Mésopotamie, autour de la Méditerranée (« Mare Nostrum »).

    Apports durables : le droit romain, la langue latine (racine des langues
    romanes), l'ingénierie (aqueducs, routes, béton), et l'organisation
    administrative.

    Déclin : crises du IIIe siècle, partition en Empire d'Orient et d'Occident
    (395). L'Empire d'Occident s'effondre en 476 ; l'Empire d'Orient (Byzance)
    perdure jusqu'en 1453.
    """)

# ── GEOGRAPHIE ────────────────────────────────────────────────────────────────
add("geo", "climats-du-monde", "md", "Les grands climats du monde",
    "Classification des zones climatiques (équatorial, désertique, tempéré, polaire) et facteurs qui les déterminent.",
    ["Géographie", "Climat"], """
    # Les grands climats du monde

    Le climat d'une région dépend de la **latitude**, de l'**altitude**, de la
    proximité de la mer et des courants océaniques.

    | Zone | Caractéristiques | Exemple |
    |------|------------------|---------|
    | Équatorial | Chaud et humide toute l'année | Bassin amazonien |
    | Tropical | Saison sèche / saison des pluies | Sahel |
    | Désertique | Très sec, forts écarts jour/nuit | Sahara |
    | Tempéré | Quatre saisons marquées | Europe de l'Ouest |
    | Polaire | Froid extrême, faible précipitation | Antarctique |

    Le réchauffement climatique modifie ces équilibres : déplacement des zones
    arides, fonte des glaces, événements extrêmes plus fréquents.
    """)

add("geo", "fleuves-et-montagnes", "txt", "Fleuves et montagnes du monde",
    "Les principaux fleuves et chaînes de montagnes de la planète et leur rôle géographique et humain.",
    ["Géographie"], """
    FLEUVES ET MONTAGNES DU MONDE

    Fleuves majeurs :
    - Nil (~6 650 km, Afrique) — longtemps considéré comme le plus long
    - Amazone (~6 400 km, Amérique du Sud) — le plus grand débit du monde
    - Yangtsé (~6 300 km, Chine)
    - Mississippi-Missouri (~6 275 km, Amérique du Nord)

    Chaînes de montagnes :
    - Himalaya — abrite l'Everest (8 849 m), plus haut sommet terrestre
    - Andes — plus longue chaîne continentale (~7 000 km)
    - Alpes — Europe, point culminant le Mont Blanc (4 805 m)

    Les fleuves ont façonné les civilisations (Égypte/Nil, Mésopotamie/Tigre et
    Euphrate) ; les montagnes influencent climats, frontières et biodiversité.
    """)

# ── BIOLOGIE ──────────────────────────────────────────────────────────────────
add("bio", "cellule-vivante", "md", "La cellule, unité du vivant",
    "Structure de la cellule, différences entre cellules procaryotes et eucaryotes, et rôle des principaux organites.",
    ["Biologie", "Cellule"], """
    # La cellule, unité du vivant

    Toute forme de vie est composée d'une ou plusieurs cellules. On distingue :

    - **Procaryotes** (bactéries) : sans noyau, ADN libre dans le cytoplasme.
    - **Eucaryotes** (animaux, végétaux, champignons) : noyau délimité par une membrane.

    ## Principaux organites (eucaryote)
    | Organite | Rôle |
    |----------|------|
    | Noyau | Contient l'ADN, centre de commande |
    | Mitochondrie | Production d'énergie (ATP) |
    | Ribosome | Synthèse des protéines |
    | Réticulum endoplasmique | Transport et maturation |
    | Chloroplaste (végétaux) | Photosynthèse |

    La membrane plasmique régule les échanges entre la cellule et son milieu.
    """)

add("bio", "adn-et-genetique", "md", "ADN et génétique",
    "Structure de l'ADN, gènes, réplication et transmission de l'information héréditaire.",
    ["Biologie", "Génétique"], """
    # ADN et génétique

    L'**ADN** (acide désoxyribonucléique) est une molécule en double hélice
    portant l'information génétique. Il est composé de quatre bases : adénine (A),
    thymine (T), cytosine (C) et guanine (G), appariées A-T et C-G.

    - Un **gène** est une séquence d'ADN codant (en général) une protéine.
    - L'ensemble de l'ADN d'un organisme forme son **génome**.
    - La **réplication** copie l'ADN avant chaque division cellulaire.
    - La **transcription** puis la **traduction** transforment le gène en protéine.

    Les mutations (modifications de séquence) sont la matière première de
    l'évolution et peuvent être neutres, bénéfiques ou pathogènes.
    """)

add("bio", "ecosystemes", "txt", "Les écosystèmes",
    "Notion d'écosystème, chaînes alimentaires, cycles de la matière et équilibre entre espèces et milieu.",
    ["Biologie", "Écologie"], """
    LES ÉCOSYSTÈMES

    Un écosystème = une communauté d'êtres vivants (biocénose) + leur milieu
    physique (biotope) + leurs interactions.

    Chaîne alimentaire :
    Producteurs (plantes) -> Consommateurs primaires (herbivores) ->
    Consommateurs secondaires (carnivores) -> Décomposeurs (champignons,
    bactéries) qui recyclent la matière.

    L'énergie circule (du soleil aux producteurs puis aux consommateurs) tandis
    que la matière est recyclée en boucle. La biodiversité renforce la
    résilience : un écosystème riche résiste mieux aux perturbations.
    """)

# ── CHIMIE ────────────────────────────────────────────────────────────────────
add("chimie", "tableau-periodique", "md", "Le tableau périodique des éléments",
    "Organisation du tableau de Mendeleïev, notions de période, groupe et propriétés chimiques associées.",
    ["Chimie", "Atomes"], """
    # Le tableau périodique des éléments

    Conçu par **Dmitri Mendeleïev** (1869), le tableau classe les éléments par
    numéro atomique croissant (nombre de protons).

    - Les **périodes** (lignes) correspondent au nombre de couches électroniques.
    - Les **groupes** (colonnes) regroupent des éléments aux propriétés similaires :
      alcalins (colonne 1), halogènes (colonne 17), gaz nobles (colonne 18).

    Les propriétés (réactivité, électronégativité) varient de façon régulière, ce
    qui permet de prévoir le comportement chimique d'un élément à partir de sa
    position.
    """)

add("chimie", "reactions-chimiques", "txt", "Les réactions chimiques",
    "Réactifs, produits, conservation de la matière et types de réactions (combustion, acide-base, oxydoréduction).",
    ["Chimie"], """
    LES RÉACTIONS CHIMIQUES

    Une réaction transforme des RÉACTIFS en PRODUITS. La masse totale est
    conservée (loi de Lavoisier : « Rien ne se perd, rien ne se crée »).

    Une équation doit être ÉQUILIBRÉE : autant d'atomes de chaque élément de
    chaque côté. Exemple, la combustion du méthane :
        CH4 + 2 O2 -> CO2 + 2 H2O

    Grands types :
    - Combustion (réaction avec le dioxygène, libère de l'énergie)
    - Acide-base (échange de protons H+)
    - Oxydoréduction (échange d'électrons)
    - Précipitation (formation d'un solide insoluble)
    """)

# ── PHYSIQUE ──────────────────────────────────────────────────────────────────
add("physique", "lois-de-newton", "md", "Les lois de Newton",
    "Les trois lois du mouvement de Newton, fondements de la mécanique classique.",
    ["Physique", "Mécanique"], """
    # Les trois lois de Newton

    1. **Principe d'inertie** : un corps reste au repos ou en mouvement rectiligne
       uniforme tant qu'aucune force résultante ne s'exerce sur lui.
    2. **Principe fondamental de la dynamique** : la force résultante égale la
       masse multipliée par l'accélération — **F = m·a**.
    3. **Action-réaction** : à toute action correspond une réaction égale et
       opposée.

    Ces lois décrivent le mouvement des objets à notre échelle et restent valables
    tant qu'on n'approche pas la vitesse de la lumière (où la relativité prend le
    relais).
    """)

add("physique", "energie-et-puissance", "txt", "Énergie et puissance",
    "Formes d'énergie, conservation, et distinction entre énergie (joule) et puissance (watt).",
    ["Physique", "Énergie"], """
    ÉNERGIE ET PUISSANCE

    L'énergie est la capacité à produire un travail. Elle se mesure en JOULES (J).
    Formes principales : cinétique (mouvement), potentielle (position),
    thermique, chimique, électrique, nucléaire.

    Principe de conservation : l'énergie ne se crée ni ne se détruit, elle se
    transforme d'une forme à une autre.

    La PUISSANCE est l'énergie transférée par unité de temps :
        P (watt) = E (joule) / t (seconde)
    Une ampoule de 10 W consomme 10 joules par seconde.
    """)

# ── MATHEMATIQUES ─────────────────────────────────────────────────────────────
add("maths", "theoreme-de-pythagore", "md", "Le théorème de Pythagore",
    "Énoncé, démonstration intuitive et applications du théorème de Pythagore dans le triangle rectangle.",
    ["Mathématiques", "Géométrie"], """
    # Le théorème de Pythagore

    Dans un **triangle rectangle**, le carré de l'hypoténuse est égal à la somme
    des carrés des deux autres côtés :

    $$ a^2 + b^2 = c^2 $$

    où *c* est l'hypoténuse (le côté opposé à l'angle droit).

    **Exemple** : un triangle de côtés 3 et 4 a une hypoténuse de 5
    (car 9 + 16 = 25).

    Applications : calcul de distances, construction (équerre 3-4-5), géométrie
    analytique et trigonométrie.
    """)

add("maths", "fonctions-derivees", "md", "Fonctions et dérivées",
    "Notion de fonction, de dérivée comme taux de variation instantané, et interprétation géométrique.",
    ["Mathématiques", "Analyse"], """
    # Fonctions et dérivées

    Une **fonction** associe à chaque valeur d'entrée *x* une unique valeur de
    sortie *f(x)*.

    La **dérivée** *f′(x)* mesure la vitesse de variation de la fonction en un
    point. Géométriquement, c'est la **pente de la tangente** à la courbe.

    Quelques dérivées usuelles :
    | f(x) | f′(x) |
    |------|-------|
    | xⁿ | n·xⁿ⁻¹ |
    | sin x | cos x |
    | eˣ | eˣ |
    | ln x | 1/x |

    La dérivée s'annule aux extrema (maximum/minimum) : outil clé en optimisation.
    """)

add("maths", "probabilites-bases", "txt", "Les bases des probabilités",
    "Univers, événements, probabilité d'un événement et notions d'indépendance.",
    ["Mathématiques", "Probabilités"], """
    LES BASES DES PROBABILITÉS

    La probabilité d'un événement mesure sa chance de se produire, entre 0
    (impossible) et 1 (certain).

    Cas d'équiprobabilité :
        P(A) = nombre de cas favorables / nombre de cas possibles
    Exemple : tirer un roi dans un jeu de 52 cartes = 4/52 = 1/13.

    Deux événements sont INDÉPENDANTS si l'un n'influence pas l'autre :
        P(A et B) = P(A) x P(B)

    L'espérance mathématique est la moyenne des résultats pondérée par leurs
    probabilités — fondamentale en statistique et en finance.
    """)

# ── ASTRONOMIE ────────────────────────────────────────────────────────────────
add("astro", "systeme-solaire", "md", "Le système solaire",
    "Composition du système solaire, les huit planètes et leurs caractéristiques principales.",
    ["Astronomie", "Espace"], """
    # Le système solaire

    Le système solaire est constitué du **Soleil** (99,8 % de la masse totale) et
    des objets qui gravitent autour : huit planètes, leurs lunes, astéroïdes et
    comètes.

    | Planète | Type | Particularité |
    |---------|------|---------------|
    | Mercure | Tellurique | La plus proche du Soleil |
    | Vénus | Tellurique | Effet de serre extrême |
    | Terre | Tellurique | Seule abritant la vie connue |
    | Mars | Tellurique | La planète rouge |
    | Jupiter | Gazeuse | La plus grande |
    | Saturne | Gazeuse | Anneaux spectaculaires |
    | Uranus | Glacée | Axe de rotation très incliné |
    | Neptune | Glacée | Vents les plus violents |

    Pluton est reclassée « planète naine » depuis 2006.
    """)

add("astro", "cycle-de-vie-etoiles", "txt", "Le cycle de vie des étoiles",
    "De la nébuleuse à la naine blanche ou au trou noir : les grandes étapes de l'évolution stellaire.",
    ["Astronomie"], """
    LE CYCLE DE VIE DES ÉTOILES

    1. Naissance : effondrement d'un nuage de gaz et de poussière (nébuleuse)
       qui s'échauffe jusqu'à déclencher la fusion nucléaire.
    2. Séquence principale : l'étoile fusionne l'hydrogène en hélium (le Soleil
       en est là, pour ~5 milliards d'années encore).
    3. Fin de vie selon la masse :
       - Petite/moyenne étoile -> géante rouge -> naine blanche
       - Étoile massive -> supernova -> étoile à neutrons ou TROU NOIR

    Les éléments lourds (carbone, fer, or) sont forgés dans les étoiles et
    dispersés par les supernovae : nous sommes « poussière d'étoiles ».
    """)

# ── DROIT ─────────────────────────────────────────────────────────────────────
add("droit", "organisation-justice-france", "md", "L'organisation de la justice en France",
    "Distinction entre justice civile, pénale et administrative, et hiérarchie des juridictions françaises.",
    ["Droit", "France"], """
    # L'organisation de la justice en France

    La justice française se divise en deux **ordres** :

    - **Ordre judiciaire** : litiges entre personnes (civil) et infractions (pénal).
      - Civil : tribunal judiciaire, cour d'appel, Cour de cassation.
      - Pénal : tribunal de police, correctionnel, cour d'assises.
    - **Ordre administratif** : litiges avec l'administration.
      - Tribunal administratif, cour administrative d'appel, Conseil d'État.

    Principes fondamentaux : présomption d'innocence, droit à un procès équitable,
    double degré de juridiction (appel) et indépendance des juges.
    """)

add("droit", "types-de-contrats", "txt", "Les grands types de contrats",
    "Définition d'un contrat, conditions de validité et principaux contrats du quotidien.",
    ["Droit"], """
    LES GRANDS TYPES DE CONTRATS

    Un contrat est un accord de volontés créant des obligations. Conditions de
    validité (Code civil) : consentement libre, capacité des parties, contenu
    licite et certain.

    Exemples courants :
    - Contrat de vente (transfert de propriété contre un prix)
    - Contrat de bail (location d'un logement)
    - Contrat de travail (CDI, CDD)
    - Contrat de prestation de service

    Force obligatoire : « le contrat tient lieu de loi » entre les parties. Sa
    rupture abusive peut engager la responsabilité et donner lieu à des dommages
    et intérêts.
    """)

# ── ECONOMIE / FINANCE ────────────────────────────────────────────────────────
add("eco", "offre-et-demande", "md", "L'offre et la demande",
    "Mécanisme de formation des prix sur un marché par la confrontation de l'offre et de la demande.",
    ["Économie", "Marché"], """
    # L'offre et la demande

    Sur un marché, le **prix** résulte de la rencontre entre :

    - la **demande** : quantité que les acheteurs souhaitent acquérir (diminue quand le prix monte) ;
    - l'**offre** : quantité que les vendeurs proposent (augmente quand le prix monte).

    Le **prix d'équilibre** est celui où offre et demande s'égalisent. Tout
    déséquilibre (pénurie ou surplus) pousse le prix à s'ajuster.

    Des facteurs externes (revenus, mode, coût des matières premières, taxes)
    déplacent les courbes et modifient l'équilibre.
    """)

add("eco", "inflation", "txt", "L'inflation",
    "Définition de l'inflation, ses causes principales et ses effets sur le pouvoir d'achat.",
    ["Économie", "Finance"], """
    L'INFLATION

    L'inflation est la hausse générale et durable des prix. Elle se mesure via
    l'indice des prix à la consommation (IPC).

    Causes principales :
    - Par la demande : la demande dépasse l'offre disponible
    - Par les coûts : hausse des salaires ou des matières premières
    - Monétaire : trop de monnaie en circulation

    Effets : baisse du pouvoir d'achat, érosion de l'épargne non rémunérée, mais
    allègement du poids des dettes. Les banques centrales (BCE, Fed) visent une
    inflation modérée (~2 %) en ajustant les taux d'intérêt.
    """)

add("eco", "epargne-et-interets", "md", "Épargne et intérêts composés",
    "Différence entre intérêts simples et composés, et puissance de la capitalisation dans le temps.",
    ["Finance", "Épargne"], """
    # Épargne et intérêts composés

    - **Intérêts simples** : calculés uniquement sur le capital initial.
    - **Intérêts composés** : calculés sur le capital **et** les intérêts déjà
      accumulés — l'argent « génère de l'argent ».

    Formule de la capitalisation :

    $$ V = C \\times (1 + t)^n $$

    où *C* est le capital, *t* le taux annuel et *n* le nombre d'années.

    **Exemple** : 1 000 € à 5 % deviennent ~1 629 € au bout de 10 ans. C'est
    « l'effet boule de neige » : plus l'horizon est long, plus l'écart se creuse.
    """)

# ── PHILOSOPHIE ───────────────────────────────────────────────────────────────
add("philo", "courants-philosophiques", "md", "Grands courants philosophiques",
    "Tour d'horizon des principaux courants de la philosophie occidentale et de leurs idées maîtresses.",
    ["Philosophie"], """
    # Grands courants philosophiques

    | Courant | Idée maîtresse | Figures |
    |---------|----------------|---------|
    | Rationalisme | La raison est la source de la connaissance | Descartes, Spinoza |
    | Empirisme | La connaissance vient de l'expérience | Locke, Hume |
    | Idéalisme | La réalité est d'abord constituée par l'esprit | Kant, Hegel |
    | Existentialisme | L'existence précède l'essence, l'homme est libre | Sartre, Camus |
    | Utilitarisme | Maximiser le bonheur du plus grand nombre | Bentham, Mill |

    La philosophie interroge ce qui semble évident : la vérité, la justice, la
    liberté, le bien — sans toujours apporter de réponse définitive.
    """)

add("philo", "argumentation-logique", "txt", "Argumentation et logique",
    "Notions de prémisse, conclusion, validité d'un raisonnement et principaux sophismes à éviter.",
    ["Philosophie", "Logique"], """
    ARGUMENTATION ET LOGIQUE

    Un argument relie des PRÉMISSES à une CONCLUSION. Un raisonnement est VALIDE
    si la conclusion découle nécessairement des prémisses.

    Syllogisme classique :
        Tous les hommes sont mortels (prémisse)
        Socrate est un homme (prémisse)
        Donc Socrate est mortel (conclusion)

    Sophismes fréquents à repérer :
    - Homme de paille (déformer la thèse adverse)
    - Pente glissante (enchaîner des conséquences exagérées)
    - Ad hominem (attaquer la personne plutôt que l'argument)
    - Faux dilemme (réduire à deux options seulement)
    """)

# ── LANGUES ───────────────────────────────────────────────────────────────────
add("langues", "anglais-temps-essentiels", "md", "Anglais : les temps essentiels",
    "Présent simple, présent continu, prétérit et present perfect — usages et pièges pour francophones.",
    ["Langues", "Anglais"], """
    # Anglais : les temps essentiels

    | Temps | Usage | Exemple |
    |-------|-------|---------|
    | Present simple | Habitudes, vérités générales | *I work every day* |
    | Present continuous | Action en cours | *I am working now* |
    | Past simple (prétérit) | Action passée datée | *I worked yesterday* |
    | Present perfect | Lien passé-présent, bilan | *I have worked here for 3 years* |

    **Piège classique** : le français utilise le passé composé là où l'anglais
    distingue prétérit (action terminée et datée) et present perfect (sans date,
    avec conséquence présente).
    """)

add("langues", "espagnol-bases", "txt", "Espagnol : les bases",
    "Salutations, conjugaison du présent et particularité du genre des noms en espagnol.",
    ["Langues", "Espagnol"], """
    ESPAGNOL : LES BASES

    Salutations : Hola (bonjour), Buenos días (bonjour le matin), Gracias
    (merci), Por favor (s'il vous plaît), Adiós (au revoir).

    Présent des verbes réguliers en -AR (hablar, parler) :
        yo hablo, tú hablas, él/ella habla,
        nosotros hablamos, vosotros habláis, ellos hablan

    Le genre : tous les noms sont masculins ou féminins. Souvent -o = masculin
    (el libro), -a = féminin (la mesa), mais il existe des exceptions (el día,
    la mano). L'article et l'adjectif s'accordent en genre et en nombre.
    """)

# ── LITTERATURE ───────────────────────────────────────────────────────────────
add("litterature", "genres-litteraires", "md", "Les genres littéraires",
    "Distinction entre les grands genres (roman, poésie, théâtre, essai) et leurs caractéristiques.",
    ["Littérature"], """
    # Les genres littéraires

    - **Le roman** : récit en prose, souvent long, avec personnages et intrigue
      (réaliste, fantastique, policier, science-fiction…).
    - **La poésie** : travail sur le rythme, les sonorités et les images ; en
      vers ou en prose.
    - **Le théâtre** : texte destiné à être joué (dialogues, didascalies) ;
      tragédie, comédie, drame.
    - **L'essai** : réflexion argumentée de l'auteur sur un sujet.

    Les registres (comique, tragique, lyrique, épique, pathétique) traversent les
    genres et orientent l'effet recherché sur le lecteur.
    """)

# ── CUISINE ───────────────────────────────────────────────────────────────────
add("cuisine", "techniques-de-base", "md", "Techniques de cuisine de base",
    "Les modes de cuisson fondamentaux et quelques gestes techniques essentiels en cuisine.",
    ["Cuisine", "Gastronomie"], """
    # Techniques de cuisine de base

    ## Modes de cuisson
    | Technique | Principe | Exemple |
    |-----------|----------|---------|
    | Sauter | Cuisson rapide à feu vif, matière grasse | Légumes au wok |
    | Mijoter | Cuisson lente à feu doux | Bœuf bourguignon |
    | Rôtir | Chaleur sèche du four | Poulet rôti |
    | Pocher | Dans un liquide frémissant | Œuf poché |
    | Braiser | Saisir puis cuire couvert avec un liquide | Endives braisées |

    ## Gestes clés
    Émincer, ciseler, déglacer (dissoudre les sucs avec un liquide), monter une
    sauce, réaliser un roux (beurre + farine) pour lier.
    """)

add("cuisine", "equilibre-alimentaire", "txt", "L'équilibre alimentaire",
    "Les grandes familles de nutriments et principes d'une alimentation équilibrée.",
    ["Cuisine", "Nutrition"], """
    L'ÉQUILIBRE ALIMENTAIRE

    Trois macronutriments fournissent l'énergie :
    - Glucides (féculents, fruits) : carburant principal
    - Protéines (viande, poisson, légumineuses, œufs) : construction des tissus
    - Lipides (huiles, oléagineux) : réserves et membranes cellulaires

    Micronutriments : vitamines et minéraux, en petites quantités mais
    indispensables.

    Principes : varier les aliments, privilégier les produits bruts et de saison,
    limiter sucres ajoutés et ultra-transformés, s'hydrater (~1,5 L d'eau/jour).
    """)

# ── MUSIQUE ───────────────────────────────────────────────────────────────────
add("musique", "theorie-musicale", "md", "Bases de la théorie musicale",
    "Notes, gammes, rythme et accords : les fondations pour lire et comprendre la musique.",
    ["Musique", "Théorie"], """
    # Bases de la théorie musicale

    - **Les notes** : do, ré, mi, fa, sol, la, si (cycle de 12 demi-tons avec les
      dièses/bémols).
    - **La gamme** : suite ordonnée de notes. La gamme majeure suit le schéma
      ton-ton-demiton-ton-ton-ton-demiton.
    - **Le rythme** : organisation des durées (rondes, blanches, noires, croches)
      dans une mesure.
    - **Les accords** : plusieurs notes jouées ensemble. L'accord parfait majeur
      = fondamentale + tierce majeure + quinte.

    La tonalité donne une « couleur » au morceau : le majeur sonne souvent gai,
    le mineur plus mélancolique.
    """)

# ── SANTE ─────────────────────────────────────────────────────────────────────
add("sante", "systeme-immunitaire", "md", "Le système immunitaire",
    "Rôle du système immunitaire, immunité innée et adaptative, et principe de la vaccination.",
    ["Santé", "Biologie"], """
    # Le système immunitaire

    Le système immunitaire défend l'organisme contre les agents pathogènes
    (virus, bactéries, parasites).

    - **Immunité innée** : première ligne, rapide et non spécifique (peau,
      inflammation, globules blancs comme les macrophages).
    - **Immunité adaptative** : spécifique et dotée de mémoire (lymphocytes B
      produisant des anticorps, lymphocytes T).

    La **vaccination** entraîne le système immunitaire en lui présentant une
    version inoffensive de l'agent, créant une mémoire qui protège lors d'une
    future infection.
    """)

add("sante", "sommeil", "txt", "Le sommeil et ses cycles",
    "Phases du sommeil, rôle réparateur et conseils pour une bonne hygiène de sommeil.",
    ["Santé"], """
    LE SOMMEIL ET SES CYCLES

    Une nuit se compose de 4 à 6 cycles d'environ 90 minutes, chacun enchaînant :
    - Sommeil léger
    - Sommeil profond (récupération physique, consolidation)
    - Sommeil paradoxal (rêves, mémoire et apprentissage)

    Rôles : récupération, consolidation de la mémoire, régulation de l'humeur et
    de l'immunité.

    Hygiène de sommeil : horaires réguliers, limiter les écrans le soir (lumière
    bleue), éviter caféine et repas lourds avant le coucher, chambre fraîche et
    sombre.
    """)

# ── ECOLOGIE / ENVIRONNEMENT ──────────────────────────────────────────────────
add("environnement", "effet-de-serre", "md", "L'effet de serre et le climat",
    "Mécanisme de l'effet de serre, gaz responsables et lien avec le réchauffement climatique.",
    ["Environnement", "Climat"], """
    # L'effet de serre et le climat

    L'effet de serre est un phénomène **naturel** : certains gaz de l'atmosphère
    retiennent une partie de la chaleur renvoyée par la Terre, maintenant une
    température habitable (~15 °C de moyenne, contre -18 °C sans lui).

    Le problème est son **renforcement** par les activités humaines, qui
    augmentent la concentration de gaz à effet de serre :
    - Dioxyde de carbone (CO₂) — énergies fossiles
    - Méthane (CH₄) — élevage, décharges
    - Protoxyde d'azote (N₂O) — agriculture

    Conséquence : réchauffement global, fonte des glaces, montée des océans et
    multiplication des événements climatiques extrêmes.
    """)

add("environnement", "cycle-de-leau", "txt", "Le cycle de l'eau",
    "Les étapes du cycle de l'eau et son rôle dans la régulation du climat et la vie.",
    ["Environnement"], """
    LE CYCLE DE L'EAU

    L'eau circule en permanence entre les océans, l'atmosphère et les continents :

    1. ÉVAPORATION : l'eau des océans et des sols se transforme en vapeur sous
       l'effet du soleil.
    2. CONDENSATION : la vapeur forme les nuages en altitude.
    3. PRÉCIPITATIONS : pluie, neige ou grêle retombent au sol.
    4. RUISSELLEMENT ET INFILTRATION : l'eau rejoint rivières, nappes et océans.

    Ce cycle distribue l'eau douce, régule la température terrestre et conditionne
    tous les écosystèmes. Moins de 3 % de l'eau de la planète est douce.
    """)

# ── PSYCHOLOGIE ───────────────────────────────────────────────────────────────
add("psycho", "biais-cognitifs", "md", "Les biais cognitifs",
    "Définition des biais cognitifs et présentation des plus courants qui faussent notre jugement.",
    ["Psychologie"], """
    # Les biais cognitifs

    Un **biais cognitif** est une déviation systématique du raisonnement, un
    raccourci mental qui peut conduire à des erreurs de jugement.

    | Biais | Description |
    |-------|-------------|
    | Confirmation | Privilégier les infos qui confirment nos croyances |
    | Ancrage | Se fier excessivement à la première information reçue |
    | Disponibilité | Surestimer ce qui vient facilement à l'esprit |
    | Effet de halo | Une qualité positive en fait supposer d'autres |
    | Effet Dunning-Kruger | Les moins compétents surestiment leurs capacités |

    Connaître ces biais aide à prendre du recul et à décider de façon plus
    rationnelle.
    """)

# ── ART ───────────────────────────────────────────────────────────────────────
add("art", "mouvements-artistiques", "md", "Grands mouvements artistiques",
    "Repères chronologiques des principaux mouvements de l'histoire de l'art occidental.",
    ["Art", "Histoire de l'art"], """
    # Grands mouvements artistiques

    | Mouvement | Période | Caractéristiques |
    |-----------|---------|------------------|
    | Renaissance | XVe-XVIe s. | Perspective, retour à l'Antiquité (De Vinci) |
    | Baroque | XVIIe s. | Mouvement, contrastes, théâtralité (Caravage) |
    | Impressionnisme | fin XIXe s. | Lumière, touches rapides (Monet) |
    | Cubisme | début XXe s. | Décomposition géométrique (Picasso) |
    | Surréalisme | XXe s. | Rêve, inconscient (Dalí, Magritte) |

    Chaque mouvement réagit souvent au précédent, reflétant les évolutions
    techniques, sociales et philosophiques de son époque.
    """)

# ──────────────────────────────────────────────────────────────────────────────
# 3) Écriture des fichiers + génération du seed.json
# ──────────────────────────────────────────────────────────────────────────────
def main():
    os.makedirs(UPLOADS, exist_ok=True)
    files = []

    # Fiches existantes (métadonnées propres)
    for filename, (titre, description, tags) in EXISTING.items():
        if not os.path.exists(os.path.join(UPLOADS, filename)):
            print(f"[warn] fichier existant introuvable, ignoré : {filename}")
            continue
        files.append({"filename": filename, "titre": titre,
                      "description": description, "tags": tags})

    # Nouvelles fiches : écrit le fichier + entrée seed
    written = 0
    for f in NEW:
        filename = f"{f['domain']}_{f['slug']}-babbusteam_2026-06_v1.{f['ext']}"
        path = os.path.join(UPLOADS, filename)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(f["body"])
        written += 1
        files.append({"filename": filename, "titre": f["titre"],
                      "description": f["description"], "tags": f["tags"]})

    files.sort(key=lambda x: x["filename"])
    out = {
        "version": 2,
        "defaults": {"description": "Fiche de la base communautaire BABUS"},
        "files": files,
    }
    with open(os.path.join(UPLOADS, "seed.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=2)
        fh.write("\n")

    print(f"[ok] {written} nouvelles fiches écrites, {len(files)} entrées dans seed.json")


if __name__ == "__main__":
    main()
