# Plan Dev Frontend — BABUS POC

## État d'avancement

### ✅ Sprint 0 — Socle (complété)
- Projet Vite + Vue.js 3 + TailwindCSS
- Vue Router configuré
- Pages : Home, Search, Upload, Fiche, FicheCard.vue

### ✅ Sprint 1 — Charte graphique + Auth + Favoris (complété)
- Palette Navy/Teal/Coral, tailwind.config.js, style.css
- App.vue : sidebar globale, motifs SVG, checkAuth()
- Sidebar.vue : glassmorphism, favoris dynamiques, auth
- Login.vue, Register.vue, Favoris.vue
- useAuth.js (singleton JWT localStorage), useSidebar.js

### ✅ Sprint 2 — UX + Routing (complété)
- [x] Bouton "Ajouter au dossier" sur `Fiche.vue` (dropdown dossiers, confirmation visuelle)
- [x] Feedback toast (`useToast.js` + `Toast.vue`) — succès/erreur sur toutes les actions
- [x] Page 404 personnalisée (`NotFound.vue`) + route catch-all Vue Router
- [x] Lazy loading de toutes les routes via `import()` dynamique

### ✅ Sprint 3 — Admin + Filtres + Pagination (complété)
- [x] Tags cliquables sur `FicheCard` → redirige vers `/recherche?tag=xxx`
- [x] `Search.vue` : filtres par type (PDF/MD/TXT), filtres par tag, dual-mode (/search + /fiches)
- [x] `Pagination.vue` composant réutilisable + intégration dans Search
- [x] `Upload.vue` : drop zone avec feedback drag-over, prévisualisation fichier, barre progression XHR
- [x] `Fiche.vue` : boutons admin Éditer (modal PATCH) + Supprimer (DELETE + redirect)
- [x] Page `/admin` : tableau des fiches, filtre titre/type, edit/delete inline, pagination

---

## Sprint 4 — À faire

### Priorité 1 — Engagement utilisateur
- [ ] **Commentaires** : section sous la visionneuse dans `Fiche.vue`
  - Liste avec auteur + date
  - Formulaire ajout (auth requis)
  - Suppression (auteur ou admin)
- [ ] **Likes** : bouton ♥ sur `FicheCard` et `Fiche.vue`
  - Toggle like/unlike
  - Compteur affiché

### Priorité 2 — Téléchargement
- [ ] **Bouton télécharger** dans `Fiche.vue` — lien direct `/uploads/{filename}` avec `download` attr

### Priorité 3 — Partage
- [ ] **Dossiers publics** : toggle public/privé sur Favoris.vue
  - Génération lien de partage
  - Vue lecture seule `/favoris/public/{token}`
