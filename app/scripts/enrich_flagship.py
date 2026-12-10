#!/usr/bin/env python3
"""Enrichit ~10 fiches markdown "phares" pour la démo : callouts colorés,
diagrammes Mermaid, tableaux et mise en page soignée (format cognitif).

Le corps de fiche est servi depuis le fichier /uploads à l'affichage : pas
besoin de re-seeder la base. Lancer :  python enrich_flagship.py

NB Mermaid : pas de HTML (<br/>) dans les labels — securityLevel strict le
neutralise et casse le parsing. Labels sur une seule ligne.
"""
import os
import textwrap

UPLOADS = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "demo-content"))

FICHES = {}

def put(filename, body):
    FICHES[filename] = textwrap.dedent(body).strip() + "\n"

# ── Histoire : Révolution française ───────────────────────────────────────────
put("histoire_revolution-francaise-babbusteam_2026-06_v1.md", r"""
# La Révolution française (1789-1799)

> [!abstract] En bref
> En dix ans, la France passe de la monarchie absolue à la République, pose les
> bases de l'égalité devant la loi et bouleverse l'ordre politique européen.

## Contexte
À la fin du XVIIIᵉ siècle, trois tensions se cumulent :

- une **crise financière** profonde de l'État ;
- une société figée en **trois ordres** (clergé, noblesse, tiers état) ;
- la diffusion des **idées des Lumières** (liberté, raison, égalité).

## La chronologie en un coup d'œil

```mermaid
flowchart LR
  A[1789 · États généraux] --> B[14 juil. 1789 · Bastille]
  B --> C[1789 · Déclaration des droits]
  C --> D[1792 · Ière République]
  D --> E[1793-94 · La Terreur]
  E --> F[1799 · Coup d'État de Bonaparte]
```

## Dates clés
| Date | Événement | Portée |
|------|-----------|--------|
| 5 mai 1789 | Réunion des États généraux | Réveil politique du tiers état |
| 14 juillet 1789 | Prise de la Bastille | Symbole de la chute de l'absolutisme |
| 26 août 1789 | Déclaration des droits de l'homme | Égalité et libertés fondamentales |
| 1792 | Première République | Fin de la monarchie |
| 1799 | 18 brumaire | Arrivée de Napoléon au pouvoir |

> [!warning] Piège classique
> La Révolution n'est **pas** un bloc homogène : elle enchaîne des phases très
> différentes, de l'enthousiasme de 1789 à la violence de la Terreur.

> [!example] Héritage durable
> Égalité devant la loi, souveraineté de la nation, droits fondamentaux — autant
> de principes repris par de nombreuses démocraties modernes.
""")

# ── Biologie : la cellule ─────────────────────────────────────────────────────
put("bio_cellule-vivante-babbusteam_2026-06_v1.md", r"""
# La cellule, unité du vivant

> [!abstract] L'essentiel
> Toute forme de vie est faite de cellules. On distingue les **procaryotes**
> (sans noyau) des **eucaryotes** (avec noyau), bien plus complexes.

## Deux grands types

```mermaid
flowchart TD
  V[Cellule] --> P[Procaryote : bactéries]
  V --> E[Eucaryote : animaux, végétaux, champignons]
  P --> P1[ADN libre, pas de noyau]
  E --> E1[Noyau + organites]
```

## Principaux organites (eucaryote)
| Organite | Rôle |
|----------|------|
| Noyau | Contient l'ADN, centre de commande |
| Mitochondrie | Production d'énergie (ATP) |
| Ribosome | Synthèse des protéines |
| Réticulum endoplasmique | Transport et maturation |
| Chloroplaste *(végétaux)* | Photosynthèse |

> [!tip] À retenir
> La **mitochondrie** est la « centrale électrique » de la cellule : elle
> transforme les nutriments en énergie utilisable (ATP).

> [!info] Le saviez-vous ?
> La membrane plasmique est **sélective** : elle laisse passer certaines
> molécules et en bloque d'autres, contrôlant les échanges avec l'extérieur.
""")

# ── Astronomie : système solaire ──────────────────────────────────────────────
put("astro_systeme-solaire-babbusteam_2026-06_v1.md", r"""
# Le système solaire

> [!abstract] En bref
> Le Soleil concentre 99,8 % de la masse du système. Autour gravitent huit
> planètes, leurs lunes, des astéroïdes et des comètes.

## Les huit planètes
| Planète | Type | Particularité |
|---------|------|---------------|
| Mercure | Tellurique | La plus proche du Soleil |
| Vénus | Tellurique | Effet de serre extrême |
| **Terre** | Tellurique | Seule abritant la vie connue |
| Mars | Tellurique | La planète rouge |
| Jupiter | Gazeuse | La plus grande |
| Saturne | Gazeuse | Anneaux spectaculaires |
| Uranus | Glacée | Axe de rotation très incliné |
| Neptune | Glacée | Vents les plus violents |

> [!tip] Moyen mnémotechnique
> « **Me** Voici **T**oute **M**a **J**olie **S**alade **U**n **N**avet » →
> Mercure, Vénus, Terre, Mars, Jupiter, Saturne, Uranus, Neptune.

> [!warning] Pluton
> Pluton n'est plus une planète depuis 2006 : elle est reclassée **planète
> naine**, car elle n'a pas « nettoyé » son orbite.
""")

# ── Cinéma : langage cinématographique ────────────────────────────────────────
put("cinema_langage-cinematographique-babbusteam_2026-06_v1.md", r"""
# Le langage cinématographique

> [!abstract] L'idée clé
> Le cinéma raconte par l'image : chaque choix de plan, d'angle et de mouvement
> est porteur de sens et d'émotion.

## Les échelles de plan
| Plan | Cadre | Effet |
|------|-------|-------|
| Plan large | Décor entier | Situer, immersion |
| Plan moyen | Personnage en pied | Action, relation |
| Gros plan | Visage | Émotion, intensité |
| Très gros plan | Détail (œil, objet) | Dramatisation |

## Du tournage à l'écran

```mermaid
flowchart LR
  S[Scénario] --> D[Découpage technique]
  D --> T[Tournage]
  T --> M[Montage]
  M --> E[Étalonnage + son]
  E --> F[Film final]
```

> [!tip] Angles et émotion
> La **plongée** (caméra au-dessus) écrase et rend vulnérable ; la
> **contre-plongée** (caméra en dessous) grandit et donne de la puissance.

> [!example] Effet Koulechov
> Un même visage neutre paraît triste, affamé ou attendri selon le plan qui le
> suit : **le sens naît du montage**, pas seulement de l'image isolée.
""")

# ── Maths : Pythagore ─────────────────────────────────────────────────────────
put("maths_theoreme-de-pythagore-babbusteam_2026-06_v1.md", r"""
# Le théorème de Pythagore

> [!abstract] Énoncé
> Dans un **triangle rectangle**, le carré de l'hypoténuse égale la somme des
> carrés des deux autres côtés.

$$ a^2 + b^2 = c^2 $$

où *c* est l'hypoténuse (le côté opposé à l'angle droit).

> [!example] Exemple concret
> Un triangle de côtés **3** et **4** a une hypoténuse de **5**, car
> 3² + 4² = 9 + 16 = 25 = 5².

## Le triangle 3-4-5

```mermaid
flowchart TD
  A[Côté a = 3] --- C[Hypoténuse c = 5]
  B[Côté b = 4] --- C
  A --- B
```

> [!tip] Applications
> Calcul de distances, vérification d'un angle droit en construction (l'« équerre
> 3-4-5 »), géométrie analytique et trigonométrie.

> [!warning] Condition indispensable
> Le théorème ne s'applique **que** dans un triangle **rectangle**. Pas d'angle
> droit → pas de Pythagore.
""")

# ── Économie : offre et demande ───────────────────────────────────────────────
put("eco_offre-et-demande-babbusteam_2026-06_v1.md", r"""
# L'offre et la demande

> [!abstract] En bref
> Sur un marché, le prix se forme à la rencontre de ce que les acheteurs veulent
> (demande) et de ce que les vendeurs proposent (offre).

## Le mécanisme

```mermaid
flowchart TD
  D[Demande : baisse si le prix monte] --> P((Prix d'équilibre))
  O[Offre : monte si le prix monte] --> P
  P --> Q[Quantité échangée]
```

- **Demande** : quantité que les acheteurs souhaitent acquérir — elle **diminue**
  quand le prix augmente.
- **Offre** : quantité que les vendeurs proposent — elle **augmente** quand le
  prix augmente.

> [!tip] Prix d'équilibre
> C'est le prix où l'offre égale exactement la demande : ni pénurie, ni surplus.

> [!warning] Déséquilibres
> Si le prix est **trop haut** → surplus invendu (le prix baisse). S'il est
> **trop bas** → pénurie (le prix monte). Le marché tend vers l'équilibre.

> [!example] Facteurs externes
> Revenus, mode, coût des matières premières ou taxes déplacent les courbes et
> modifient le point d'équilibre.
""")

# ── Psychologie : biais cognitifs ─────────────────────────────────────────────
put("psycho_biais-cognitifs-babbusteam_2026-06_v1.md", r"""
# Les biais cognitifs

> [!abstract] Définition
> Un biais cognitif est un **raccourci mental** systématique qui peut fausser
> notre jugement — utile pour décider vite, risqué pour décider juste.

## Les plus courants
| Biais | Description |
|-------|-------------|
| Confirmation | Privilégier les infos qui confirment nos croyances |
| Ancrage | Se fier excessivement à la première information reçue |
| Disponibilité | Surestimer ce qui vient facilement à l'esprit |
| Effet de halo | Une qualité positive en fait supposer d'autres |
| Dunning-Kruger | Les moins compétents surestiment leurs capacités |

> [!example] Biais de confirmation
> Convaincu qu'un collègue est désorganisé, on **remarque** ses oublis et on
> **ignore** ses réussites — ce qui « confirme » notre idée de départ.

> [!tip] S'en prémunir
> Chercher activement l'avis contraire, séparer les faits des interprétations, et
> prendre le temps de la décision sur les sujets importants.
""")

# ── Physique : lois de Newton ─────────────────────────────────────────────────
put("physique_lois-de-newton-babbusteam_2026-06_v1.md", r"""
# Les trois lois de Newton

> [!abstract] L'essentiel
> Trois lois suffisent à décrire le mouvement des objets à notre échelle : c'est
> le socle de la **mécanique classique**.

## Les trois principes
1. **Principe d'inertie** — sans force résultante, un corps reste au repos ou en
   mouvement rectiligne uniforme.
2. **Principe fondamental de la dynamique** — la force résultante égale la masse
   fois l'accélération :

$$ F = m \times a $$

3. **Action-réaction** — à toute action correspond une réaction égale et opposée.

> [!example] Action-réaction
> Quand tu marches, ton pied **pousse** le sol vers l'arrière ; le sol te
> **pousse** vers l'avant. C'est cette réaction qui te fait avancer.

> [!warning] Limite de validité
> Les lois de Newton cessent d'être exactes à très grande vitesse (proche de
> celle de la lumière) : c'est alors la **relativité** d'Einstein qui prend le
> relais.
""")

# ── Économie/IT : blockchain ──────────────────────────────────────────────────
put("eco_blockchain-crypto-babbusteam_2026-06_v1.md", r"""
# Blockchain et cryptomonnaies

> [!abstract] En bref
> Une blockchain est un **registre partagé, décentralisé et infalsifiable** : les
> transactions sont chaînées par cryptographie et copiées sur des milliers de
> machines.

## Une chaîne de blocs

```mermaid
flowchart LR
  B1[Bloc 1 : hash] --> B2[Bloc 2 : hash + lien] --> B3[Bloc 3 : hash + lien]
```

Chaque bloc contient l'empreinte (*hash*) du précédent : modifier un bloc casse
toute la chaîne → falsification quasi impossible.

## Atouts et limites
| | |
|---|---|
| **+** | Transparence, pas d'intermédiaire, résistance à la censure |
| **−** | Volatilité, consommation énergétique, usages spéculatifs |

> [!tip] Au-delà des monnaies
> La blockchain sert aussi aux **contrats intelligents** (*smart contracts*) et à
> la **traçabilité** (alimentaire, logistique).

> [!warning] Attention aux raccourcis
> « Décentralisé » ne veut pas dire « sûr » : une cryptomonnaie reste un actif
> **très volatil** et exposé aux arnaques.
""")

# ── Gestion : projet agile ────────────────────────────────────────────────────
put("gestion_gestion-de-projet-agile-babbusteam_2026-06_v1.md", r"""
# La gestion de projet agile

> [!abstract] L'idée clé
> L'agilité privilégie l'**adaptation continue** et des livraisons fréquentes,
> plutôt qu'un plan rigide figé à l'avance.

## Cascade vs Agile
| Approche | Fonctionnement | Tolérance au changement |
|----------|----------------|-------------------------|
| Cascade | Étapes séquentielles | Faible |
| Agile | Cycles courts + feedback | Élevée |

## Le cycle Scrum

```mermaid
flowchart LR
  PB[Product Backlog] --> SP[Sprint Planning]
  SP --> S[Sprint de 1 à 4 semaines]
  S --> R[Revue de sprint]
  R --> RT[Rétrospective]
  RT --> PB
```

> [!tip] Les 3 rôles Scrum
> **Product Owner** (le *quoi*, priorise) · **Scrum Master** (garant du cadre) ·
> **Équipe de développement** (le *comment*).

> [!example] Un sprint
> Itération de 1 à 4 semaines qui aboutit à un **incrément livrable** du produit,
> testable et démontrable.
""")


def main():
    written = 0
    for filename, body in FICHES.items():
        path = os.path.join(UPLOADS, filename)
        if not os.path.exists(path):
            print(f"[warn] absent, ignoré : {filename}")
            continue
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(body)
        written += 1
    print(f"[ok] {written} fiches phares enrichies (callouts + Mermaid).")


if __name__ == "__main__":
    main()
