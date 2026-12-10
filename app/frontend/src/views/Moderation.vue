<template>
  <div class="max-w-4xl mx-auto px-6 py-10">
    <h1 class="font-display font-bold text-2xl mb-8 text-heading">Modération</h1>

    <div v-if="loading" class="text-center py-16 text-text-muted">Chargement…</div>
    <p v-else-if="error" class="text-center py-16 text-text-muted">Impossible de charger les signalements.</p>
    <p v-else-if="reports.length === 0" class="text-center py-16 text-text-muted">Aucun signalement en attente.</p>
    <ul v-else class="space-y-4">
      <li v-for="r in reports" :key="r.id" class="rounded-2xl border border-surface-border bg-surface p-4">
        <RouterLink :to="`/fiche/${r.fiche_id}`" class="font-semibold text-heading hover:underline">{{ r.fiche_titre }}</RouterLink>
        <p class="mt-1 text-sm text-text-secondary whitespace-pre-wrap">{{ r.motif }}</p>
        <div class="mt-3 flex flex-wrap items-center justify-between gap-2">
          <span class="text-xs text-text-muted">Signalé par {{ r.username }} le {{ formatDate(r.created_at) }}</span>
          <div class="flex gap-3 text-sm">
            <button @click="dismiss(r)" class="text-text-secondary hover:underline">Classer sans suite</button>
            <button @click="removeFiche(r)" class="text-red-500 hover:underline">Supprimer la fiche</button>
          </div>
        </div>
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useAuth } from '../composables/useAuth'
import { useToast } from '../composables/useToast'

const { authHeaders } = useAuth()
const toast = useToast()
const reports = ref([])
const loading = ref(true)
const error = ref(false)

onMounted(async () => {
  try {
    const res = await fetch('/reports', { headers: authHeaders() })
    if (res.ok) reports.value = await res.json()
    else error.value = true
  } catch {
    error.value = true
  } finally {
    loading.value = false
  }
})

async function dismiss(report) {
  const res = await fetch(`/reports/${report.id}/dismiss`, { method: 'POST', headers: authHeaders() })
  if (!res.ok) return toast.error('Impossible de classer le signalement')
  reports.value = reports.value.filter(r => r.id !== report.id)
  toast.success('Signalement classé')
}

async function removeFiche(report) {
  if (!confirm(`Supprimer définitivement "${report.fiche_titre}" ?`)) return
  const res = await fetch(`/fiches/${report.fiche_id}`, { method: 'DELETE', headers: authHeaders() })
  if (!res.ok) return toast.error('Impossible de supprimer la fiche')
  reports.value = reports.value.filter(r => r.fiche_id !== report.fiche_id)
  toast.success('Fiche supprimée')
}

function formatDate(iso) {
  return new Date(iso).toLocaleDateString('fr-FR', { day: 'numeric', month: 'short', year: 'numeric' })
}
</script>
