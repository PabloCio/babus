# 🎨 Charte Graphique & Design System — Babbus

> Ce document définit les règles visuelles d'Babbus. **Toute interface produite** (web, présentations, mockups) doit respecter ces directives pour garantir une cohérence visuelle professionnelle.

---

## 1. Identité Visuelle

### Philosophie
Babbus adopte un design **SaaS éducatif** : propre, sérieux et accessible. L'interface doit inspirer **confiance** (contenu vérifié) et **clarté** (structure pédagogique).

**Mots-clés design :** Moderne · Professionnel · Tech · Lisible · Épuré

---

## 2. Palette de Couleurs

### Couleurs Primaires

| Nom | Hex | RGB | Usage |
|---|---|---|---|
| **Babbus Blue** | `#76CCD6` | rgb(118, 204, 214) | Couleur dominante — CTAs, header, accents |
| **Babbus Blue Dark** | `#4AABB8` | rgb(74, 171, 184) | Hover states, boutons actifs |
| **Babbus Blue Light** | `#A8DFE6` | rgb(168, 223, 230) | Backgrounds subtils, badges |

### Couleurs Neutres

| Nom | Hex | Usage |
|---|---|---|
| **Background** | `#F8FAFC` | Fond principal de l'application |
| **Surface** | `#FFFFFF` | Cartes, modales, panneaux |
| **Border** | `#E2E8F0` | Bordures, séparateurs |
| **Text Primary** | `#1A202C` | Texte principal |
| **Text Secondary** | `#718096` | Texte secondaire, placeholders |
| **Text Muted** | `#A0AEC0` | Métadonnées, dates |

### Couleurs Sémantiques

| Nom | Hex | Usage |
|---|---|---|
| **Success** | `#48BB78` | Upload réussi, fiche validée |
| **Warning** | `#ED8936` | En attente de validation |
| **Error** | `#F56565` | Erreurs, formats refusés |
| **Info** | `#4299E1` | Informations neutres |

### Couleurs par Tag

| Tag | Couleur | Hex |
|---|---|---|
| Réseau | Bleu | `#4299E1` |
| Linux | Orange | `#ED8936` |
| Sécurité | Rouge | `#F56565` |
| DevOps | Violet | `#9F7AEA` |
| Système | Vert | `#48BB78` |

---

## 3. Typographie

### Famille de polices

| Usage | Police | Style | Import Google Fonts |
|---|---|---|---|
| **Titres (H1, H2)** | Poppins | Bold (700) | ✅ |
| **Sous-titres (H3, H4)** | Poppins | SemiBold (600) | ✅ |
| **Corps de texte** | Roboto | Regular (400) | ✅ |
| **Boutons / Labels** | Roboto | Medium (500) | ✅ |
| **Code / Terminal** | Fira Code | Regular (400) | ✅ |

### Import Google Fonts (dans `index.html`)

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;500&family=Poppins:wght@600;700&family=Roboto:wght@400;500&display=swap" rel="stylesheet">
```

### Échelle Typographique

| Élément | Taille | Police | Poids |
|---|---|---|---|
| H1 (Titre de page) | 2.25rem (36px) | Poppins | 700 |
| H2 (Section) | 1.875rem (30px) | Poppins | 700 |
| H3 (Sous-section) | 1.5rem (24px) | Poppins | 600 |
| H4 (Carte titre) | 1.25rem (20px) | Poppins | 600 |
| Body (Texte courant) | 1rem (16px) | Roboto | 400 |
| Small (Métadonnées) | 0.875rem (14px) | Roboto | 400 |
| Caption (Tags, badges) | 0.75rem (12px) | Roboto | 500 |
| Code | 0.875rem (14px) | Fira Code | 400 |

---

## 4. Composants UI

### Bouton Primaire

```css
/* TailwindCSS */
bg-[#76CCD6] hover:bg-[#4AABB8] text-white font-medium
rounded-lg px-6 py-2.5 transition-colors duration-200
```

Apparence : Fond bleu Babbus, texte blanc, arrondi, transition douce au hover.

### Bouton Secondaire / Ghost

```css
border border-[#76CCD6] text-[#76CCD6] hover:bg-[#A8DFE6]/20
font-medium rounded-lg px-6 py-2.5 transition-colors duration-200
```

### Carte de Fiche

```css
bg-white border border-[#E2E8F0] rounded-xl p-5
hover:shadow-md hover:border-[#76CCD6]
transition-all duration-200 cursor-pointer
```

Contenu d'une carte :
1. Tags (badges colorés)
2. Titre (Poppins SemiBold)
3. Description courte (Roboto Regular, 2 lignes max avec truncate)
4. Date (Roboto, texte muted)

### Badge de Tag

```css
inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium
/* Couleur selon le tag (voir Palette) */
bg-blue-100 text-blue-700   /* Réseau */
bg-orange-100 text-orange-700 /* Linux */
...
```

### Barre de Recherche

```css
w-full px-4 py-3 pl-10 border border-[#E2E8F0] rounded-xl
focus:outline-none focus:ring-2 focus:ring-[#76CCD6] focus:border-transparent
bg-white text-[#1A202C] placeholder-[#A0AEC0]
```

---

## 5. Layout & Espacement

### Grid System
- **Max-width de page :** `1200px` (centré)
- **Padding horizontal :** `px-4` (mobile) → `px-8` (desktop)
- **Grille de cartes :** 1 colonne (mobile) / 2 colonnes (tablette) / 3 colonnes (desktop)

### Espacements (système 4px)

| Token | Valeur | Usage |
|---|---|---|
| `xs` | 4px | Spacing intra-composant |
| `sm` | 8px | Gaps serrés |
| `md` | 16px | Padding standard |
| `lg` | 24px | Sections |
| `xl` | 32px | Grands espaces |
| `2xl` | 48px | Entre sections de page |

### Border Radius

| Élément | Valeur |
|---|---|
| Boutons | `rounded-lg` (8px) |
| Cartes | `rounded-xl` (12px) |
| Badges | `rounded-full` |
| Inputs | `rounded-xl` (12px) |

---

## 6. Navbar

```
┌──────────────────────────────────────────────────────────────┐
│  🧠 Babbus          Accueil  Rechercher  Uploader          │
└──────────────────────────────────────────────────────────────┘
```

- Fond : blanc (`#FFFFFF`) avec ombre subtle (`shadow-sm`)
- Logo : "🧠 Babbus" en Poppins Bold, couleur `#76CCD6`
- Liens de navigation : Roboto Medium, couleur `#718096`, hover `#76CCD6`
- Lien actif : couleur `#76CCD6` + underline

---

## 7. Icônes

Utiliser **Heroicons** (cohérent avec TailwindCSS) ou **Lucide Vue**.

```bash
npm install @heroicons/vue
# ou
npm install lucide-vue-next
```

Icônes recommandées :
- 🔍 Recherche : `MagnifyingGlassIcon`
- 📤 Upload : `ArrowUpTrayIcon`
- 📄 Fiche : `DocumentTextIcon`
- 🏷️ Tag : `TagIcon`
- ✅ Validé : `CheckBadgeIcon`

---

## 8. Règles d'Or

1. **Pas de couleurs en dur non documentées** — Toujours utiliser les tokens définis ici
2. **Espacement cohérent** — Utiliser le système 4px (Tailwind classes)
3. **Contraste accessible** — Le bleu `#76CCD6` sur blanc passe en AA minimum
4. **Mobile First** — Tester toujours sur mobile avant desktop
5. **Consistance des arrondis** — Cartes = `xl`, Boutons = `lg`, Badges = `full`

---

*Charte graphique définie par l'équipe — Mars 2026*  
*Couleur dominante validée lors du rapport initial : Novembre 2025*
