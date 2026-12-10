# DESIGN

**Apparence et gestes.** Charte complète, composants et exemples : [docs/produit/charte-graphique.md](docs/produit/charte-graphique.md). Même contenu que le CDC, chapitre 5.

## L'essentiel

| Élément | Règle |
|---|---|
| Style | SaaS éducatif, propre et épuré |
| Couleur dominante | Babbus Blue `#76CCD6`, survol `#4AABB8`, fonds `#A8DFE6` |
| Texte | principal `#1A202C`, secondaire `#718096`, fond de page `#F8FAFC` |
| Polices | Poppins (titres), Roboto (texte, boutons), Fira Code (code), Montserrat (logo) |
| Échelle | H1 36 px, H2 30 px, H3 24 px, texte 16 px |
| Composants | boutons arrondis 8 px, cartes et champs 12 px, tags en pastilles colorées |
| Icônes | Heroicons |
| Mise en page | largeur maximale 1 200 px, grille de 1, 2 ou 3 colonnes |

## Règles

- Mobile d'abord : chaque écran se vérifie à 375 px de large, puis sur tablette et ordinateur.
- Contraste AA minimum, tout se fait au clavier.
- Quatre thèmes (clair, sombre, Monokai, Dracula) sur chaque écran ; les couleurs viennent de `app/frontend/src/themes.css`, jamais en dur.
- Un nouvel écran se maquette avant d'être codé (T26) ; la maquette validée va dans `docs/`.
