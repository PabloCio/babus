#!/usr/bin/env python3
"""Régénère mes 8 PDF (babbusteam_2026-06) avec un contenu bien plus fourni.
Réutilise render_pdf de build_content_extra (reflow paragraphe propre).
Pas de tableau/callout/mermaid : ils ne rendent pas en PDF -> prose + puces + récap.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_content_extra import render_pdf  # noqa: E402

UP = Path(__file__).resolve().parent.parent / "demo-content"
SUF = "-babbusteam_2026-06_v1.pdf"

PDFS = {}  # slug -> (titre, body)
def add(slug, titre, body): PDFS[slug] = (titre, body.strip())

add("histoire_egypte-ancienne", "L'Égypte ancienne", """
# L'Égypte ancienne

Civilisation née le long du Nil il y a plus de 5000 ans, l'Égypte ancienne a duré près de trois millénaires. Sa stabilité tient à un facteur géographique majeur : le Nil et ses crues annuelles, qui déposaient un limon fertile et permettaient une agriculture abondante dans un désert hostile.

## Le don du Nil

Sans le Nil, pas d'Égypte. Le fleuve servait à la fois d'axe d'irrigation, de voie de transport et de calendrier. La crue d'été (akhet) inondait les champs, la décrue (peret) permettait les semailles, et la saison sèche (chemou) la récolte. L'administration égyptienne s'est largement construite autour de la gestion de l'eau et des récoltes.

## Une société hiérarchisée

- Le pharaon : roi-dieu, garant de l'ordre cosmique (la Maât).
- Les prêtres et scribes : administration, religion, écriture.
- Les artisans, paysans et ouvriers : la base productive.
Le pouvoir était centralisé et sacralisé : le pharaon faisait le lien entre les dieux et les hommes.

## Religion et au-delà

Les Égyptiens étaient polythéistes (Rê le soleil, Osiris des morts, Isis, Anubis). La croyance en une vie après la mort explique les pratiques de momification et les tombeaux monumentaux : pyramides de l'Ancien Empire, hypogées de la Vallée des Rois plus tard.

## Écriture et savoirs

Les hiéroglyphes, déchiffrés par Champollion en 1822 grâce à la pierre de Rosette, notaient une langue à la fois figurative et phonétique. Les Égyptiens maîtrisaient une géométrie pratique (arpentage après les crues), un calendrier solaire et une médecine avancée pour l'époque.

## Grandes périodes

- Ancien Empire (~2700-2200 av. J.-C.) : âge des grandes pyramides.
- Moyen Empire : réunification et essor culturel.
- Nouvel Empire (~1550-1070) : apogée militaire et monumentale (Ramsès II).

## À retenir

L'Égypte ancienne illustre comment une contrainte naturelle (le désert) transformée par une ressource (le Nil) peut fonder une civilisation durable, centralisée et profondément religieuse. Son héritage : l'écriture, l'architecture monumentale et une vision de l'au-delà qui fascine encore.
""")

add("bio_photosynthese", "La photosynthèse", """
# La photosynthèse

La photosynthèse est le processus par lequel les plantes, les algues et certaines bactéries convertissent l'énergie lumineuse en énergie chimique. C'est la base de presque toutes les chaînes alimentaires et la principale source d'oxygène de l'atmosphère.

## L'équation globale

6 CO2 + 6 H2O + lumière donnent C6H12O6 (glucose) + 6 O2. Autrement dit, la plante capte du dioxyde de carbone et de l'eau, et grâce à la lumière, fabrique du sucre en rejetant de l'oxygène.

## Où et comment

Tout se passe dans les chloroplastes, organites contenant la chlorophylle, le pigment vert qui absorbe la lumière (surtout le rouge et le bleu, d'où la couleur verte réfléchie). Le processus se déroule en deux phases :

- Phase claire (dépendante de la lumière) : la lumière scinde l'eau, libère l'oxygène et produit de l'énergie chimique transportable (ATP, NADPH).
- Phase sombre (cycle de Calvin) : cette énergie sert à fixer le CO2 et à fabriquer le glucose, sans besoin direct de lumière.

## Un échange inverse de la respiration

La photosynthèse consomme le CO2 et produit l'O2 ; la respiration cellulaire fait l'inverse. Les deux processus forment un cycle qui équilibre les gaz de la biosphère. Une plante respire en permanence mais ne photosynthétise qu'à la lumière.

## Importance planétaire

- Source d'oxygène : l'essentiel de l'O2 atmosphérique vient de la photosynthèse (océans inclus, via le phytoplancton).
- Puits de carbone : elle retire du CO2 de l'atmosphère, rôle clé face au réchauffement.
- Base alimentaire : producteurs primaires nourrissant tous les autres maillons.

## Piège courant

La plante ne se nourrit pas « du sol » : sa matière (le glucose, donc le carbone) vient majoritairement du CO2 de l'air, pas de la terre. Le sol fournit surtout l'eau et des minéraux.

## À retenir

La photosynthèse transforme lumière + CO2 + eau en sucre + oxygène. Elle alimente la vie et régule le climat : sans elle, ni nourriture, ni air respirable.
""")

add("physique_thermodynamique", "La thermodynamique", """
# La thermodynamique

La thermodynamique étudie les échanges d'énergie sous forme de chaleur et de travail. Elle décrit comment l'énergie se transforme, se conserve et se dégrade, des moteurs aux réfrigérateurs jusqu'à l'Univers entier.

## Les notions de base

- Système : la portion d'univers étudiée (un gaz, un moteur).
- Chaleur (Q) : transfert d'énergie dû à une différence de température.
- Travail (W) : énergie échangée par une force (un piston qui pousse).
- Température : mesure de l'agitation moyenne des particules.

## Le premier principe : conservation

L'énergie d'un système isolé se conserve : sa variation d'énergie interne égale la chaleur reçue moins le travail fourni. Rien ne se perd, tout se transforme. C'est l'impossibilité du mouvement perpétuel de première espèce (créer de l'énergie à partir de rien).

## Le second principe : la flèche du temps

La chaleur va spontanément du chaud vers le froid, jamais l'inverse sans apport d'énergie. On quantifie ce sens privilégié par l'entropie, qui mesure le désordre : dans un système isolé, l'entropie ne peut qu'augmenter ou rester constante.

- Conséquence : aucune machine thermique n'a un rendement de 100 %, une partie de l'énergie est toujours dissipée en chaleur inutilisable.
- Analogie : on peut mélanger du café et du lait sans effort, mais jamais les re-séparer spontanément.

## Applications

- Moteur thermique : convertit de la chaleur en travail (voiture, centrale).
- Réfrigérateur / pompe à chaleur : déplacent de la chaleur en consommant du travail.
- Rendement de Carnot : limite théorique maximale fixée par les températures source et froide.

## Piège courant

Chaleur et température ne sont pas la même chose : la température est l'agitation moyenne, la chaleur est une quantité d'énergie transférée. Une étincelle est très chaude (haute T) mais transfère peu de chaleur.

## À retenir

Premier principe : l'énergie se conserve. Second principe : elle se dégrade (entropie croissante), ce qui donne au temps un sens et interdit les machines parfaites.
""")

add("maths_equation-second-degre", "L'équation du second degré", """
# L'équation du second degré

Une équation du second degré s'écrit sous la forme a x² + b x + c = 0, avec a différent de 0. Résoudre, c'est trouver les valeurs de x (les racines) qui annulent l'expression. C'est un outil omniprésent en physique, en géométrie et en optimisation.

## Le discriminant

La méthode générale repose sur le discriminant : delta = b² − 4 a c. Son signe indique le nombre de solutions :

- delta supérieur à 0 : deux racines réelles distinctes.
- delta égal à 0 : une racine double.
- delta inférieur à 0 : aucune racine réelle (deux racines complexes).

## Les formules des racines

Quand delta est positif ou nul, les solutions sont :
x = (−b − racine de delta) / (2 a) et x = (−b + racine de delta) / (2 a).

Exemple : pour x² − 5 x + 6 = 0, on a delta = 25 − 24 = 1, donc x = (5 − 1)/2 = 2 et x = (5 + 1)/2 = 3.

## Forme factorisée et forme canonique

- Factorisée : a (x − x1)(x − x2), pratique pour lire les racines directement.
- Canonique : a (x − alpha)² + beta, qui révèle le sommet de la parabole (alpha, beta).

## Interprétation graphique

La courbe de a x² + b x + c est une parabole. Les racines sont les points où elle croise l'axe des abscisses. Le signe de a donne le sens (a positif : branches vers le haut). Le sommet correspond à l'extremum (minimum ou maximum) de la fonction.

## Relations utiles (somme et produit)

La somme des racines vaut −b/a et leur produit c/a. Cela permet de vérifier ses solutions ou de retrouver une équation à partir de ses racines.

## Piège courant

Ne jamais oublier de calculer delta avant d'appliquer les formules, et vérifier que a n'est pas nul (sinon l'équation est du premier degré). Un signe négatif de delta signifie pas de solution réelle, pas une erreur de calcul.

## À retenir

Tout passe par le discriminant : son signe décide du nombre de solutions, puis les formules donnent les racines. Graphiquement, on cherche où la parabole coupe l'axe des x.
""")

add("eco_budget-personnel", "Gérer un budget personnel", """
# Gérer un budget personnel

Un budget personnel est un plan qui compare ce qu'on gagne et ce qu'on dépense, afin de garder le contrôle de ses finances, éviter les dettes et se constituer une épargne. C'est l'outil de base de l'autonomie financière.

## Le principe : revenus moins dépenses

L'équation fondamentale est simple : revenus − dépenses = capacité d'épargne. Si elle est négative, on s'endette ; si elle est positive, on peut épargner et investir. Tout l'enjeu est de connaître précisément ses flux.

## Catégoriser ses dépenses

- Dépenses fixes : loyer, abonnements, assurances, crédits. Prévisibles, difficiles à réduire à court terme.
- Dépenses variables : alimentation, loisirs, sorties. Plus flexibles, premier levier d'ajustement.
- Dépenses exceptionnelles : réparations, santé, cadeaux. À anticiper via une réserve.

## La règle 50/30/20

Une répartition simple et éprouvée : 50 % du revenu aux besoins essentiels, 30 % aux envies, 20 % à l'épargne et au remboursement de dettes. C'est un repère à adapter, pas une règle rigide.

## Construire une épargne de précaution

Objectif prioritaire : mettre de côté l'équivalent de 3 à 6 mois de dépenses, sur un support disponible et sans risque (livret). Cette réserve absorbe les imprévus sans recourir au crédit coûteux.

## Bonnes pratiques

- Suivre ses dépenses (appli, tableur) au moins quelques mois pour voir la réalité.
- Automatiser l'épargne en début de mois (se payer soi-même d'abord).
- Distinguer besoin et envie avant chaque achat important.
- Se méfier des crédits à la consommation et des découverts, très onéreux.

## Piège courant

Les petites dépenses récurrentes (abonnements oubliés, cafés quotidiens) pèsent souvent plus que les gros achats ponctuels. Les traquer libère une marge d'épargne insoupçonnée.

## À retenir

Connaître ses flux, catégoriser ses dépenses, viser une épargne de précaution et automatiser : un budget n'est pas une privation, c'est un outil de liberté et de sérénité.
""")

add("geo_demographie", "La démographie", """
# La démographie

La démographie est l'étude statistique des populations humaines : leur taille, leur structure (âge, sexe) et leur évolution dans le temps. Elle éclaire les choix de société, des retraites à l'urbanisme.

## Les moteurs de l'évolution

La variation d'une population dépend de quatre flux :
- Les naissances (natalité) et les décès (mortalité), dont la différence donne le solde naturel.
- L'immigration et l'émigration, dont la différence donne le solde migratoire.
La somme des deux soldes donne la croissance totale.

## Indicateurs clés

- Taux de natalité et de mortalité : naissances ou décès pour 1000 habitants par an.
- Indice de fécondité : nombre moyen d'enfants par femme. Le seuil de renouvellement des générations est d'environ 2,1.
- Espérance de vie : durée de vie moyenne, en hausse continue avec le progrès sanitaire.

## La transition démographique

Modèle décrivant le passage d'un régime ancien (forte natalité, forte mortalité, population stable) à un régime moderne (faible natalité, faible mortalité). Entre les deux, la mortalité baisse avant la natalité, ce qui provoque une explosion démographique temporaire. La plupart des pays développés ont achevé cette transition.

## Le vieillissement

Quand la fécondité baisse durablement sous le seuil de renouvellement et que l'espérance de vie augmente, la population vieillit : la part des seniors grimpe. Cela pose des défis de financement des retraites et de la santé, et de main-d'œuvre.

## La pyramide des âges

Représentation graphique de la répartition par âge et sexe. Sa forme raconte l'histoire d'un pays : large à la base pour une population jeune et croissante, en forme d'urne pour une population vieillissante.

## Piège courant

Une population peut continuer à croître quelques décennies même si la fécondité est tombée sous 2,1, par inertie démographique (beaucoup de personnes en âge d'avoir des enfants). L'effet est différé.

## À retenir

La démographie se résume à un bilan : solde naturel plus solde migratoire. La transition démographique et le vieillissement sont les grandes dynamiques contemporaines, lourdes de conséquences sociales.
""")

add("cinema_montage-video", "Le montage vidéo", """
# Le montage vidéo

Le montage est l'art d'assembler les plans pour construire un récit, un rythme et une émotion. C'est souvent là que se fait réellement un film : un même tournage peut donner des œuvres très différentes selon le montage.

## Le rôle du montage

- Narratif : organiser l'ordre des plans pour raconter une histoire claire.
- Rythmique : doser la durée des plans pour créer tension ou respiration.
- Émotionnel : par le rapprochement de deux images, créer un sens nouveau (effet Koulechov).
- Spatial et temporel : faire comprendre où et quand on est, ellipses comprises.

## Les types de raccords

- Cut : coupe franche, le plus courant et le plus invisible.
- Fondu enchaîné : transition douce, souvent une ellipse de temps.
- Fondu au noir : ferme une séquence, marque une rupture forte.
- Raccord dans le mouvement ou sur le regard : assure la fluidité et l'orientation du spectateur.

## La règle des 180 degrés

Pour ne pas désorienter le spectateur, la caméra reste du même côté d'une ligne imaginaire entre deux personnages. Franchir cette ligne (faux raccord) inverse les positions à l'écran et perd le public, sauf effet volontaire.

## Le rythme

Le rythme naît de la longueur des plans et de leur enchaînement. Des plans courts accélèrent (action, tension) ; des plans longs ralentissent (contemplation, émotion). Le montage doit aussi respecter la respiration des dialogues et la musique.

## Étapes pratiques

- Dérushage : trier et sélectionner les meilleures prises.
- Ours (montage brut) : poser la structure narrative.
- Montage fin : affiner les raccords et le rythme.
- Étalonnage et mixage son : harmoniser image et audio.

## Piège courant

Trop couper tue le rythme autant que pas assez. Le bon montage est invisible : il sert l'histoire sans attirer l'attention sur lui-même, sauf choix esthétique assumé.

## À retenir

Monter, c'est choisir : quel plan, quelle durée, quel raccord. Le sens et l'émotion d'un film se fabriquent dans l'assemblage, pas seulement au tournage.
""")

add("secours_gestes-premiers-secours", "Les gestes de premiers secours", """
# Les gestes de premiers secours

Connaître quelques gestes simples peut sauver une vie en attendant les secours. La règle d'or : protéger, alerter, secourir, dans cet ordre. Ces informations ne remplacent pas une formation PSC1.

## 1. Protéger

Avant tout, sécuriser les lieux pour éviter un suraccident : couper le courant, baliser, ne pas se mettre soi-même en danger. On ne devient pas une seconde victime.

## 2. Alerter

Appeler les secours : 112 (numéro européen), 15 (SAMU) ou 18 (pompiers) en France. Donner clairement : le lieu précis, la nature du problème, le nombre de victimes et leur état. Ne jamais raccrocher le premier.

## 3. Secourir : situations clés

- Hémorragie : comprimer directement la plaie avec un linge propre, allonger la victime.
- Étouffement total : 5 claques dans le dos, puis 5 compressions abdominales (manœuvre de Heimlich).
- Brûlure : refroidir à l'eau tempérée 10 à 15 minutes, ne pas percer les cloques.
- Malaise : mettre au repos, questionner, transmettre aux secours.

## La position latérale de sécurité (PLS)

Pour une victime inconsciente qui respire, la mettre sur le côté libère les voies aériennes et évite l'étouffement par la langue ou des vomissements. On surveille la respiration jusqu'à l'arrivée des secours.

## L'arrêt cardiaque : la chaîne de survie

Si la victime est inconsciente et ne respire pas : alerter, commencer immédiatement le massage cardiaque (compressions au centre du thorax, environ 100 à 120 par minute) et utiliser un défibrillateur (DAE) dès que possible. Chaque minute compte : les chances de survie chutent vite sans intervention.

## Piège courant

Ne pas déplacer une victime sans raison (risque d'aggraver une lésion à la colonne), sauf danger immédiat. Et ne jamais donner à boire à une personne inconsciente ou victime d'un malaise grave.

## À retenir

Protéger, alerter, secourir. Les gestes prioritaires : comprimer une hémorragie, PLS pour l'inconscient qui respire, massage cardiaque plus défibrillateur pour l'arrêt cardiaque. Se former (PSC1) reste le meilleur réflexe.
""")

def main():
    n = 0
    for slug, (titre, body) in PDFS.items():
        path = UP / f"{slug}{SUF}"
        if not path.exists():
            print(f"!! introuvable : {path.name}"); continue
        # render_pdf imprime déjà le titre -> retirer le H1 de tête du corps
        lines = body.splitlines()
        if lines and lines[0].lstrip().startswith("# "):
            lines = lines[1:]
            while lines and not lines[0].strip():
                lines = lines[1:]
        render_pdf(titre, "\n".join(lines), str(path))
        n += 1
        print(f"ok  {path.name}  ({len(body.split())} mots)")
    print(f"=== {n} PDF régénérés ===")

if __name__ == "__main__":
    main()
