<template>

  <!-- Non authentifié -->
  <div v-if="!isAuthenticated" class="flex items-center justify-center min-h-[60vh]">
    <div class="text-center">
      <svg class="w-16 h-16 mx-auto mb-4 opacity-30" fill="none" style="stroke: rgb(var(--c-heading))" stroke-width="1.5" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" d="M11.049 2.927c.3-.921 1.603-.921 1.902 0l1.519 4.674a1 1 0 00.95.69h4.915c.969 0 1.371 1.24.588 1.81l-3.976 2.888a1 1 0 00-.363 1.118l1.518 4.674c.3.922-.755 1.688-1.538 1.118l-3.976-2.888a1 1 0 00-1.176 0l-3.976 2.888c-.783.57-1.838-.197-1.538-1.118l1.518-4.674a1 1 0 00-.363-1.118l-3.976-2.888c-.784-.57-.38-1.81.588-1.81h4.914a1 1 0 00.951-.69l1.519-4.674z"/>
      </svg>
      <h1 class="font-display text-2xl font-bold mb-2" style="color: rgb(var(--c-heading));">Mes Favoris</h1>
      <p class="text-sm mb-6" style="color: rgb(var(--c-muted));">Connecte-toi pour accéder à tes favoris.</p>
      <RouterLink to="/login" class="btn-primary px-8 py-3 text-base inline-block">Se connecter</RouterLink>
    </div>
  </div>

  <!-- Authentifié -->
  <div v-else class="max-w-5xl mx-auto px-6 py-10">

    <!-- Vue dossier sélectionné : liste des fiches -->
    <div v-if="dossierActif">
      <div class="flex items-center gap-3 mb-8">
        <button @click="retourDossiers" class="flex items-center gap-1.5 text-sm transition-colors" style="color: rgb(var(--c-muted));" @mouseenter="e => e.currentTarget.style.color='rgb(var(--c-cta))'" @mouseleave="e => e.currentTarget.style.color='rgb(var(--c-muted))'">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M15 19l-7-7 7-7"/>
          </svg>
          Tous les dossiers
        </button>
        <span style="color: rgb(var(--c-border));">/</span>
        <h1 class="font-display font-bold text-xl" style="color: rgb(var(--c-heading));">{{ dossierActif.nom }}</h1>
      </div>

      <!-- Chargement -->
      <div v-if="loadingFiches" class="flex justify-center py-20">
        <svg class="animate-spin w-8 h-8" style="color: rgb(var(--c-accent));" fill="none" viewBox="0 0 24 24">
          <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"/>
          <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8H4z"/>
        </svg>
      </div>

      <!-- Vide -->
      <div v-else-if="fiches.length === 0" class="text-center py-20">
        <p class="text-sm" style="color: rgb(var(--c-muted));">Aucune fiche dans ce dossier.</p>
        <RouterLink to="/recherche" class="mt-4 inline-block text-sm font-medium transition-colors" style="color: rgb(var(--c-cta));">
          Rechercher des fiches →
        </RouterLink>
      </div>

      <!-- Grid fiches -->
      <div v-else class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
        <div v-for="fiche in fiches" :key="fiche.id" class="relative group">
          <FicheCard :fiche="fiche" />
          <button
            @click.prevent="retirerFiche(fiche.id)"
            class="absolute top-2 right-2 w-6 h-6 flex items-center justify-center rounded-full bg-surface/90 opacity-0 group-hover:opacity-100 transition-all shadow-sm"
            title="Retirer des favoris"
            style="color: rgb(var(--c-muted));"
            @mouseenter="e => e.currentTarget.style.color='rgb(var(--c-danger))'"
            @mouseleave="e => e.currentTarget.style.color='rgb(var(--c-muted))'"
          >
            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>
      </div>
    </div>

    <!-- Vue liste des dossiers -->
    <div v-else>
      <h1 class="font-display font-bold text-2xl mb-8" style="color: rgb(var(--c-heading));">Mes Favoris</h1>

      <!-- Chargement -->
      <div v-if="loadingDossiers" class="flex justify-center py-20">
        <svg class="animate-spin w-8 h-8" style="color: rgb(var(--c-accent));" fill="none" viewBox="0 0 24 24">
          <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"/>
          <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8H4z"/>
        </svg>
      </div>

      <!-- Vide -->
      <div v-else-if="dossiers.length === 0" class="text-center py-20">
        <svg class="w-14 h-14 mx-auto mb-4 opacity-20" fill="none" style="stroke: rgb(var(--c-heading))" stroke-width="1.5" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M3 7a2 2 0 012-2h4l2 2h8a2 2 0 012 2v9a2 2 0 01-2 2H5a2 2 0 01-2-2V7z"/>
        </svg>
        <p class="text-sm mb-1" style="color: rgb(var(--c-muted));">Aucun dossier de favoris.</p>
        <p class="text-xs" style="color: rgb(var(--c-muted));">Crée un dossier depuis le menu latéral.</p>
      </div>

      <!-- Grid dossiers -->
      <div v-else class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
        <div
          v-for="d in dossiers"
          :key="d.id"
          class="dossier-card group"
        >
          <!-- Zone cliquable -->
          <RouterLink :to="`/favoris?dossier=${d.id}`" class="flex-1 block">
            <svg class="w-8 h-8 mb-3 transition-colors" style="color: rgb(var(--c-accent));" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" d="M3 7a2 2 0 012-2h4l2 2h8a2 2 0 012 2v9a2 2 0 01-2 2H5a2 2 0 01-2-2V7z"/>
            </svg>
            <p class="font-semibold text-base" style="color: rgb(var(--c-heading));">{{ d.nom }}</p>
            <p class="text-xs mt-1" style="color: rgb(var(--c-muted));">{{ formatDate(d.created_at) }}</p>
          </RouterLink>

          <!-- Actions partage -->
          <div class="flex items-center gap-2 mt-3 pt-3" style="border-top: 1px solid rgb(var(--c-ink) / 0.07);">
            <button
              @click.stop="toggleVisibility(d)"
              class="flex items-center gap-1 text-xs px-2 py-1 rounded-full transition-colors"
              :style="d.public ? 'background:rgb(var(--c-accent) / .14);color:rgb(var(--c-accent));' : 'background:rgb(var(--c-surface-2));color:rgb(var(--c-muted));'"
              :title="d.public ? 'Rendre privé' : 'Rendre public'"
            >
              <svg class="w-3 h-3" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                <path v-if="d.public" stroke-linecap="round" stroke-linejoin="round" d="M13.828 10.172a4 4 0 00-5.656 0l-4 4a4 4 0 105.656 5.656l1.102-1.101m-.758-4.899a4 4 0 005.656 0l4-4a4 4 0 00-5.656-5.656l-1.1 1.1"/>
                <path v-else stroke-linecap="round" stroke-linejoin="round" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z"/>
              </svg>
              {{ d.public ? 'Public' : 'Privé' }}
            </button>
            <button
              v-if="d.public && d.share_token"
              @click.stop="copyShareLink(d.share_token)"
              class="flex items-center gap-1 text-xs px-2 py-1 rounded-full transition-colors"
              style="background:rgb(var(--c-info) / .12);color:rgb(var(--c-info));"
              title="Copier le lien de partage"
            >
              <svg class="w-3 h-3" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M8 5H6a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2v-1M8 5a2 2 0 002 2h2a2 2 0 002-2M8 5a2 2 0 012-2h2a2 2 0 012 2m0 0h2a2 2 0 012 2v3m2 4H10m0 0l3-3m-3 3l3 3"/>
              </svg>
              Copier lien
            </button>
          </div>
        </div>
      </div>
    </div>

  </div>
</template>

<script setup>
import { ref, watch, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuth } from '../composables/useAuth'
import { useToast } from '../composables/useToast'
import FicheCard from '../components/FicheCard.vue'

const route = useRoute()
const router = useRouter()
const { isAuthenticated, authHeaders } = useAuth()
const toast = useToast()

const dossiers = ref([])
const fiches = ref([])
const loadingDossiers = ref(false)
const loadingFiches = ref(false)

const dossierId = computed(() => route.query.dossier ? Number(route.query.dossier) : null)
const dossierActif = computed(() => dossierId.value ? dossiers.value.find(d => d.id === dossierId.value) ?? null : null)

async function loadDossiers() {
  if (!isAuthenticated.value) return
  loadingDossiers.value = true
  try {
    const res = await fetch('/favoris/dossiers', { headers: authHeaders() })
    if (res.ok) dossiers.value = await res.json()
  } finally {
    loadingDossiers.value = false
  }
}

async function loadFiches(id) {
  loadingFiches.value = true
  fiches.value = []
  try {
    const res = await fetch(`/favoris/dossiers/${id}/fiches`, { headers: authHeaders() })
    if (res.ok) fiches.value = await res.json()
  } finally {
    loadingFiches.value = false
  }
}

async function retirerFiche(ficheId) {
  await fetch(`/favoris/dossiers/${dossierId.value}/fiches/${ficheId}`, {
    method: 'DELETE',
    headers: authHeaders(),
  })
  fiches.value = fiches.value.filter(f => f.id !== ficheId)
  toast.success('Fiche retirée du dossier')
}

function retourDossiers() {
  router.push('/favoris')
}

async function toggleVisibility(dossier) {
  const res = await fetch(`/favoris/dossiers/${dossier.id}/visibility`, {
    method: 'PATCH',
    headers: authHeaders(),
  })
  if (res.ok) {
    const updated = await res.json()
    const idx = dossiers.value.findIndex(d => d.id === dossier.id)
    if (idx !== -1) dossiers.value[idx] = updated
    toast.success(updated.public ? 'Dossier rendu public' : 'Dossier rendu privé')
  }
}

async function copyShareLink(token) {
  const url = `${window.location.origin}/favoris/public/${token}`
  await navigator.clipboard.writeText(url)
  toast.success('Lien copié !')
}

function formatDate(iso) {
  return new Date(iso).toLocaleDateString('fr-FR', { day: 'numeric', month: 'short', year: 'numeric' })
}

watch(isAuthenticated, (val) => { if (val) loadDossiers() }, { immediate: true })
watch(dossierId, (id) => { if (id) loadFiches(id) }, { immediate: true })
</script>

<style scoped>
.dossier-card {
  display: flex;
  flex-direction: column;
  padding: 1.5rem;
  border-radius: 12px;
  background: rgb(var(--c-surface) / 0.88);
  border: 1px solid rgb(var(--c-ink) / 0.08);
  box-shadow: 0 2px 12px rgb(var(--c-shadow) / 0.06);
  transition: transform 150ms ease, box-shadow 150ms ease;
}
.dossier-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgb(var(--c-shadow) / 0.12);
}
</style>
