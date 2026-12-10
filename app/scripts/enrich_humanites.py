#!/usr/bin/env python3
"""Passe 2 — humanités. Réécrit les .md servis depuis uploads/."""
from pathlib import Path
UP = Path(__file__).resolve().parent.parent / "demo-content"
SUF = "-babbusteam_2026-06_v1.md"
FICHES = {}
def add(slug, body): FICHES[slug + SUF] = body.strip() + "\n"

add("histoire_seconde-guerre-mondiale", r"""
# La Seconde Guerre mondiale (1939-1945)

> [!abstract] En bref
> Conflit le plus meurtrier de l'histoire (~60 millions de morts). Oppose les
> **Alliés** aux **forces de l'Axe**. Marqué par la guerre totale, la Shoah et
> l'entrée dans l'ère atomique.

## 1. Les phases

```mermaid
flowchart LR
  A[1939 · Invasion Pologne] --> B[1940 · Chute France]
  B --> C[1941 · URSS et Pearl Harbor]
  C --> D[1942-43 · Stalingrad, tournant]
  D --> E[1944 · Débarquement]
  E --> F[1945 · Capitulations]
```

## 2. Les camps

| Alliés | Axe |
|--------|-----|
| Royaume-Uni, URSS, États-Unis, France | Allemagne nazie, Italie, Japon |

## 3. Dates clés

| Date | Événement |
|------|-----------|
| 1 sept. 1939 | Invasion de la Pologne, déclenchement |
| 7 déc. 1941 | Pearl Harbor → entrée des USA |
| fév. 1943 | Stalingrad : recul allemand à l'Est |
| 6 juin 1944 | Débarquement de Normandie |
| 8 mai 1945 | Capitulation allemande |
| août 1945 | Hiroshima et Nagasaki → reddition japonaise |

> [!warning] Piège classique
> La guerre se joue sur **plusieurs fronts simultanés** (Europe de l'Ouest, front
> de l'Est, Pacifique, Afrique). Le front de l'Est a concentré l'essentiel des
> pertes humaines, souvent sous-estimé.

> [!important] Héritage
> Création de l'ONU (1945), procès de Nuremberg, partition du monde en deux blocs :
> matrice de la Guerre froide.

> [!question] Révision
> - Quel événement fait entrer les USA en guerre ? → Pearl Harbor (déc. 1941).
> - Quel front concentre le plus de pertes ? → le front de l'Est.
""")

add("histoire_guerre-froide", r"""
# La Guerre froide (1947-1991)

> [!abstract] En bref
> Affrontement indirect entre deux superpuissances — **USA** (bloc capitaliste) et
> **URSS** (bloc communiste) — sans guerre directe, mais par dissuasion nucléaire,
> conflits périphériques et propagande.

## 1. Un monde bipolaire

```mermaid
flowchart LR
  A[Bloc Ouest · USA · OTAN] -->|Rideau de fer| B[Bloc Est · URSS · Pacte de Varsovie]
```

> [!tip] L'expression « guerre froide »
> « Froide » car jamais d'affrontement militaire direct entre les deux grands : la
> dissuasion nucléaire rendait la guerre « chaude » suicidaire (équilibre de la terreur).

## 2. Crises majeures

| Crise | Année | Enjeu |
|-------|-------|-------|
| Blocus de Berlin | 1948-49 | Contrôle de l'ex-capitale |
| Guerre de Corée | 1950-53 | Conflit par procuration |
| Crise de Cuba | 1962 | Risque nucléaire maximal |
| Guerre du Vietnam | 1955-75 | Enlisement américain |

## 3. La fin

Détente, course aux armements, puis effondrement du bloc soviétique : **chute du
mur de Berlin (1989)**, dislocation de l'URSS (**1991**).

> [!warning] Piège classique
> Ce n'est pas « la paix » : des millions de morts dans les conflits périphériques
> (Corée, Vietnam, Afghanistan). « Froide » qualifie seulement l'absence d'affrontement *direct*.

> [!question] Révision
> - Pourquoi « froide » ? → pas d'affrontement militaire direct entre USA et URSS.
> - Symbole de la fin ? → chute du mur de Berlin (1989).
""")

add("histoire_moyen-age-feodalite", r"""
# Le Moyen Âge et la féodalité

> [!abstract] En bref
> Période de ~1000 ans (Ve-XVe s.) en Europe, structurée par la **féodalité** :
> un système de liens personnels où la terre (le fief) s'échange contre fidélité
> et service militaire.

## 1. La pyramide féodale

```mermaid
flowchart TD
  A[Roi] --> B[Grands seigneurs]
  B --> C[Vassaux / chevaliers]
  C --> D[Paysans · serfs]
```

> [!tip] Le contrat vassalique
> Le **suzerain** donne un fief et protection. Le **vassal** prête hommage et doit
> aide militaire et conseil. Un lien d'homme à homme, pas un salaire.

## 2. Les trois ordres

| Ordre | Rôle |
|-------|------|
| Ceux qui prient | Clergé |
| Ceux qui combattent | Noblesse / chevaliers |
| Ceux qui travaillent | Paysans (majorité) |

## 3. Repères

- **Haut Moyen Âge** (Ve-Xe) : après la chute de Rome, royaumes barbares.
- **Moyen Âge central** (XIe-XIIIe) : essor des villes, cathédrales, croisades.
- **Bas Moyen Âge** (XIVe-XVe) : peste noire, guerre de Cent Ans.

> [!warning] Piège classique
> Le Moyen Âge n'est pas « mille ans d'obscurantisme » : universités, gothique,
> innovations agricoles. Le mythe des « âges sombres » est une simplification.

> [!question] Révision
> - Qu'échange-t-on dans le lien vassalique ? → un fief contre fidélité et service.
> - Quels sont les trois ordres ? → clergé, noblesse, paysans.
""")

add("geo_climats-du-monde", r"""
# Les climats du monde

> [!abstract] En bref
> Le climat = les conditions météo moyennes d'une région sur le long terme. Il
> dépend surtout de la **latitude**, de l'altitude, de la proximité de l'océan et
> des courants marins.

## 1. Les grandes zones climatiques

```mermaid
flowchart LR
  A[Équateur · chaud humide] --> B[Tropiques · saison sèche/humide]
  B --> C[Tempéré · 4 saisons]
  C --> D[Polaire · froid permanent]
```

| Climat | Localisation | Caractère |
|--------|--------------|-----------|
| Équatorial | Autour de l'équateur | Chaud, pluvieux toute l'année |
| Tropical | Entre tropiques | Saison sèche / humide |
| Désertique | ~30° de latitude | Aride, forte amplitude |
| Tempéré | Latitudes moyennes | Quatre saisons marquées |
| Polaire | Pôles | Froid extrême, gel permanent |

## 2. Les facteurs

- **Latitude** : plus on s'éloigne de l'équateur, moins le soleil chauffe (rayons obliques).
- **Altitude** : -6 °C environ par 1000 m de montée.
- **Océanité** : la mer adoucit (été frais, hiver doux) ; l'intérieur des terres a de forts écarts.
- **Courants marins** : le Gulf Stream réchauffe l'Europe de l'Ouest.

> [!warning] Piège classique
> Ne pas confondre **météo** (état du temps à l'instant t) et **climat** (moyennes
> sur ≥ 30 ans). « Il fait froid aujourd'hui » ne dit rien du climat.

> [!question] Révision
> - Facteur n°1 du climat ? → la latitude.
> - Météo vs climat ? → instantané vs moyenne sur des décennies.
""")

add("geo_tectonique-des-plaques", r"""
# La tectonique des plaques

> [!abstract] En bref
> La surface terrestre est fragmentée en **plaques rigides** qui flottent et se
> déplacent (quelques cm/an) sur le manteau visqueux. Leurs frontières expliquent
> séismes, volcans et reliefs.

## 1. Trois types de frontières

```mermaid
flowchart LR
  A[Divergente · plaques s'écartent] --> B[Dorsales océaniques]
  C[Convergente · plaques se heurtent] --> D[Montagnes, subduction, séismes]
  E[Transformante · plaques glissent] --> F[Failles : ex. San Andreas]
```

| Frontière | Mouvement | Conséquence |
|-----------|-----------|-------------|
| Divergente | écartement | création de croûte (dorsale) |
| Convergente | collision | chaîne de montagnes / subduction |
| Transformante | glissement latéral | failles, séismes |

## 2. Le moteur

La chaleur interne crée des **courants de convection** dans le manteau : la
matière chaude monte, refroidit, redescend — entraînant les plaques comme un tapis roulant.

## 3. Conséquences observables

- **Himalaya** : collision Inde / Asie (convergence).
- **Ceinture de feu du Pacifique** : 80 % des séismes mondiaux (subductions).
- **Dérive des continents** : l'Atlantique s'élargit de ~2 cm/an.

> [!tip] Analogie
> Les plaques sont comme des radeaux sur une eau qui bout lentement : c'est la
> convection sous eux qui les fait dériver.

> [!question] Révision
> - Qu'est-ce qui anime les plaques ? → la convection du manteau.
> - Que crée une frontière convergente ? → montagnes / subduction / séismes.
""")

add("philo_courants-philosophiques", r"""
# Les grands courants philosophiques

> [!abstract] En bref
> La philosophie occidentale se structure autour de questions récurrentes — la
> connaissance, l'être, le bien — abordées par de grandes écoles qui se répondent
> à travers les siècles.

## 1. Frise des courants

```mermaid
flowchart LR
  A[Antiquité · Platon, Aristote] --> B[Médiévale · foi et raison]
  B --> C[Rationalisme vs Empirisme]
  C --> D[Lumières · raison, liberté]
  D --> E[Existentialisme · liberté, sens]
```

## 2. Repères majeurs

| Courant | Idée centrale | Figure |
|---------|---------------|--------|
| Rationalisme | La raison est source de vérité | Descartes |
| Empirisme | Toute connaissance vient des sens | Locke, Hume |
| Idéalisme | La réalité est structurée par l'esprit | Kant, Hegel |
| Existentialisme | « L'existence précède l'essence » | Sartre |
| Stoïcisme | Distinguer ce qui dépend de nous | Épictète |

## 3. Trois grandes questions

- **Métaphysique** : qu'est-ce qui existe vraiment ?
- **Épistémologie** : que puis-je connaître, et comment ?
- **Éthique** : comment dois-je agir ?

> [!warning] Piège classique
> Les courants ne se « remplacent » pas comme des théories scientifiques : ils
> dialoguent. Le stoïcisme antique reste pertinent aujourd'hui.

> [!question] Révision
> - Empirisme vs rationalisme ? → connaissance par les sens vs par la raison.
> - Formule de Sartre ? → « l'existence précède l'essence ».
""")

add("philo_ethique-morale", r"""
# Éthique et morale

> [!abstract] En bref
> L'éthique étudie ce qui fait qu'une action est **bonne ou juste**. Trois grandes
> familles de réponses s'opposent : conséquences, devoirs, ou vertus.

## 1. Les trois grands cadres

```mermaid
flowchart TD
  A[Comment agir bien ?] --> B[Conséquentialisme : juger par les résultats]
  A --> C[Déontologie : juger par le respect du devoir]
  A --> D[Éthique des vertus : juger par le caractère]
```

| Cadre | Critère | Figure |
|-------|---------|--------|
| Conséquentialisme | Maximiser le bien-être total | Mill (utilitarisme) |
| Déontologie | Respecter des règles/devoirs | Kant |
| Vertus | Cultiver un bon caractère | Aristote |

## 2. Le dilemme du tramway

Sacrifier 1 personne pour en sauver 5 ? Le conséquentialiste dit oui (bilan), le
déontologue refuse (on n'utilise pas autrui comme moyen). Un même cas, deux verdicts.

> [!tip] Morale vs éthique
> Souvent : la **morale** = les règles concrètes d'une société ; l'**éthique** = la
> réflexion critique sur ces règles. La frontière reste discutée.

> [!warning] Piège classique
> « C'est subjectif donc tout se vaut » est un raccourci : l'éthique cherche
> justement des critères pour arbitrer entre positions.

> [!question] Révision
> - Critère de l'utilitarisme ? → maximiser le bien-être global.
> - Position de Kant sur le tramway ? → refus d'utiliser une personne comme moyen.
""")

add("droit_droits-fondamentaux", r"""
# Les droits fondamentaux

> [!abstract] En bref
> Droits inhérents à toute personne, protégés au plus haut niveau juridique
> (Constitution, traités). Ils limitent le pouvoir de l'État et garantissent la
> dignité humaine.

## 1. Trois générations de droits

```mermaid
flowchart LR
  A[1re génération · libertés civiles et politiques] --> B[2e · droits économiques et sociaux]
  B --> C[3e · droits de solidarité : environnement]
```

| Génération | Exemples |
|------------|----------|
| Civils et politiques | Liberté d'expression, vote, sûreté |
| Économiques et sociaux | Droit au travail, à la santé, à l'éducation |
| Solidarité | Environnement sain, paix, développement |

## 2. Sources en France

- **DDHC 1789** : socle des libertés.
- **Préambule de 1946** : droits sociaux.
- **CEDH** (Convention européenne) : contrôle par la Cour de Strasbourg.
- **Bloc de constitutionnalité** : ce que contrôle le Conseil constitutionnel.

> [!warning] Piège classique
> Les droits fondamentaux ne sont pas tous **absolus** : beaucoup peuvent être
> limités s'il existe un motif légitime et une mesure proportionnée (ex. liberté
> d'expression vs diffamation).

> [!question] Révision
> - Texte fondateur de 1789 ? → la DDHC.
> - Les droits fondamentaux sont-ils absolus ? → non, souvent encadrés/proportionnés.
""")

add("droit_organisation-justice-france", r"""
# L'organisation de la justice en France

> [!abstract] En bref
> La justice française se divise en deux **ordres** : judiciaire (litiges entre
> personnes, infractions) et administratif (litiges avec l'administration). Une
> juridiction suprême coiffe chacun.

## 1. Les deux ordres

```mermaid
flowchart TD
  A[Justice] --> B[Ordre judiciaire]
  A --> C[Ordre administratif]
  B --> D[Civil : litiges privés]
  B --> E[Pénal : infractions]
  B --> F[Cassation : Cour de cassation]
  C --> G[Tribunal administratif]
  C --> H[Conseil d'État]
```

## 2. Judiciaire : civil vs pénal

| Branche | Objet | Sanction |
|---------|-------|----------|
| Civil | Conflits entre particuliers | Réparation (dommages-intérêts) |
| Pénal | Infractions à la loi | Peine (amende, prison) |

Degrés : 1re instance → **appel** (réexamen complet) → **cassation** (contrôle du
droit seulement, pas des faits).

## 3. Principes garants

- **Présomption d'innocence**, droit à un procès équitable.
- **Double degré de juridiction** (pouvoir faire appel).
- **Indépendance** des juges.

> [!warning] Piège classique
> La Cour de cassation ne rejuge **pas les faits** : elle vérifie que le droit a été
> correctement appliqué. Elle peut « casser » et renvoyer devant une autre cour.

> [!question] Révision
> - Quels sont les deux ordres ? → judiciaire et administratif.
> - Que contrôle la cassation ? → l'application du droit, pas les faits.
""")

add("geopolitique_onu-organisations", r"""
# L'ONU et les organisations internationales

> [!abstract] En bref
> L'**ONU** (1945) vise à maintenir la paix et coopérer entre États. Elle s'appuie
> sur des organes principaux et une galaxie d'agences spécialisées.

## 1. Organes principaux

```mermaid
flowchart TD
  A[ONU] --> B[Assemblée générale · 193 États]
  A --> C[Conseil de sécurité · 15 membres]
  A --> D[Secrétariat]
  A --> E[Cour internationale de Justice]
  C --> F[5 membres permanents avec droit de veto]
```

| Organe | Rôle |
|--------|------|
| Assemblée générale | Débat, recommandations (1 État = 1 voix) |
| Conseil de sécurité | Paix et sécurité, décisions contraignantes |
| CIJ | Règle les différends entre États |

## 2. Le droit de veto

Les **5 permanents** (USA, Russie, Chine, France, Royaume-Uni) peuvent bloquer
toute résolution du Conseil de sécurité — source fréquente de paralysie.

## 3. Quelques agences

OMS (santé), UNESCO (éducation/culture), UNICEF (enfance), FMI / Banque mondiale
(économie, hors ONU mais liées).

> [!warning] Piège classique
> L'Assemblée générale ne « décide » pas grand-chose de contraignant : le vrai
> pouvoir de coercition est au Conseil de sécurité, lui-même bridé par le veto.

> [!question] Révision
> - Combien de membres permanents au Conseil de sécurité ? → 5, avec droit de veto.
> - Quel organe a un pouvoir contraignant ? → le Conseil de sécurité.
""")

add("mythologie_mythologie-grecque", r"""
# La mythologie grecque

> [!abstract] En bref
> Ensemble de récits expliquant le monde, les dieux et les héros grecs. Un panthéon
> hiérarchisé au sommet duquel règnent les **douze Olympiens**, présidés par Zeus.

## 1. Le panthéon olympien

```mermaid
flowchart TD
  A[Zeus · roi des dieux, ciel] --> B[Poséidon · mers]
  A --> C[Hadès · enfers]
  A --> D[Athéna · sagesse, guerre]
  A --> E[Apollon · arts, soleil]
  A --> F[Aphrodite · amour]
```

| Dieu | Domaine | Équivalent romain |
|------|---------|-------------------|
| Zeus | Ciel, foudre | Jupiter |
| Poséidon | Mers | Neptune |
| Hadès | Monde des morts | Pluton |
| Athéna | Sagesse, stratégie | Minerve |
| Arès | Guerre | Mars |

## 2. Héros et récits

- **Héraclès** : les douze travaux.
- **Ulysse** : l'Odyssée, le retour semé d'épreuves.
- **Thésée** : le Minotaure et le labyrinthe.

## 3. Fonction des mythes

Expliquer les phénomènes (orages = colère de Zeus), fonder la morale, transmettre
des modèles de courage ou d'hubris (la démesure punie).

> [!tip] Hubris
> Notion centrale : l'**hubris** est l'orgueil démesuré qui défie les dieux ; il
> appelle inévitablement la **némésis** (la juste punition). Moteur de nombreuses tragédies.

> [!question] Révision
> - Qui règne sur les Olympiens ? → Zeus.
> - Qu'est-ce que l'hubris ? → la démesure orgueilleuse, punie par les dieux.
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
