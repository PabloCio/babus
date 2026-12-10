<template>
  <div class="max-w-5xl mx-auto px-6 py-10">
    <!-- Search bar -->
    <div class="mb-4">
      <div class="relative">
        <svg class="absolute left-4 top-1/2 -translate-y-1/2 w-4 h-4 text-text-muted" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M21 21l-4.35-4.35M17 11A6 6 0 1 1 5 11a6 6 0 0 1 12 0z"/>
        </svg>
        <input
          v-model="query"
          @input="searchFromStart"
          type="text"
          placeholder="Rechercher une fiche..."
          class="input-field pl-11"
        />
      </div>
    </div>

    <!-- Filtres par domaine -->
    <div v-if="availableDomaines.length" class="flex flex-wrap gap-2 mb-3">
      <button
        @click="toggleDomaine(null)"
        :class="selectedDomaine === null ? 'bg-accent text-on-accent border-accent' : 'bg-surface-secondary text-text-secondary border-surface-border hover:border-accent/50'"
        class="tag-pill border text-sm font-medium transition-all duration-150"
      >Tous</button>
      <button
        v-for="d in availableDomaines"
        :key="d.domaine"
        @click="toggleDomaine(d.domaine)"
        :class="selectedDomaine === d.domaine ? 'bg-accent text-on-accent border-accent' : 'bg-surface-secondary text-text-secondary border-surface-border hover:border-accent/50'"
        class="tag-pill border text-sm font-medium transition-all duration-150"
      >{{ d.domaine }} <span class="opacity-60">{{ d.count }}</span></button>
    </div>

    <!-- Tri -->
    <div class="flex items-center gap-3 mb-3">
      <select
        v-model="sort"
        @change="searchFromStart"
        class="input-field py-1.5 text-sm w-auto"
        style="min-width: 150px;"
      >
        <option value="date_desc">Plus récents</option>
        <option value="date_asc">Plus anciens</option>
        <option value="likes_desc">Plus aimés</option>
      </select>
    </div>

    <!-- Filtres type -->
    <div class="flex flex-wrap gap-2 mb-3">
      <button
        v-for="t in ['pdf','md','txt']"
        :key="t"
        @click="toggleType(t)"
        :class="selectedType === t ? 'bg-accent text-on-accent border-accent' : 'bg-surface-secondary text-text-secondary border-surface-border hover:border-accent/50'"
        class="tag-pill border text-xs font-semibold uppercase tracking-wide transition-all duration-150"
      >{{ t }}</button>
    </div>

    <!-- Filtres tag (repliés par défaut — trop nombreux pour être affichés en vrac) -->
    <div class="mb-8">
      <button
        @click="showTags = !showTags"
        class="flex items-center gap-1.5 text-sm text-text-secondary hover:text-accent transition-colors mb-2"
      >
        <svg class="w-3.5 h-3.5 transition-transform duration-200" :class="showTags ? 'rotate-90' : ''"
             fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M9 18l6-6-6-6"/>
        </svg>
        Filtrer par tag
        <span class="opacity-60">({{ availableTags.length }})</span>
        <span v-if="selectedTags.length" class="text-accent">· {{ selectedTags.length }} actif(s)</span>
      </button>
      <div v-if="showTags" class="flex flex-wrap gap-2">
        <button
          v-for="tag in availableTags"
          :key="tag"
          @click="toggleTag(tag)"
          :class="selectedTags.includes(tag) ? 'bg-accent text-on-accent border-accent' : 'bg-surface-secondary text-text-secondary border-surface-border hover:border-accent/50'"
          class="tag-pill border text-sm transition-all duration-150"
        >{{ tag }}</button>
      </div>
    </div>

    <div v-if="loading" class="text-center py-16 text-text-muted">Chargement…</div>

    <div v-else-if="fiches.length === 0 && hasFilter" class="text-center py-16">
      <p class="text-text-muted text-lg">Aucune fiche trouvée.</p>
      <p v-if="!isAuthenticated" class="text-text-muted text-sm mt-1">Essaie d'autres termes.</p>
      <p v-else class="text-text-muted text-sm mt-1">Essaie d'autres termes ou
        <RouterLink to="/upload" class="text-accent-light hover:underline">uploade la première !</RouterLink>
      </p>
    </div>

    <div v-else class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
      <FicheCard v-for="f in fiches" :key="f.id" :fiche="f" />
    </div>

    <!-- Pagination (mode /fiches uniquement) -->
    <Pagination
      v-if="!query.trim() && total > limit"
      :page="page"
      :total="total"
      :limit="limit"
      @change="goToPage"
    />
  </div>
</template>

<script setup>
import { useAuth } from '../composables/useAuth'
import { ref, computed, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import FicheCard from '../components/FicheCard.vue'
import Pagination from '../components/Pagination.vue'

const { isAuthenticated } = useAuth()

// Tags dynamiques : alimentés par /fiches/tags (tous les domaines, triés par popularité).
const availableTags = ref([])
// Domaines macro : alimentés par /fiches/domaines (ordre canonique + counts).
const availableDomaines = ref([])

const route = useRoute()
const router = useRouter()

const query = ref('')
const selectedTags = ref([])
const selectedDomaine = ref(null)
const selectedType = ref(null)
const sort = ref('date_desc')
const showTags = ref(false)
const fiches = ref([])
const loading = ref(false)
const page = ref(1)
const total = ref(0)
const limit = 20

const hasFilter = computed(() =>
  query.value.trim() || selectedTags.value.length || selectedDomaine.value || selectedType.value
)

onMounted(async () => {
  // Charge tags + domaines pour les pills de filtre.
  try {
    const [tagsRes, domRes] = await Promise.all([
      fetch('/fiches/tags'),
      fetch('/fiches/domaines'),
    ])
    if (tagsRes.ok) availableTags.value = (await tagsRes.json()).map(t => t.tag)
    if (domRes.ok) availableDomaines.value = await domRes.json()
  } catch { /* non bloquant */ }
  // Pré-sélection depuis ?tag= (clic depuis FicheCard)
  if (route.query.tag) {
    selectedTags.value = [route.query.tag]
    showTags.value = true
  }
  await search()
})

// Re-trigger si query param change (navigation depuis FicheCard)
watch(() => route.query.tag, (tag) => {
  if (tag) { selectedTags.value = [tag]; showTags.value = true }
  search()
})

function toggleTag(tag) {
  selectedTags.value = selectedTags.value.includes(tag)
    ? selectedTags.value.filter(t => t !== tag)
    : [...selectedTags.value, tag]
  page.value = 1
  updateUrl()
  search()
}

function toggleDomaine(domaine) {
  selectedDomaine.value = selectedDomaine.value === domaine ? null : domaine
  page.value = 1
  search()
}

function toggleType(type) {
  selectedType.value = selectedType.value === type ? null : type
  page.value = 1
  search()
}

function goToPage(p) {
  page.value = p
  search()
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

// Relance une recherche depuis la 1re page (saisie ou changement de tri)
function searchFromStart() {
  page.value = 1
  search()
}

function updateUrl() {
  const q = {}
  if (selectedTags.value.length === 1) q.tag = selectedTags.value[0]
  router.replace({ query: q })
}

async function search() {
  loading.value = true
  try {
    if (query.value.trim()) {
      // Recherche texte (sous-chaîne, insensible aux accents côté backend)
      const params = new URLSearchParams({ q: query.value.trim() })
      if (selectedTags.value.length) params.set('tags', selectedTags.value.join(','))
      if (selectedDomaine.value) params.set('domaine', selectedDomaine.value)
      const res = await fetch(`/search?${params}`)
      let results = await res.json()
      if (selectedType.value) results = results.filter(f => f.filetype === selectedType.value)
      fiches.value = results
    } else {
      // Filtre direct sur /fiches (paginé)
      const params = new URLSearchParams({ page: String(page.value), limit: String(limit), sort: sort.value })
      if (selectedTags.value.length === 1) params.set('tag', selectedTags.value[0])
      if (selectedDomaine.value) params.set('domaine', selectedDomaine.value)
      if (selectedType.value) params.set('type', selectedType.value)
      const res = await fetch(`/fiches?${params}`)
      total.value = parseInt(res.headers.get('X-Total-Count') ?? '0', 10)
      fiches.value = await res.json()
    }
  } finally {
    loading.value = false
  }
}
</script>
