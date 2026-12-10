#!/usr/bin/env python3
"""Enrichit les vieilles fiches IT (_2026-04_) : injecte un callout 'En bref'
après l'en-tête, et un bloc 'Mermaid récap + Piège/Tip + Révision' avant le pied.
Le corps existant est préservé intégralement (additif)."""
from pathlib import Path

UP = Path(__file__).resolve().parent.parent / "demo-content"
FOOTER = "*Fiche Babbus"

# clé = sous-chaîne unique du nom de fichier
DATA = {}
def add(key, en_bref, mermaid, close):
    DATA[key] = (en_bref.strip(), (mermaid or "").strip(), close.strip())

# ── RESEAU ───────────────────────────────────────────────────────────────────
add("modele-tcp-ip",
 "Le modèle **TCP/IP** structure les communications réseau en 4 couches, chacune avec un rôle précis : de l'accès physique au réseau jusqu'aux applications.",
 """flowchart TD
  A[Application · HTTP, DNS, SMTP] --> B[Transport · TCP, UDP]
  B --> C[Internet · IP, routage]
  C --> D[Accès réseau · Ethernet, Wi-Fi]""",
 """> [!warning] Piège classique
> Ne pas confondre TCP/IP (4 couches, pratique) et OSI (7 couches, théorique). En production, on raisonne TCP/IP ; OSI sert de référence pédagogique.

> [!question] Révision
> - Quelle couche assure la fiabilité de bout en bout ? → Transport (TCP).
> - Combien de couches dans TCP/IP vs OSI ? → 4 vs 7.""")

add("dns-fonctionnement",
 "Le **DNS** traduit les noms de domaine lisibles (babbus.fr) en adresses IP. C'est l'annuaire distribué et hiérarchique d'Internet, sur le port 53.",
 """flowchart LR
  A[Client] --> B[Résolveur récursif]
  B --> C[Serveur racine]
  C --> D[TLD .fr]
  D --> E[Serveur autoritaire babbus.fr]
  E --> B --> A""",
 """> [!warning] Piège classique
> Le TTL gouverne le cache : une propagation DNS « lente » est en fait l'attente de l'expiration des caches, pas un délai de transmission.

> [!question] Révision
> - Quel port utilise le DNS ? → 53 (UDP, TCP au-delà de 512 o).
> - Que cache un enregistrement A vs CNAME ? → IPv4 directe vs alias vers un autre nom.""")

add("adressage-ipv4",
 "Une **adresse IPv4** (32 bits) identifie une machine. Le **masque** sépare partie réseau et partie hôte ; le subnetting découpe un réseau en sous-réseaux.",
 """flowchart LR
  A[192.168.1.10 /24] --> B[Réseau : 192.168.1.0]
  A --> C[Hôtes : .1 à .254]
  A --> D[Broadcast : 192.168.1.255]""",
 """> [!tip] Calcul rapide
> Nombre d'hôtes utilisables = 2^(bits hôte) − 2 (adresse réseau + broadcast). Un /24 → 2^8 − 2 = 254 hôtes.

> [!question] Révision
> - Combien d'hôtes dans un /26 ? → 2^6 − 2 = 62.
> - À quoi sert le masque ? → séparer partie réseau et partie hôte.""")

add("http-et-https",
 "**HTTP** est le protocole du web (requête/réponse, sans état). **HTTPS** = HTTP + TLS : chiffrement, intégrité et authentification du serveur.",
 """flowchart LR
  A[Client] -->|requête GET| B[Serveur]
  B -->|réponse + code statut| A
  A -. TLS handshake .-> B""",
 """> [!warning] Piège classique
> HTTPS ne garantit pas qu'un site est « honnête », seulement que la connexion est chiffrée et le serveur authentifié. Le cadenas ≠ confiance dans le contenu.

> [!question] Révision
> - Que signifie un code 404 ? → ressource non trouvée. Et 500 ? → erreur serveur.
> - Qu'ajoute HTTPS à HTTP ? → chiffrement TLS (confidentialité, intégrité, authentification).""")

add("vlans-et-trunking",
 "Un **VLAN** segmente logiquement un réseau physique unique. Le **trunking** (802.1Q) transporte plusieurs VLANs sur un même lien entre switches.",
 """flowchart LR
  A[Switch A] -->|Trunk 802.1Q · tag VLAN| B[Switch B]
  A --> V1[VLAN 10 · RH]
  A --> V2[VLAN 20 · Compta]""",
 """> [!tip] Pourquoi des VLANs
> Isoler les flux (sécurité), réduire les domaines de broadcast, et organiser le réseau par fonction sans recâbler.

> [!question] Révision
> - Quel standard balise les trames de trunk ? → 802.1Q.
> - Un port access vs trunk ? → un seul VLAN vs plusieurs VLANs taggés.""")

# ── SECU ─────────────────────────────────────────────────────────────────────
add("cryptographie-bases",
 "La **cryptographie** assure confidentialité, intégrité et authenticité. Deux familles : symétrique (une clé partagée) et asymétrique (paire publique/privée).",
 """flowchart LR
  A[Symétrique · 1 clé · rapide] --> C[Chiffrement des données]
  B[Asymétrique · clé pub/priv · échange de clé] --> C""",
 """> [!warning] Piège classique
> On ne chiffre pas de gros volumes en asymétrique (trop lent) : on l'utilise pour échanger une clé symétrique, qui chiffre ensuite les données (chiffrement hybride, ex. TLS).

> [!question] Révision
> - Symétrique vs asymétrique ? → 1 clé partagée vs paire pub/priv.
> - Que garantit une fonction de hachage ? → l'intégrité (pas la confidentialité).""")

add("gestion-des-risques",
 "La **gestion des risques** identifie, évalue et traite les menaces pesant sur un SI. Le risque se mesure : impact × probabilité.",
 """flowchart LR
  A[Identifier] --> B[Évaluer · impact × probabilité]
  B --> C[Traiter · éviter/réduire/transférer/accepter]
  C --> D[Surveiller]""",
 """> [!tip] Les 4 traitements du risque
> Éviter (supprimer l'activité), Réduire (contre-mesures), Transférer (assurance), Accepter (résiduel assumé).

> [!question] Révision
> - Comment se mesure un risque ? → impact × probabilité.
> - Cite les 4 options de traitement. → éviter, réduire, transférer, accepter.""")

add("attaques-injection-sql",
 "L'**injection SQL** exploite une requête mal protégée pour injecter du code SQL. Conséquences : fuite, altération ou destruction de données.",
 """flowchart LR
  A[Entrée non filtrée] --> B[Requête SQL concaténée]
  B --> C[Code injecté exécuté]
  C --> D[Fuite / contournement auth]""",
 """> [!danger] Contre-mesure n°1
> Toujours des **requêtes paramétrées** (prepared statements). Jamais de concaténation de saisie utilisateur dans une requête SQL. Principe du moindre privilège sur le compte DB.

> [!question] Révision
> - Quelle est LA parade aux injections SQL ? → les requêtes paramétrées.
> - Pourquoi limiter les droits du compte DB ? → réduire l'impact si l'injection passe.""")

add("authentification-jwt",
 "Un **JWT** est un jeton signé (header.payload.signature) qui transporte l'identité d'un utilisateur de façon stateless. Le serveur vérifie la signature, pas une session.",
 """flowchart LR
  A[Login] --> B[Serveur signe un JWT]
  B --> C[Client stocke le token]
  C -->|Authorization: Bearer| D[Serveur vérifie la signature]""",
 """> [!warning] Piège classique
> Le payload d'un JWT est seulement **encodé en base64, pas chiffré** : n'y mettez jamais de secret. La signature garantit l'intégrité, pas la confidentialité.

> [!question] Révision
> - Que vérifie le serveur à chaque requête ? → la signature du token.
> - Peut-on mettre un mot de passe dans le payload ? → non, il est lisible (juste encodé).""")

add("hardening-linux",
 "Le **hardening** réduit la surface d'attaque d'un système Linux : comptes, services, firewall, mises à jour, journalisation. Principe directeur : moindre privilège.",
 """flowchart TD
  A[Hardening Linux] --> B[Comptes · sudo, pas de root direct]
  A --> C[Services · désactiver l'inutile]
  A --> D[Réseau · firewall, SSH par clé]
  A --> E[Suivi · logs, mises à jour]""",
 """> [!tip] Quick wins SSH
> Désactiver le login root, l'authentification par mot de passe (clés uniquement), changer/limiter, et fail2ban contre le bruteforce.

> [!question] Révision
> - Principe directeur du hardening ? → le moindre privilège.
> - Deux mesures SSH essentielles ? → pas de root, clés au lieu de mots de passe.""")

# ── DEVOPS ───────────────────────────────────────────────────────────────────
add("docker-introduction",
 "**Docker** empaquète une application et ses dépendances dans un **conteneur** isolé et portable. Plus léger qu'une VM : pas d'OS invité, partage du noyau hôte.",
 """flowchart LR
  A[Dockerfile] -->|build| B[Image]
  B -->|run| C[Conteneur]
  C --> D[App isolée, portable]""",
 """> [!tip] Image vs conteneur
> L'**image** est le modèle figé (comme une classe) ; le **conteneur** est une instance qui tourne (comme un objet). Une image → N conteneurs.

> [!question] Révision
> - Docker vs VM ? → conteneur partage le noyau hôte (léger), la VM embarque un OS complet.
> - Différence image / conteneur ? → modèle figé vs instance en exécution.""")

add("git-branching",
 "Une **stratégie de branches** organise le travail collaboratif sur Git. Les modèles courants (Git Flow, GitHub Flow, trunk-based) arbitrent entre rigueur et vélocité.",
 """flowchart LR
  A[main] --> B[feature/x]
  B -->|PR + review| A
  A --> C[release / hotfix]""",
 """> [!tip] Choisir son modèle
> GitHub Flow (simple, déploiement continu) pour le web ; Git Flow (release/hotfix) pour des versions packagées ; trunk-based pour la vélocité maximale avec feature flags.

> [!question] Révision
> - But d'une Pull Request ? → revue et intégration contrôlée d'une branche.
> - Différence Git Flow / GitHub Flow ? → riche en branches versionnées vs flux léger basé sur main.""")

add("kubernetes-concepts",
 "**Kubernetes** orchestre des conteneurs à l'échelle : déploiement, scaling, auto-réparation. L'unité de base déployable est le **Pod**.",
 """flowchart TD
  A[Deployment] --> B[ReplicaSet]
  B --> C[Pods · conteneurs]
  D[Service] --> C
  E[Ingress] --> D""",
 """> [!warning] Piège classique
> Un Pod est **éphémère** : son IP change à chaque recréation. On ne s'y connecte jamais directement, on passe par un **Service** (IP stable + load balancing).

> [!question] Révision
> - Quelle est l'unité déployable de base ? → le Pod.
> - Pourquoi un Service devant les Pods ? → IP stable et répartition de charge malgré la volatilité des Pods.""")

add("monitoring-et-observabilite",
 "L'**observabilité** permet de comprendre l'état interne d'un système via ses sorties. Trois piliers : métriques, logs, traces.",
 """flowchart LR
  A[Métriques · Prometheus] --> D[Observabilité]
  B[Logs · Loki] --> D
  C[Traces · Tempo/Jaeger] --> D
  D --> E[Dashboards · Grafana + alertes]""",
 """> [!tip] Monitoring vs observabilité
> Le monitoring répond à « est-ce que ça marche ? » (questions connues). L'observabilité répond à « pourquoi ça ne marche pas ? » (questions imprévues), grâce à des données riches.

> [!question] Révision
> - Quels sont les 3 piliers de l'observabilité ? → métriques, logs, traces.
> - Quel outil pour les dashboards ? → Grafana.""")

add("api-rest-design",
 "Une **API REST** expose des ressources via HTTP, identifiées par des URL et manipulées par des verbes (GET, POST, PUT, DELETE). Sans état, cacheable, uniforme.",
 """flowchart LR
  A[GET /fiches] --> B[lister]
  C[POST /fiches] --> D[créer]
  E[PUT /fiches/1] --> F[modifier]
  G[DELETE /fiches/1] --> H[supprimer]""",
 """> [!tip] Bonnes pratiques
> Noms de ressources au pluriel, verbes HTTP pour l'action (pas dans l'URL), codes statut corrects (200/201/404/422), et versionnage (/v1).

> [!question] Révision
> - Quel verbe pour créer une ressource ? → POST.
> - « Sans état » signifie ? → chaque requête contient tout le contexte nécessaire, pas de session côté serveur.""")

# ── ALGO ─────────────────────────────────────────────────────────────────────
add("complexite-big-o",
 "La **notation Big-O** décrit comment le temps (ou la mémoire) d'un algorithme croît avec la taille des données. C'est le langage de l'efficacité algorithmique.",
 """flowchart LR
  A[O(1) constant] --> B[O(log n)] --> C[O(n)] --> D[O(n log n)] --> E[O(n²)] --> F[O(2ⁿ)]""",
 """> [!warning] Piège classique
> Big-O décrit le comportement **asymptotique** (grandes données). Pour de petites entrées, un algo « moins bon » en Big-O peut être plus rapide (constantes cachées).

> [!question] Révision
> - Complexité d'une recherche dichotomique ? → O(log n).
> - O(n²), c'est typiquement quoi ? → des boucles imbriquées.""")

add("recursivite",
 "La **récursivité** est une fonction qui s'appelle elle-même, en réduisant le problème jusqu'à un **cas de base**. Élégante pour les structures auto-similaires (arbres, fractales).",
 """flowchart TD
  A[factorielle n] --> B{n == 0 ?}
  B -->|oui · cas de base| C[retourne 1]
  B -->|non| D[n × factorielle n-1]""",
 """> [!danger] Piège mortel
> Oublier ou mal poser le **cas de base** → récursion infinie → débordement de pile (stack overflow). Toujours garantir que chaque appel se rapproche du cas de base.

> [!question] Révision
> - Que doit toujours contenir une fonction récursive ? → un cas de base.
> - Risque d'une récursion mal bornée ? → stack overflow.""")

add("piles-et-files",
 "**Pile** (LIFO, dernier entré premier sorti) et **file** (FIFO, premier entré premier sorti) sont deux structures de données linéaires fondamentales.",
 """flowchart LR
  A[Pile · LIFO] --> B[push/pop au sommet]
  C[File · FIFO] --> D[enfile en queue, défile en tête]""",
 """> [!tip] Où on les retrouve
> Pile : annuler/refaire (Ctrl+Z), appels de fonctions, parcours en profondeur. File : impressions, traitement de tâches, parcours en largeur.

> [!question] Révision
> - LIFO vs FIFO ? → pile (dernier entré sorti) vs file (premier entré sorti).
> - Quelle structure pour un Ctrl+Z ? → une pile.""")

add("programmation-dynamique",
 "La **programmation dynamique** résout un problème en combinant les solutions de sous-problèmes qui se recoupent, en les **mémorisant** pour ne pas les recalculer.",
 """flowchart LR
  A[Problème] --> B[Sous-problèmes qui se chevauchent]
  B --> C[Mémorisation des résultats]
  C --> D[Solution optimale recomposée]""",
 """> [!tip] Deux approches
> Top-down (récursion + mémoïsation) ou bottom-up (table remplie itérativement). Condition d'usage : sous-problèmes chevauchants + sous-structure optimale.

> [!question] Révision
> - Que mémorise-t-on en PD ? → les résultats des sous-problèmes déjà calculés.
> - Exemple classique ? → suite de Fibonacci, sac à dos.""")

add("programmation-orientee-objet",
 "La **POO** organise le code autour d'**objets** regroupant données (attributs) et comportements (méthodes). Quatre piliers : encapsulation, héritage, polymorphisme, abstraction.",
 """flowchart TD
  A[POO] --> B[Encapsulation · masquer l'interne]
  A --> C[Héritage · réutiliser/spécialiser]
  A --> D[Polymorphisme · une interface, N formes]
  A --> E[Abstraction · l'essentiel]""",
 """> [!tip] Classe vs objet
> La **classe** est le plan (la recette) ; l'**objet** est une instance concrète (le plat). Une classe → autant d'objets qu'on veut.

> [!question] Révision
> - Cite les 4 piliers de la POO. → encapsulation, héritage, polymorphisme, abstraction.
> - Classe vs objet ? → modèle vs instance.""")

def enrich(text, en_bref, mermaid, close):
    # 1) callout En bref après le premier '---'
    sep = "\n---\n"
    i = text.find(sep)
    cb = f"\n> [!abstract] En bref\n> {en_bref}\n"
    if i != -1:
        cut = i + len(sep)
        text = text[:cut] + cb + text[cut:]
    else:
        # après la 1re ligne
        nl = text.find("\n")
        text = text[:nl+1] + cb + text[nl+1:]

    # 2) bloc final avant le pied
    block = ""
    if mermaid:
        block += "\n## En un schéma\n\n```mermaid\n" + mermaid + "\n```\n"
    block += "\n" + close + "\n"

    fi = text.find(FOOTER)
    if fi != -1:
        # remonter au début de la ligne footer (et son éventuel '---' au-dessus)
        start = text.rfind("\n---\n", 0, fi)
        if start != -1:
            text = text[:start] + "\n" + block + text[start:]
        else:
            text = text[:fi] + block + "\n" + text[fi:]
    else:
        text = text.rstrip() + "\n" + block
    return text

def main():
    files = list(UP.glob("*_2026-04_v1.md"))
    n = 0
    for p in files:
        key = next((k for k in DATA if k in p.name), None)
        if not key:
            print(f"!! pas de snippet pour {p.name}")
            continue
        en_bref, mermaid, close = DATA[key]
        new = enrich(p.read_text(encoding="utf-8"), en_bref, mermaid, close)
        p.write_text(new, encoding="utf-8")
        n += 1
        print(f"ok  {p.name}")
    print(f"=== {n}/{len(files)} fiches IT enrichies ===")

if __name__ == "__main__":
    main()
