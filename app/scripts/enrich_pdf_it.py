#!/usr/bin/env python3
"""Régénère les 16 PDF IT (_2026-04, stubs fins) avec un contenu bien plus fourni.
doc_rgpd_* (1603 mots, vrai support) est laissé intact.
Réutilise render_pdf (reflow propre). Pas de tableau/callout/mermaid en PDF.
On retire le H1 de tête (render_pdf imprime déjà le titre)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_content_extra import render_pdf  # noqa: E402

UP = Path(__file__).resolve().parent.parent / "demo-content"
# clé = sous-chaîne unique du nom de fichier
PDFS = {}
def add(key, titre, body): PDFS[key] = (titre, body.strip())

add("arbres-et-graphes", "Arbres et graphes", """
Les arbres et les graphes sont des structures de données non linéaires qui modélisent des relations entre éléments. Ils sont omniprésents : systèmes de fichiers, réseaux, moteurs de recherche, intelligence artificielle.

## Le graphe

Un graphe est un ensemble de sommets (nœuds) reliés par des arêtes. Il peut être orienté (les arêtes ont un sens, comme un sens unique) ou non orienté, pondéré (arêtes avec un coût, comme une distance) ou non.

- Représentations : matrice d'adjacence (tableau 2D, rapide mais lourde) ou liste d'adjacence (économe en mémoire pour les graphes peu denses).
- Exemples : un réseau routier (sommets = villes, arêtes = routes), un réseau social (sommets = personnes).

## L'arbre, un graphe particulier

Un arbre est un graphe connexe sans cycle. Il a une racine, des nœuds internes et des feuilles. Chaque nœud (sauf la racine) a un unique parent. L'arbre binaire (au plus deux enfants par nœud) est le plus courant.

- Arbre binaire de recherche : à gauche les valeurs plus petites, à droite les plus grandes, ce qui permet une recherche en O(log n) si l'arbre est équilibré.

## Les parcours

- En largeur (BFS) : on explore niveau par niveau, à l'aide d'une file. Idéal pour le plus court chemin en nombre d'arêtes.
- En profondeur (DFS) : on s'enfonce le plus loin possible avant de revenir, à l'aide d'une pile (ou de la récursivité).

## Algorithmes clés

- Dijkstra : plus court chemin dans un graphe pondéré à poids positifs.
- Détection de cycle, tri topologique pour ordonnancer des tâches dépendantes.

## Piège courant

Un arbre non équilibré dégénère en liste chaînée : la recherche retombe alors à O(n). D'où les arbres auto-équilibrés (AVL, rouge-noir).

## À retenir

Graphe = sommets + arêtes, le modèle universel des relations. Arbre = graphe connexe sans cycle, hiérarchique. BFS (file) et DFS (pile) sont les deux parcours fondamentaux.
""")

add("python-bases-syntaxe", "Python : bases de la syntaxe", """
Python est un langage interprété, lisible et polyvalent, très utilisé en data, web, scripting et automatisation. Sa philosophie : un code clair, proche du pseudo-code, où l'indentation structure le programme.

## Variables et types

Pas de déclaration de type : Python est à typage dynamique. Les types de base : int, float, str (chaînes), bool, et les conteneurs list, tuple, dict, set.

- Liste : ordonnée et modifiable, entre crochets.
- Tuple : ordonné mais immuable, entre parenthèses.
- Dictionnaire : paires clé-valeur, entre accolades.

## L'indentation, pas les accolades

En Python, les blocs sont définis par l'indentation (4 espaces par convention), pas par des accolades. Un décalage incorrect provoque une erreur. C'est la marque visuelle du langage.

## Structures de contrôle

- Conditions : if / elif / else.
- Boucles : for (itère sur une séquence) et while (tant qu'une condition est vraie).
- Compréhensions de liste : [x*2 for x in liste if x > 0], concises et idiomatiques.

## Fonctions

On définit une fonction avec def, on retourne avec return. Les arguments peuvent avoir des valeurs par défaut. Les fonctions sont des objets de première classe (passables en argument).

## Bonnes pratiques

- Nommer en snake_case, suivre le guide de style PEP 8.
- Utiliser des environnements virtuels (venv, ou uv) pour isoler les dépendances.
- Gérer les erreurs avec try / except plutôt que de les ignorer.

## Piège courant

L'égalité (==) compare les valeurs, l'identité (is) compare les objets en mémoire. Et attention aux arguments par défaut mutables (une liste vide par défaut est partagée entre appels).

## À retenir

Python mise sur la lisibilité : indentation significative, typage dynamique, conteneurs puissants. Maîtriser listes, dictionnaires, boucles et fonctions couvre l'essentiel du quotidien.
""")

add("structures-donnees-listes", "Les listes et structures de données", """
Une structure de données organise l'information en mémoire pour la manipuler efficacement. Le choix de la bonne structure conditionne la performance d'un programme.

## La liste

Collection ordonnée d'éléments accessibles par leur indice (position). Selon l'implémentation :

- Tableau dynamique (list Python, ArrayList) : accès direct par indice en O(1), mais insertion au milieu coûteuse (décalage).
- Liste chaînée : chaque élément pointe vers le suivant. Insertion/suppression rapides, mais accès par indice en O(n).

## Choisir selon l'usage

- Beaucoup d'accès aléatoires par position : tableau.
- Beaucoup d'insertions/suppressions en tête ou milieu : liste chaînée.

## Autres structures courantes

- Pile (LIFO) et file (FIFO) : ajout/retrait à une extrémité.
- Dictionnaire / table de hachage : accès par clé en O(1) en moyenne, idéal pour les recherches.
- Ensemble (set) : collection sans doublons, test d'appartenance rapide.

## Opérations et coûts

Toujours raisonner en complexité : parcourir une liste est O(n), chercher dans un dictionnaire est O(1) en moyenne. Choisir la structure, c'est choisir les coûts qu'on accepte.

## Piège courant

Utiliser une liste pour des tests d'appartenance fréquents (x in liste) est lent en O(n) : un set ou un dictionnaire est bien plus adapté. Beaucoup de lenteurs viennent d'une structure mal choisie.

## À retenir

Il n'y a pas de structure universelle : tableau pour l'accès indexé, liste chaînée pour les insertions, dictionnaire pour la recherche par clé, pile/file pour les flux ordonnés. Le bon choix se lit en complexité.
""")

add("tri-et-recherche", "Algorithmes de tri et de recherche", """
Trier et rechercher sont deux opérations fondamentales en informatique. Bien les comprendre, c'est saisir les compromis entre simplicité, vitesse et mémoire.

## La recherche

- Recherche séquentielle : on parcourt élément par élément, en O(n). Fonctionne sur des données non triées.
- Recherche dichotomique (binaire) : sur un tableau trié, on coupe l'intervalle en deux à chaque étape, en O(log n). Très rapide, mais exige des données triées au préalable.

## Les tris simples

- Tri à bulles, tri par insertion, tri par sélection : faciles à comprendre, mais en O(n²). Acceptables seulement sur de petits jeux de données.
- Le tri par insertion reste efficace sur des données presque triées.

## Les tris efficaces

- Tri fusion (merge sort) : diviser pour régner, O(n log n) garanti, stable, mais consomme de la mémoire.
- Tri rapide (quicksort) : O(n log n) en moyenne, très rapide en pratique, mais O(n²) au pire cas (pivot mal choisi).
- Tri par tas (heapsort) : O(n log n) sans mémoire supplémentaire.

## La barrière n log n

Aucun tri par comparaison ne peut faire mieux que O(n log n) dans le cas général : c'est une limite théorique prouvée. On ne la dépasse qu'avec des tris non comparatifs (tri par dénombrement) sous conditions.

## Piège courant

Le quicksort est souvent le plus rapide en pratique, mais son pire cas est dangereux : on le mitige par un pivot aléatoire ou médian. Et la recherche binaire ne marche que sur du trié.

## À retenir

Recherche : séquentielle O(n) ou binaire O(log n) sur du trié. Tris : simples O(n²) pour les petits cas, fusion/rapide/tas en O(n log n) pour le reste. La limite des tris par comparaison est n log n.
""")

add("ci-cd-pipeline", "CI/CD : intégration et déploiement continus", """
La CI/CD automatise la chaîne qui mène du code écrit par un développeur jusqu'à sa mise en production. Objectif : livrer vite, souvent et sans erreur humaine.

## Intégration continue (CI)

Chaque modification poussée déclenche automatiquement la construction du projet et l'exécution des tests. On détecte les régressions tôt, quand elles sont faciles à corriger.

- Étapes typiques : récupérer le code, installer les dépendances, compiler, lancer les tests, analyser la qualité (lint, couverture).

## Déploiement continu (CD)

Si la CI passe, le code est automatiquement préparé puis déployé, vers un environnement de test (livraison continue) ou directement en production (déploiement continu).

## Le pipeline

Un pipeline est une suite d'étapes ordonnées, définies dans un fichier de configuration versionné avec le code (par exemple un workflow GitHub Actions). Chaque étape peut bloquer la suivante en cas d'échec.

- Déclencheurs : un push, une pull request, un tag de version, ou un planning.
- Bonnes pratiques : pipelines rapides (feedback en minutes), reproductibles, et tests fiables (pas de tests aléatoires).

## Avantages

- Moins d'erreurs manuelles, déploiements répétables.
- Retours rapides aux développeurs.
- Confiance : on peut livrer plusieurs fois par jour.

## Piège courant

Une suite de tests lente ou instable tue la CI : les équipes finissent par l'ignorer ou la contourner. La rapidité et la fiabilité des tests sont vitales.

## À retenir

CI = construire et tester automatiquement à chaque changement. CD = déployer automatiquement ce qui a passé les tests. Le pipeline, versionné avec le code, orchestre le tout pour livrer vite et sûrement.
""")

add("docker-compose", "Docker Compose", """
Docker Compose permet de définir et lancer une application multi-conteneurs avec un seul fichier de configuration et une seule commande. Indispensable dès qu'une appli a plusieurs services (web, base de données, cache).

## Le fichier compose

Un fichier YAML (compose.yaml) décrit les services, les réseaux et les volumes. Chaque service précise son image (ou son build), ses ports, ses variables d'environnement et ses dépendances.

- docker compose up démarre toute la stack ; docker compose down l'arrête et nettoie.
- Les services se parlent par leur nom de service, qui sert de nom d'hôte sur le réseau interne.

## Les concepts clés

- Services : chaque conteneur de l'application (par exemple backend, db, frontend).
- Volumes : stockage persistant qui survit aux redémarrages (données de base de données).
- Réseaux : Compose crée un réseau dédié où les services communiquent en isolement.

## Avantages

- Reproductibilité : la même commande monte un environnement identique partout.
- Onboarding rapide : un nouveau développeur lance toute l'appli en une commande.
- Séparation claire des composants.

## Bonnes pratiques

- Externaliser les secrets et la configuration via des variables d'environnement, jamais en dur.
- Utiliser des profils pour activer certains services à la demande seulement.
- Épingler les versions d'images pour la reproductibilité.

## Piège courant

depends_on garantit l'ordre de démarrage, pas que le service dépendant soit réellement prêt (une base peut être lancée mais pas encore à l'écoute). Prévoir des healthchecks ou des reconnexions.

## À retenir

Docker Compose décrit une stack multi-conteneurs dans un YAML versionné et la lance en une commande. Services nommés, volumes pour la persistance, réseau isolé : la base d'un environnement de dev reproductible.
""")

add("infrastructure-as-code", "Infrastructure as Code (Terraform)", """
L'Infrastructure as Code (IaC) consiste à décrire et gérer son infrastructure (serveurs, réseaux, bases) sous forme de code versionné, plutôt que par des clics manuels. Terraform en est un outil de référence.

## Le principe déclaratif

On décrit l'état souhaité de l'infrastructure ; l'outil calcule et applique les changements nécessaires pour y parvenir. On ne dit pas comment faire, mais quoi obtenir.

- terraform plan montre les changements prévus avant de les appliquer.
- terraform apply réalise effectivement les modifications.

## Notions clés

- Providers : plugins qui parlent aux fournisseurs (cloud, DNS, etc.).
- Ressources : les briques décrites (une machine, un réseau, un bucket).
- State : fichier qui mémorise l'état réel géré par Terraform, pour calculer les écarts.
- Variables et modules : pour paramétrer et réutiliser le code.

## Avantages

- Reproductibilité : recréer un environnement identique à l'identique.
- Traçabilité : l'historique Git documente chaque changement d'infra.
- Revue et collaboration : les modifications passent en pull request.

## Bonnes pratiques

- Stocker le state à distance et le verrouiller pour éviter les conflits d'équipe.
- Ne jamais éditer l'infra à la main en parallèle (dérive de configuration).
- Découper en modules réutilisables.

## Piège courant

Le fichier state contient souvent des données sensibles et fait foi : le perdre ou le corrompre est grave. Le sécuriser (backend distant chiffré) et ne jamais le committer en clair.

## À retenir

L'IaC transforme l'infrastructure en code versionné, reproductible et revu. Terraform applique un modèle déclaratif : on décrit l'état cible, plan montre les écarts, apply les réalise. Le state est le cœur à protéger.
""")

add("linux-bash-scripting", "Scripting Bash sous Linux", """
Le scripting Bash automatise des tâches répétitives sous Linux : sauvegardes, déploiements, traitements de fichiers. C'est l'outil quotidien de l'administrateur système.

## Anatomie d'un script

Un script commence par un shebang (#!/bin/bash) qui désigne l'interpréteur, puis enchaîne des commandes. On le rend exécutable avec chmod +x, puis on le lance.

- Variables : nom=valeur (sans espace), utilisées avec $nom.
- Arguments : $1, $2 pour les paramètres, $@ pour tous, $0 pour le nom du script.

## Structures de contrôle

- Conditions : if [ condition ]; then ... fi, avec des tests sur fichiers (-f, -d) ou valeurs.
- Boucles : for, while, et case pour les choix multiples.
- Code de retour : chaque commande renvoie 0 si succès, autre chose sinon ($?).

## Enchaîner les commandes

- Les pipes (|) connectent la sortie d'une commande à l'entrée d'une autre.
- && exécute la suite seulement si la précédente réussit ; || en cas d'échec.
- La redirection (>, >>, 2>) gère les flux de sortie et d'erreur.

## Bonnes pratiques

- set -euo pipefail en tête : arrêter au premier échec, sur variable non définie, et propager les erreurs dans les pipes.
- Toujours guillemeter les variables ("$var") pour éviter les surprises avec les espaces.
- Vérifier les entrées et les codes de retour.

## Piège courant

Oublier les guillemets autour d'une variable contenant des espaces casse le script (un chemin "/mon dossier" devient deux arguments). Et rm -rf sur une variable vide peut être catastrophique.

## À retenir

Bash automatise l'administration : shebang, variables, conditions, boucles, pipes et redirections. La robustesse passe par set -euo pipefail et le guillemetage systématique des variables.
""")

add("firewall-et-filtrage", "Firewall et filtrage réseau", """
Un firewall (pare-feu) contrôle le trafic réseau entrant et sortant selon des règles, pour protéger un système ou un réseau des accès non autorisés. C'est la première ligne de défense périmétrique.

## Le principe du filtrage

Le firewall examine chaque paquet et décide : autoriser, bloquer ou rejeter. Les règles s'appuient sur des critères : adresses IP source/destination, ports, protocole (TCP/UDP), et parfois l'état de la connexion.

## Stateless vs stateful

- Filtrage sans état (stateless) : chaque paquet est jugé isolément, sans mémoire. Simple mais limité.
- Filtrage à états (stateful) : le firewall suit l'état des connexions et autorise automatiquement les réponses à un trafic légitime sortant. Standard aujourd'hui.

## La politique par défaut

Principe de sécurité fondamental : tout interdire par défaut, puis n'autoriser explicitement que le nécessaire (liste blanche). L'inverse (tout autoriser sauf exceptions) laisse trop de portes ouvertes.

## Types de firewalls

- De réseau : filtre entre segments (par exemple OPNsense, pfSense).
- Applicatif (WAF) : analyse le trafic HTTP pour bloquer les attaques web.
- Personnel : sur un poste individuel.

## Bonnes pratiques

- Segmenter le réseau (DMZ pour les services exposés).
- Journaliser les paquets bloqués pour détecter les tentatives.
- Réviser régulièrement les règles, supprimer celles devenues inutiles.

## Piège courant

Un firewall ne protège pas du trafic chiffré malveillant ni des menaces internes : il filtre le périmètre, il ne remplace pas l'antivirus, le durcissement des hôtes ni la surveillance.

## À retenir

Le firewall filtre selon des règles, idéalement à états, avec une politique par défaut de tout bloquer sauf l'autorisé. Il sécurise le périmètre mais s'inscrit dans une défense en profondeur, pas seul.
""")

add("ipv6-migration", "IPv6 et migration", """
IPv6 est la nouvelle version du protocole IP, conçue pour remplacer IPv4 dont les adresses sont épuisées. Elle apporte un espace d'adressage gigantesque et des améliorations structurelles.

## Pourquoi IPv6

IPv4 code les adresses sur 32 bits, soit environ 4 milliards d'adresses, désormais saturées. IPv6 utilise 128 bits, soit un nombre quasi inépuisable (340 sextillions). Plus besoin de bricolages pour économiser les adresses.

## Format des adresses

Une adresse IPv6 s'écrit en 8 groupes hexadécimaux séparés par des deux-points, par exemple 2001:0db8:0000:0000:0000:0000:0000:0001. On simplifie en supprimant les zéros de tête et en compactant une suite de groupes nuls par "::" (une seule fois).

## Apports clés

- Plus de NAT obligatoire : chaque appareil peut avoir une adresse publique.
- Autoconfiguration (SLAAC) : un hôte peut se configurer sans serveur DHCP.
- En-tête simplifié, meilleure gestion du multicast, IPsec intégré dans la conception.

## La migration

La transition se fait progressivement, IPv4 et IPv6 coexistant :

- Double pile (dual stack) : les équipements parlent les deux protocoles en parallèle. Approche la plus répandue.
- Tunnels : encapsuler IPv6 dans IPv4 pour traverser des réseaux anciens.
- Traduction (NAT64) : faire dialoguer un réseau IPv6 avec des services IPv4.

## Piège courant

On ne "remplace" pas IPv4 du jour au lendemain : la double pile impose de sécuriser et configurer les deux protocoles. Oublier le firewall IPv6 alors qu'on protège IPv4 est une faille classique.

## À retenir

IPv6 résout la pénurie d'adresses avec 128 bits, simplifie l'autoconfiguration et abandonne le NAT obligatoire. La migration se fait surtout en double pile, en n'oubliant pas de sécuriser aussi IPv6.
""")

add("routage-et-commutation", "Routage et commutation", """
Routage et commutation sont les deux fonctions qui acheminent les données dans les réseaux. La commutation opère au sein d'un réseau local, le routage entre réseaux différents.

## La commutation (niveau 2)

Le switch travaille avec les adresses MAC. Il apprend quelle machine est sur quel port et n'envoie chaque trame qu'au bon destinataire, contrairement au hub qui diffusait partout. Il segmente les domaines de collision.

- Table d'adresses MAC : associe chaque MAC à un port.
- VLANs : segmentation logique d'un même switch en réseaux isolés.

## Le routage (niveau 3)

Le routeur travaille avec les adresses IP. Il interconnecte des réseaux différents et choisit le meilleur chemin pour acheminer un paquet vers sa destination, de proche en proche.

- Table de routage : indique par quelle interface joindre quel réseau.
- Passerelle par défaut : la route empruntée quand aucune autre ne correspond.

## Routage statique vs dynamique

- Statique : routes configurées à la main. Simple, adapté aux petits réseaux stables.
- Dynamique : les routeurs échangent leurs informations via des protocoles (OSPF, BGP) et s'adaptent automatiquement aux pannes et aux changements.

## Bonnes pratiques

- Segmenter avec des VLANs et router entre eux de façon contrôlée.
- Documenter le plan d'adressage et les routes.
- Sécuriser les protocoles de routage (authentification).

## Piège courant

Confondre les niveaux : un switch ne route pas entre réseaux IP différents (sauf switch de niveau 3), et un routeur ne sert pas à connecter des machines du même sous-réseau. Chaque équipement a son rôle.

## À retenir

Commutation = niveau 2, adresses MAC, au sein d'un réseau local (switch). Routage = niveau 3, adresses IP, entre réseaux (routeur). Le routage peut être statique (manuel) ou dynamique (protocoles auto-adaptatifs).
""")

add("wireshark", "Wireshark : analyse réseau", """
Wireshark est un analyseur de paquets (sniffer) qui capture et décode le trafic réseau en détail. C'est l'outil de référence pour diagnostiquer des problèmes réseau, apprendre les protocoles ou enquêter sur un incident.

## Ce qu'il fait

Wireshark intercepte les trames qui circulent sur une interface et les présente paquet par paquet, en décodant chaque couche (Ethernet, IP, TCP, HTTP...). On voit le contenu réel des échanges.

## Capturer et filtrer

- Filtres de capture : limitent ce qui est enregistré dès le départ (utile pour les gros volumes).
- Filtres d'affichage : trient ce qui est montré après coup, par exemple ip.addr == 192.168.1.10 ou http ou tcp.port == 443. C'est là que réside la puissance de l'outil.

## Cas d'usage typiques

- Diagnostiquer une lenteur : repérer des retransmissions TCP, des pertes de paquets.
- Comprendre un protocole : suivre un handshake TCP (SYN, SYN-ACK, ACK) ou une résolution DNS.
- Sécurité : détecter du trafic anormal, suivre un flux suspect (Follow TCP Stream).

## Bonnes pratiques

- Filtrer dès la capture sur les réseaux chargés pour ne pas se noyer.
- Utiliser "Follow Stream" pour reconstituer une conversation complète.
- Colorer les paquets selon des règles pour repérer vite les anomalies.

## Piège courant et éthique

Capturer le trafic d'un réseau sans autorisation est illégal. Par ailleurs, le trafic chiffré (HTTPS) reste opaque dans son contenu : on voit les métadonnées (qui parle à qui), pas le clair, sans la clé.

## À retenir

Wireshark décode le trafic couche par couche. La clé d'efficacité, ce sont les filtres d'affichage. Outil puissant pour le diagnostic et l'apprentissage, à n'utiliser que sur des réseaux dont on a la responsabilité.
""")

add("chiffrement-symetrique-asymetrique", "Chiffrement symétrique et asymétrique", """
Le chiffrement transforme une information lisible en données inintelligibles pour quiconque ne possède pas la clé. Deux grandes familles coexistent et se complètent : symétrique et asymétrique.

## Chiffrement symétrique

Une seule et même clé sert à chiffrer et déchiffrer (par exemple AES). Rapide et efficace, idéal pour de gros volumes de données.

- Avantage : performance.
- Problème : comment transmettre la clé secrète à l'autre partie sans qu'elle soit interceptée ? C'est le problème de l'échange de clé.

## Chiffrement asymétrique

Une paire de clés mathématiquement liées : une clé publique (diffusable) et une clé privée (gardée secrète). Ce qui est chiffré avec l'une se déchiffre avec l'autre (par exemple RSA, ECC).

- On chiffre avec la clé publique du destinataire : seul lui, avec sa clé privée, peut déchiffrer.
- On signe avec sa clé privée : tous peuvent vérifier avec la clé publique, ce qui authentifie l'émetteur.

## Le chiffrement hybride

En pratique (TLS, HTTPS), on combine les deux : l'asymétrique sert à échanger en sécurité une clé symétrique de session, puis tout l'échange est chiffré en symétrique, rapide. On a le meilleur des deux mondes.

## Bonnes pratiques

- Utiliser des algorithmes éprouvés (AES, RSA suffisamment longs), jamais maison.
- Protéger les clés privées (le maillon faible).
- Renouveler les clés régulièrement.

## Piège courant

L'asymétrique est trop lent pour chiffrer de gros volumes : il sert à l'échange de clé et à la signature, pas au chiffrement de masse. Et une clé privée compromise ruine toute la sécurité.

## À retenir

Symétrique : une clé partagée, rapide, mais échange délicat. Asymétrique : paire publique/privée, résout l'échange et permet la signature, mais lent. La solution réelle est hybride (échange asymétrique + données symétriques).
""")

add("owasp-top10", "OWASP Top 10", """
Le OWASP Top 10 est une liste de référence des dix risques de sécurité les plus critiques pour les applications web, publiée par l'Open Worldwide Application Security Project. C'est le point de départ de toute démarche de sécurité applicative.

## À quoi ça sert

Il sensibilise développeurs et équipes sécurité aux vulnérabilités les plus répandues et dangereuses, avec des recommandations pour les prévenir. C'est un standard de fait dans l'industrie.

## Quelques risques majeurs

- Broken Access Control : un utilisateur accède à des ressources ou actions qui ne lui sont pas destinées. Souvent en tête de liste.
- Injection (dont SQL) : des données non filtrées sont interprétées comme du code.
- Cryptographic Failures : données sensibles mal ou pas chiffrées.
- Insecure Design : failles de conception, pas seulement d'implémentation.
- Security Misconfiguration : paramètres par défaut, services exposés, erreurs verbeuses.

## Autres entrées

Composants vulnérables et obsolètes, défaillances d'authentification, manque de journalisation et de surveillance, falsification de requête côté serveur (SSRF).

## Comment s'en servir

- Revue de code et tests orientés sur ces catégories.
- Formation des développeurs.
- Intégration de scanners de sécurité dans la CI/CD.

## Piège courant

Le Top 10 est un point de départ, pas une checklist exhaustive : couvrir ces dix risques ne garantit pas une application sûre. La sécurité est un processus continu, pas une case à cocher.

## À retenir

L'OWASP Top 10 recense les risques web les plus critiques (contrôle d'accès défaillant, injection, mauvaise crypto...). C'est un socle de sensibilisation et de priorisation, à intégrer dans le cycle de développement, pas une fin en soi.
""")

add("pentest-methodologie", "Méthodologie de test d'intrusion", """
Un test d'intrusion (pentest) évalue la sécurité d'un système en simulant les attaques d'un adversaire réel, avec autorisation. But : trouver et faire corriger les failles avant qu'un vrai attaquant ne les exploite.

## Le cadre légal d'abord

Aucun pentest sans autorisation écrite explicite définissant le périmètre et les règles d'engagement. Tester un système sans accord est illégal. C'est la règle absolue.

## Les phases classiques

- Reconnaissance : collecter des informations sur la cible (passive puis active).
- Scan / énumération : cartographier les services, ports et versions exposés.
- Exploitation : tenter d'exploiter les vulnérabilités identifiées pour obtenir un accès.
- Post-exploitation : évaluer l'impact (élévation de privilèges, mouvement latéral, persistance).
- Rapport : documenter les failles, leur criticité et les recommandations de correction.

## Types de pentest

- Boîte noire : aucune information préalable, on simule un attaquant externe.
- Boîte grise : connaissances partielles (un compte utilisateur).
- Boîte blanche : accès complet au code et à l'architecture, audit en profondeur.

## Bonnes pratiques

- Respecter scrupuleusement le périmètre autorisé.
- Éviter de perturber la production (DoS non sollicité).
- Fournir un rapport clair et actionnable, c'est le vrai livrable.

## Piège courant

Le pentest n'est pas qu'une affaire d'outils : un scanner automatique génère du bruit et des faux positifs. La valeur vient de l'analyse humaine, de la créativité et de la priorisation des risques réels.

## À retenir

Un pentest simule une attaque réelle, sous autorisation stricte, en phases (reconnaissance, scan, exploitation, post-exploitation, rapport). Le livrable clé est le rapport. La légalité et le périmètre priment sur tout le reste.
""")

add("pki-et-certificats", "PKI et certificats SSL/TLS", """
Une PKI (infrastructure à clés publiques) est l'ensemble des éléments qui permettent de créer, distribuer et vérifier des certificats numériques. Elle est le socle de la confiance sur Internet (le cadenas HTTPS).

## Le rôle du certificat

Un certificat lie une identité (un nom de domaine) à une clé publique, le tout signé par une autorité de confiance. Il prouve qu'on parle bien au vrai serveur et fournit la clé pour établir une connexion chiffrée.

## Les acteurs

- Autorité de certification (CA) : entité de confiance qui signe les certificats. Sa propre clé est largement reconnue (intégrée aux navigateurs et systèmes).
- Certificat racine et intermédiaires : forment une chaîne de confiance jusqu'au certificat du serveur.
- Liste de révocation / OCSP : pour invalider un certificat compromis avant son expiration.

## La chaîne de confiance

Le navigateur fait confiance à un certificat serveur parce qu'il est signé par une CA intermédiaire, elle-même signée par une CA racine présente dans son magasin de confiance. Si un maillon casse, l'avertissement de sécurité apparaît.

## Le handshake TLS (simplifié)

Le client et le serveur négocient, le serveur présente son certificat, le client le vérifie, puis ils échangent en asymétrique une clé de session symétrique qui chiffre le reste de la communication.

## Bonnes pratiques

- Protéger la clé privée du serveur, ne jamais la divulguer.
- Renouveler les certificats avant expiration (automatisation, ACME / Let's Encrypt).
- Utiliser des protocoles et algorithmes à jour.

## Piège courant

Un certificat expiré ou auto-signé déclenche des alertes et casse la confiance. Et un cadenas vert prouve le chiffrement et l'identité du domaine, pas l'honnêteté du site.

## À retenir

La PKI établit la confiance via des certificats signés par des autorités, organisés en chaîne. Le certificat authentifie le serveur et permet le chiffrement TLS. Le point critique : protéger les clés privées et maintenir les certificats valides.
""")

def main():
    files = list(UP.glob("*_2026-04_v1.pdf"))
    n = 0
    for p in files:
        if p.name.startswith("doc_rgpd"):
            continue
        key = next((k for k in PDFS if k in p.name), None)
        if not key:
            print(f"!! pas de snippet pour {p.name}"); continue
        titre, body = PDFS[key]
        render_pdf(titre, body, str(p))
        n += 1
        print(f"ok  {p.name}  ({len(body.split())} mots)")
    print(f"=== {n}/16 PDF IT régénérés ===")

if __name__ == "__main__":
    main()
