#!/usr/bin/env python3
"""Passe 3 — arts, langues, éco, santé/sport/cuisine/psycho. Réécrit les .md."""
from pathlib import Path
UP = Path(__file__).resolve().parent.parent / "demo-content"
SUF = "-babbusteam_2026-06_v1.md"
FICHES = {}
def add(slug, body): FICHES[slug + SUF] = body.strip() + "\n"

add("art_mouvements-artistiques", r"""
# Les grands mouvements artistiques

> [!abstract] En bref
> L'histoire de l'art occidental enchaîne des mouvements qui se répondent : chacun
> réagit au précédent, du réalisme classique vers l'abstraction moderne.

## 1. Frise des mouvements

```mermaid
flowchart LR
  A[Renaissance · perspective] --> B[Baroque · mouvement, drame]
  B --> C[Impressionnisme · lumière]
  C --> D[Cubisme · formes éclatées]
  D --> E[Abstraction · non-figuratif]
```

| Mouvement | Époque | Trait marquant |
|-----------|--------|----------------|
| Renaissance | XVe-XVIe | Perspective, anatomie, idéal antique |
| Baroque | XVIIe | Mouvement, contrastes, émotion |
| Impressionnisme | fin XIXe | Lumière, touche visible, plein air |
| Cubisme | 1907+ | Décomposition géométrique (Picasso) |
| Surréalisme | 1920+ | Rêve, inconscient (Dalí, Magritte) |

## 2. Logique d'évolution

- La **photographie** (XIXe) libère la peinture de l'imitation → place à la
  subjectivité, puis à l'abstraction.
- Chaque avant-garde rompt avec l'académisme dominant.

> [!tip] Clé de lecture
> Demande-toi toujours : *contre quoi ce mouvement réagit-il ?* L'impressionnisme
> contre la peinture léchée d'atelier ; le cubisme contre la perspective unique.

> [!question] Révision
> - Apport de la Renaissance ? → la perspective.
> - Qu'a libéré l'invention de la photo ? → la peinture de son rôle d'imitation.
""")

add("musique_theorie-musicale", r"""
# Théorie musicale : les bases

> [!abstract] En bref
> La musique occidentale repose sur 12 notes (la **gamme chromatique**), organisées
> en gammes, accords et rythmes. Trois piliers : hauteur, durée, harmonie.

## 1. Notes et gammes

- 7 notes nommées (do ré mi fa sol la si) + 5 altérations = **12 demi-tons**.
- Une **gamme majeure** suit le schéma d'intervalles : T-T-½-T-T-T-½.
- **Majeur** = sonorité joyeuse ; **mineur** = sonorité mélancolique.

## 2. Du son à l'accord

```mermaid
flowchart LR
  A[Note · hauteur] --> B[Gamme · suite de notes]
  B --> C[Accord · 3+ notes simultanées]
  C --> D[Harmonie · enchaînement d'accords]
```

| Élément | Définition |
|---------|------------|
| Tempo | Vitesse (BPM) |
| Mesure | Découpage du temps (4/4, 3/4…) |
| Accord | Empilement de notes (ex. do-mi-sol) |
| Tonalité | Note de référence d'un morceau |

## 3. Le rythme

La **pulsation** est le battement régulier. Les figures (ronde, blanche, noire,
croche) divisent le temps par 2 à chaque niveau.

> [!tip] Repère
> Un accord majeur = fondamentale + tierce majeure (4 demi-tons) + quinte (7). Le
> passage à la tierce mineure (3 demi-tons) suffit à le rendre « triste ».

> [!question] Révision
> - Combien de demi-tons dans l'octave ? → 12.
> - Qu'est-ce qui distingue majeur et mineur ? → la tierce (majeure vs mineure).
""")

add("litterature_genres-litteraires", r"""
# Les genres littéraires

> [!abstract] En bref
> On classe les œuvres selon leur forme et leur intention. Quatre grands genres
> structurent la tradition : narratif, poétique, théâtral, argumentatif.

## 1. Les quatre grands genres

```mermaid
flowchart TD
  A[Genres littéraires] --> B[Narratif : roman, nouvelle, conte]
  A --> C[Poétique : poésie, en vers ou prose]
  A --> D[Théâtral : tragédie, comédie]
  A --> E[Argumentatif : essai, pamphlet]
```

| Genre | Forme | But |
|-------|-------|-----|
| Narratif | Récit d'événements | Raconter |
| Poétique | Travail du langage, rythme | Émouvoir, suggérer |
| Théâtral | Dialogue destiné à la scène | Représenter |
| Argumentatif | Thèse et raisonnement | Convaincre |

## 2. Registres (tonalités)

Comique, tragique, lyrique (expression des sentiments), épique (souffle héroïque),
pathétique, ironique. Un même genre peut mêler plusieurs registres.

> [!warning] Piège classique
> Ne pas confondre **genre** (catégorie formelle : roman, poème) et **registre**
> (tonalité : comique, tragique). Un roman peut être tragique *ou* comique.

> [!question] Révision
> - But du genre argumentatif ? → convaincre.
> - Genre vs registre ? → catégorie formelle vs tonalité.
""")

add("photo_exposition-triangle", r"""
# Le triangle d'exposition

> [!abstract] En bref
> L'exposition d'une photo dépend de **trois réglages** qui se compensent :
> ouverture, vitesse, ISO. Modifier l'un oblige à ajuster un autre pour garder la
> même quantité de lumière.

## 1. Les trois sommets

```mermaid
flowchart TD
  A[Exposition] --> B[Ouverture · f/ · profondeur de champ]
  A --> C[Vitesse · s · figer ou flouter le mouvement]
  A --> D[ISO · sensibilité · bruit]
```

| Réglage | Effet sur la lumière | Effet créatif |
|---------|----------------------|---------------|
| Ouverture (f/) | Plus petit f = plus de lumière | Flou d'arrière-plan (bokeh) |
| Vitesse (1/x s) | Plus lent = plus de lumière | Fige ou file le mouvement |
| ISO | Plus haut = plus sensible | Bruit numérique si trop élevé |

## 2. La balance

> [!tip] Compromis permanent
> Tu veux flouter l'arrière-plan ? Tu ouvres (f/1.8) → trop de lumière → tu
> accélères la vitesse pour compenser. C'est un jeu d'équilibre constant.

- **Priorité ouverture (A/Av)** : tu choisis le f/, l'appareil gère la vitesse.
- **Priorité vitesse (S/Tv)** : pour le sport, tu fixes la vitesse.

## 3. Pièges

> [!warning] Piège classique
> Monter les ISO « pour voir plus » dégrade l'image (bruit). On privilégie
> d'abord l'ouverture et la vitesse, l'ISO en dernier recours.

> [!question] Révision
> - Quels sont les 3 sommets du triangle ? → ouverture, vitesse, ISO.
> - Quel réglage gère la profondeur de champ ? → l'ouverture (f/).
""")

add("sport_bienfaits-activite-physique", r"""
# Les bienfaits de l'activité physique

> [!abstract] En bref
> L'activité physique régulière agit sur tout l'organisme : cœur, métabolisme,
> cerveau, humeur. L'OMS recommande **≥ 150 min/semaine** d'intensité modérée.

## 1. Effets sur le corps

```mermaid
flowchart LR
  A[Activité physique] --> B[Cœur plus efficace]
  A --> C[Muscles et os renforcés]
  A --> D[Métabolisme régulé]
  A --> E[Cerveau · humeur · sommeil]
```

| Système | Bénéfice |
|---------|----------|
| Cardiovasculaire | Baisse tension, cœur plus endurant |
| Métabolique | Meilleure sensibilité à l'insuline |
| Musculo-squelettique | Densité osseuse, force, équilibre |
| Mental | Réduction stress/anxiété (endorphines) |

## 2. Endurance vs renforcement

- **Cardio** (course, vélo, nage) : santé du cœur, endurance.
- **Renforcement** (musculation, poids du corps) : muscles, os, métabolisme de repos.
- Idéalement : **les deux**, plus de la mobilité.

> [!tip] Recommandation OMS
> 150 min modérées **ou** 75 min intenses par semaine, + renforcement 2×/semaine.
> Mieux vaut peu mais régulier que beaucoup ponctuellement.

> [!warning] Piège classique
> « No pain no gain » est faux et dangereux : la progression vient de la régularité
> et de la récupération, pas de la douleur. Le surentraînement nuit.

> [!question] Révision
> - Reco hebdo de l'OMS (modéré) ? → ≥ 150 min.
> - Quel type d'exercice protège les os ? → le renforcement.
""")

add("langues_anglais-temps-essentiels", r"""
# Anglais : les temps essentiels

> [!abstract] En bref
> Maîtriser une poignée de temps couvre l'essentiel de l'anglais courant. La clé :
> distinguer le **simple** (fait, habitude) du **continu/be+ing** (action en cours)
> et du **perfect/have+participe** (lien avec un autre moment).

## 1. Carte des temps

```mermaid
flowchart LR
  A[Present simple · habitudes] --> B[Present continuous · maintenant]
  C[Past simple · fini, daté] --> D[Present perfect · passé lié au présent]
  E[Future · will / going to] --> F[intention vs prédiction]
```

| Temps | Usage | Exemple |
|-------|-------|---------|
| Present simple | Habitude, vérité | *I work here* |
| Present continuous | Action en cours | *I am working* |
| Past simple | Fait passé daté | *I worked yesterday* |
| Present perfect | Passé relié au présent | *I have worked here for 5 years* |
| Future (will) | Décision/prédiction | *I will work* |

## 2. Le piège du present perfect

> [!warning] Piège classique
> Français → anglais : « depuis » se traduit par le **present perfect** (+ for/since),
> pas le présent. *Je vis ici depuis 5 ans* = *I have lived here for 5 years*,
> jamais *I live here since…*

## 3. Simple vs continu

Simple = vue d'ensemble / habitude. Continu = zoom sur le déroulement.
*I read* (en général) vs *I am reading* (là, maintenant).

> [!question] Révision
> - « Je travaille ici depuis 2020 » ? → *I have worked here since 2020*.
> - Différence simple / continu ? → habitude vs action en cours.
""")

add("langues_conjugaison-francaise", r"""
# Conjugaison française : repères

> [!abstract] En bref
> La conjugaison française s'organise par **groupes de verbes**, **modes** et
> **temps**. Trois groupes, un paquet de temps clés, et quelques irréguliers à
> connaître par cœur.

## 1. Les trois groupes

| Groupe | Terminaison | Exemple |
|--------|-------------|---------|
| 1er | -er (réguliers) | parler, aimer |
| 2e | -ir (-issant) | finir, choisir |
| 3e | -ir/-re/-oir (irréguliers) | aller, prendre, voir |

## 2. Modes et temps clés

```mermaid
flowchart TD
  A[Indicatif · le réel] --> B[Présent · passé composé · imparfait · futur]
  C[Subjonctif · l'incertain] --> D[que je sois]
  E[Conditionnel · l'hypothèse] --> F[je serais]
  G[Impératif · l'ordre] --> H[Sois !]
```

## 3. Imparfait vs passé composé

> [!tip] La règle du décor et de l'action
> **Imparfait** = le décor, l'habitude, la durée (*il pleuvait*). **Passé composé**
> = l'action ponctuelle qui surgit (*soudain, le téléphone sonna*). Les deux
> cohabitent dans un récit.

> [!warning] Piège classique
> Accord du participe passé avec « avoir » : il s'accorde avec le COD **seulement
> s'il est placé avant** (*les pommes que j'ai mangées*).

> [!question] Révision
> - Imparfait vs passé composé ? → décor/durée vs action ponctuelle.
> - Quand accorder le participe avec « avoir » ? → si le COD est placé avant.
""")

add("langues_anglais-vocabulaire-pro", r"""
# Anglais professionnel : vocabulaire clé

> [!abstract] En bref
> L'anglais pro repose sur des **formules récurrentes** (mails, réunions, présentations)
> plus que sur un vocabulaire vaste. Quelques structures bien maîtrisées suffisent.

## 1. Emails

| Intention | Formule |
|-----------|---------|
| Ouvrir | *I hope this email finds you well* |
| Demander | *Could you please…?* |
| Joindre | *Please find attached…* |
| Relancer | *I'm following up on…* |
| Clôturer | *Best regards / Kind regards* |

## 2. Réunions

```mermaid
flowchart LR
  A[Open · Let's get started] --> B[Discuss · Regarding..., To clarify...]
  B --> C[Decide · We agreed that...]
  C --> D[Close · To sum up, action items]
```

- *Let's circle back to…* : revenons à…
- *Let's take this offline* : on en reparle à part.
- *Action item* : tâche assignée.

## 3. Registre

> [!tip] Politesse = modaux
> L'anglais pro adoucit avec **could / would / may** : *Would you mind…?* est bien
> plus poli que *Do you want…?*. Le conditionnel rend la demande courtoise.

> [!warning] Faux-ami
> *Actually* ≠ « actuellement » (= *currently*). *Actually* signifie « en fait ».

> [!question] Révision
> - « Veuillez trouver ci-joint » ? → *Please find attached*.
> - Traduction de *actually* ? → « en fait », pas « actuellement ».
""")

add("cuisine_techniques-de-base", r"""
# Techniques de cuisine de base

> [!abstract] En bref
> Quelques techniques fondamentales couvrent l'essentiel de la cuisine : maîtriser
> la **cuisson** (sèche vs humide), l'assaisonnement et les découpes débloque la
> plupart des recettes.

## 1. Modes de cuisson

```mermaid
flowchart TD
  A[Cuisson] --> B[Sèche : rôtir, sauter, griller]
  A --> C[Humide : bouillir, pocher, vapeur]
  A --> D[Mixte : braiser, ragoût]
```

| Technique | Principe | Usage |
|-----------|----------|-------|
| Saisir | Forte chaleur, croûte | Viandes (réaction de Maillard) |
| Pocher | Liquide frémissant | Œufs, poisson |
| Braiser | Saisir + mijoter couvert | Viandes dures |
| Émulsionner | Lier gras + liquide | Mayonnaise, vinaigrette |

## 2. La réaction de Maillard

> [!tip] Le secret du goût
> À haute température, sucres et protéines brunissent et créent des arômes : c'est
> la **réaction de Maillard** (croûte du pain, viande grillée). Pas de Maillard dans
> l'eau bouillante (plafonne à 100 °C) → aliment fade.

## 3. Assaisonnement

Saler **en cours** de cuisson (pas qu'à la fin), goûter, équilibrer
acide/gras/salé/sucré. L'acide (citron, vinaigre) réveille un plat plat.

> [!warning] Piège classique
> Surcharger la poêle fait chuter la température → l'aliment **bout** au lieu de
> saisir. Cuire en plusieurs fois.

> [!question] Révision
> - Qu'est-ce que la réaction de Maillard ? → brunissement aromatique à haute T°.
> - Pourquoi ne pas surcharger la poêle ? → la T° chute, ça bout au lieu de saisir.
""")

add("eco_epargne-et-interets", r"""
# Épargne et intérêts

> [!abstract] En bref
> Épargner, c'est mettre de l'argent de côté qui peut produire des **intérêts**.
> La force décisive sur le long terme : les **intérêts composés** (les intérêts
> qui génèrent eux-mêmes des intérêts).

## 1. Simple vs composé

```mermaid
flowchart LR
  A[Capital] --> B[Intérêts simples · sur le capital seul]
  A --> C[Intérêts composés · sur capital + intérêts accumulés]
  C --> D[Croissance exponentielle]
```

| Type | Calcul | Effet |
|------|--------|-------|
| Simple | intérêt sur le capital initial | linéaire |
| Composé | intérêt sur capital + intérêts | exponentiel |

## 2. La règle des 72

> [!tip] Doublement rapide
> Pour estimer en combien d'années un capital double : **72 / taux**. À 6 %/an →
> 72/6 = **12 ans** pour doubler. Outil de calcul mental redoutable.

## 3. Inflation : l'ennemi silencieux

Un rendement de 2 % avec une inflation de 3 % = **perte de pouvoir d'achat**. Il
faut comparer le taux *réel* (rendement − inflation), pas le taux affiché.

> [!warning] Piège classique
> Laisser dormir de l'argent « en sécurité » non rémunéré, c'est perdre face à
> l'inflation. La sécurité a un coût.

> [!question] Révision
> - À 8 %/an, en combien d'années double le capital ? → ~9 ans (72/8).
> - Pourquoi comparer au taux réel ? → pour tenir compte de l'inflation.
""")

add("eco_pib-et-croissance", r"""
# PIB et croissance

> [!abstract] En bref
> Le **PIB** (produit intérieur brut) mesure la valeur des biens et services
> produits dans un pays sur un an. Sa variation = la **croissance** économique.

## 1. Trois façons de le mesurer

```mermaid
flowchart TD
  A[PIB] --> B[Production : valeur ajoutée]
  A --> C[Dépense : conso + invest + public + exports nets]
  A --> D[Revenu : salaires + profits + impôts]
```

Les trois approches donnent le même total : c'est une identité comptable.

## 2. Croissance

| Notion | Sens |
|--------|------|
| Croissance nominale | Inclut la hausse des prix |
| Croissance réelle | Corrigée de l'inflation (la « vraie ») |
| Récession | 2 trimestres consécutifs de recul |
| PIB/habitant | Indicateur de niveau de vie moyen |

## 3. Limites du PIB

> [!warning] Piège classique
> Le PIB ne mesure ni le **bien-être**, ni les **inégalités**, ni l'environnement.
> Une marée noire dépolluée *augmente* le PIB. D'où des indicateurs complémentaires (IDH).

> [!tip] À retenir
> Toujours raisonner en croissance **réelle** : +5 % nominal avec 4 % d'inflation
> = à peine +1 % de richesse réelle.

> [!question] Révision
> - Définition d'une récession technique ? → 2 trimestres consécutifs de recul du PIB.
> - Pourquoi le PIB est-il critiqué ? → ignore bien-être, inégalités, environnement.
""")

add("sante_systeme-immunitaire", r"""
# Le système immunitaire

> [!abstract] En bref
> Le système immunitaire est la **défense de l'organisme** contre les agents
> pathogènes. Deux lignes complémentaires : l'immunité innée (rapide, générale) et
> adaptative (lente, spécifique, mémoire).

## 1. Deux lignes de défense

```mermaid
flowchart LR
  A[Pathogène] --> B[Innée · barrières + phagocytes · immédiate]
  B --> C[Adaptative · lymphocytes B et T · spécifique]
  C --> D[Mémoire immunitaire]
```

| Immunité | Vitesse | Spécificité | Mémoire |
|----------|---------|-------------|---------|
| Innée | Immédiate | Générale | Non |
| Adaptative | Quelques jours | Ciblée | Oui |

## 2. Les acteurs

- **Phagocytes** (macrophages) : « mangent » les intrus.
- **Lymphocytes B** : produisent les **anticorps**.
- **Lymphocytes T** : détruisent les cellules infectées, coordonnent.

## 3. Vaccination

> [!tip] Le principe du vaccin
> On présente au corps une forme inoffensive du pathogène. L'immunité adaptative
> crée des cellules **mémoire** : lors d'une vraie infection, la réponse est immédiate.

> [!warning] Piège classique
> L'immunité innée n'est pas « inutile » : elle gère 99 % des agressions sans qu'on
> tombe malade, et déclenche l'adaptative. Les deux travaillent ensemble.

> [!question] Révision
> - Quelle immunité a une mémoire ? → l'adaptative.
> - Qui produit les anticorps ? → les lymphocytes B.
""")

add("psycho_memoire-apprentissage", r"""
# Mémoire et apprentissage

> [!abstract] En bref
> La mémoire n'est pas un disque dur : c'est un système reconstructif à plusieurs
> étages. Bien apprendre, c'est exploiter ses mécanismes — répétition espacée et
> rappel actif en tête.

## 1. Les types de mémoire

```mermaid
flowchart LR
  A[Sensorielle · <1 s] --> B[Court terme / travail · ~20 s, 7 items]
  B -->|consolidation| C[Long terme · quasi illimitée]
```

| Mémoire | Durée | Capacité |
|---------|-------|----------|
| Sensorielle | <1 s | énorme, fugace |
| Court terme | ~20 s | ~7 éléments |
| Long terme | années | quasi illimitée |

## 2. Les deux leviers qui marchent

> [!tip] Les techniques prouvées
> - **Rappel actif** : se tester (flashcards) > relire. L'effort de récupération
>   ancre le souvenir.
> - **Répétition espacée** : réviser à intervalles croissants (J+1, J+3, J+7…) bat
>   le bachotage massif.

## 3. La courbe de l'oubli (Ebbinghaus)

On oublie ~50 % d'une info en quelques jours sans révision. Chaque rappel
**aplatit** la courbe : on oublie de moins en moins vite.

> [!warning] Piège classique
> Relire et surligner donnent une **illusion de maîtrise** : c'est fluide donc on
> croit savoir. Le vrai test, c'est de restituer sans le support.

> [!question] Révision
> - Capacité de la mémoire de travail ? → ~7 éléments.
> - Technique la plus efficace ? → rappel actif + répétition espacée.
""")

def main():
    n = 0
    for name, body in FICHES.items():
        p = UP / name
        if not p.exists():
            print(f"!! introuvable : {name}"); continue
        p.write_text(body, encoding="utf-8"); n += 1
        print(f"ok  {name}  ({len(body.splitlines())} l.)")
    print(f"=== {n} fiches enrichies ===")

if __name__ == "__main__":
    main()
