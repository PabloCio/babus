<template>
  <div class="max-w-5xl mx-auto px-6 py-10">

    <!-- Chargement -->
    <div v-if="loading" class="flex justify-center py-20">
      <svg class="animate-spin w-8 h-8" style="color: rgb(var(--c-accent));" fill="none" viewBox="0 0 24 24">
        <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"/>
        <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8H4z"/>
      </svg>
    </div>

    <!-- Introuvable -->
    <div v-else-if="!dossier" class="text-center py-20">
      <svg class="w-14 h-14 mx-auto mb-4 opacity-20" fill="none" style="stroke: rgb(var(--c-heading))" stroke-width="1.5" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" d="M3 7a2 2 0 012-2h4l2 2h8a2 2 0 012 2v9a2 2 0 01-2 2H5a2 2 0 01-2-2V7z"/>
      </svg>
      <p class="text-sm" style="color: rgb(var(--c-muted));">Ce dossier n'existe pas ou n'est plus public.</p>
      <RouterLink to="/" class="mt-4 inline-block text-sm font-medium" style="color: rgb(var(--c-cta));">Retour à l'accueil →</RouterLink>
    </div>

    <!-- Contenu -->
    <div v-else>
      <div class="flex items-center gap-3 mb-2">
        <svg class="w-6 h-6" style="color: rgb(var(--c-accent));" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M3 7a2 2 0 012-2h4l2 2h8a2 2 0 012 2v9a2 2 0 01-2 2H5a2 2 0 01-2-2V7z"/>
        </svg>
        <h1 class="font-display font-bold text-2xl" style="color: rgb(var(--c-heading));">{{ dossier.nom }}</h1>
        <span class="text-xs px-2 py-0.5 rounded-full" style="background:rgb(var(--c-accent) / .14);color:rgb(var(--c-accent));">Public</span>
      </div>
      <p class="text-sm mb-8" style="color: rgb(var(--c-muted));">Dossier partagé en lecture seule</p>

      <!-- Vide -->
      <div v-if="dossier.fiches.length === 0" class="text-center py-20">
        <p class="text-sm" style="color: rgb(var(--c-muted));">Aucune fiche dans ce dossier.</p>
      </div>

      <!-- Grid fiches -->
      <div v-else class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
        <FicheCard v-for="fiche in dossier.fiches" :key="fiche.id" :fiche="fiche" />
      </div>
    </div>

  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import FicheCard from '../components/FicheCard.vue'

const route = useRoute()
const dossier = ref(null)
const loading = ref(true)

onMounted(async () => {
  try {
    const res = await fetch(`/favoris/public/${route.params.token}`)
    if (res.ok) dossier.value = await res.json()
  } finally {
    loading.value = false
  }
})
</script>
