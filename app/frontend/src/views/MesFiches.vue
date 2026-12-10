<template>
  <div class="max-w-6xl mx-auto px-6 py-10">
    <h1 class="font-display font-bold text-2xl mb-8 text-heading">Mes fiches</h1>

    <div v-if="loading" class="text-center py-16 text-text-muted">Chargement…</div>
    <p v-else-if="error" class="text-center py-16 text-text-muted">Impossible de charger tes fiches.</p>
    <p v-else-if="fiches.length === 0" class="text-center py-16 text-text-muted">
      Tu n'as pas encore déposé de fiche.
      <RouterLink to="/upload" class="text-accent underline">Déposer la première</RouterLink>
    </p>
    <div v-else class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
      <FicheCard v-for="f in fiches" :key="f.id" :fiche="f" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import FicheCard from '../components/FicheCard.vue'
import { useAuth } from '../composables/useAuth'

const { authHeaders } = useAuth()
const fiches = ref([])
const loading = ref(true)
const error = ref(false)

onMounted(async () => {
  try {
    const res = await fetch('/fiches/mine', { headers: authHeaders() })
    if (res.ok) fiches.value = await res.json()
    else error.value = true
  } catch {
    error.value = true
  } finally {
    loading.value = false
  }
})
</script>
