<template>
  <!-- Accès refusé -->
  <div v-if="!isAdmin" class="flex items-center justify-center min-h-[60vh]">
    <div class="text-center">
      <svg class="w-14 h-14 mx-auto mb-4 opacity-30" fill="none" style="stroke: rgb(var(--c-heading))" stroke-width="1.5" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z"/>
      </svg>
      <h1 class="font-display text-2xl font-bold mb-2" style="color: rgb(var(--c-heading));">Accès restreint</h1>
      <p class="text-sm mb-6" style="color: rgb(var(--c-muted));">Cette page est réservée aux administrateurs.</p>
      <RouterLink to="/" class="btn-primary px-8 py-3 text-base inline-block">Retour à l'accueil</RouterLink>
    </div>
  </div>

  <!-- Dashboard admin -->
  <div v-else class="max-w-6xl mx-auto px-6 py-10">
    <div class="flex items-center justify-between mb-6">
      <h1 class="font-display font-bold text-2xl" style="color: rgb(var(--c-heading));">Administration</h1>
      <RouterLink to="/upload" class="btn-primary text-sm px-4 py-2">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M12 4v16m8-8H4"/>
        </svg>
        Nouvelle fiche
      </RouterLink>
    </div>

    <AdminUsers />

    <!-- KPI cards -->
    <div v-if="stats" class="grid grid-cols-2 sm:grid-cols-4 gap-4 mb-8">
      <div class="stat-card">
        <p class="stat-label">Fiches</p>
        <p class="stat-value">{{ stats.total_fiches }}</p>
      </div>
      <div class="stat-card">
        <p class="stat-label">Utilisateurs</p>
        <p class="stat-value">{{ stats.total_users }}</p>
      </div>
      <div class="stat-card">
        <p class="stat-label">Commentaires</p>
        <p class="stat-value">{{ stats.total_comments }}</p>
      </div>
      <div class="stat-card">
        <p class="stat-label">Likes</p>
        <p class="stat-value" style="color: rgb(var(--c-danger));">{{ stats.total_likes }}</p>
      </div>
    </div>

    <!-- Stats détaillées -->
    <div v-if="stats" class="grid grid-cols-1 sm:grid-cols-2 gap-4 mb-8">
      <!-- Répartition par type -->
      <div class="stat-panel">
        <h3 class="stat-panel-title">Répartition par type</h3>
        <div class="space-y-3 mt-3">
          <div v-for="(type, label) in { PDF: 'pdf', Markdown: 'md', TXT: 'txt' }" :key="label">
            <div class="flex justify-between text-sm mb-1">
              <span style="color: rgb(var(--c-text));">{{ label }}</span>
              <span class="font-medium" style="color: rgb(var(--c-heading));">{{ stats.by_type[type] ?? 0 }}</span>
            </div>
            <div class="h-2 rounded-full overflow-hidden" style="background: rgb(var(--c-ink) / 0.08);">
              <div
                class="h-2 rounded-full transition-all duration-500"
                :style="{
                  width: stats.total_fiches ? ((stats.by_type[type] ?? 0) / stats.total_fiches * 100) + '%' : '0%',
                  background: { pdf: 'rgb(var(--c-danger))', md: 'rgb(var(--c-accent))', txt: 'rgb(var(--c-success))' }[type]
                }"
              />
            </div>
          </div>
        </div>
      </div>

      <!-- Top 5 fiches -->
      <div class="stat-panel">
        <h3 class="stat-panel-title">Top 5 fiches les plus aimées</h3>
        <div class="mt-3 space-y-2">
          <div v-for="(f, i) in stats.top_fiches" :key="f.id" class="flex items-center gap-3">
            <span class="text-xs font-bold w-4 text-center" style="color: rgb(var(--c-muted));">{{ i + 1 }}</span>
            <RouterLink :to="`/fiche/${f.id}`" class="flex-1 text-sm truncate hover:underline" style="color: rgb(var(--c-heading));">{{ f.titre }}</RouterLink>
            <span class="flex items-center gap-1 text-xs" style="color: rgb(var(--c-danger));">
              <svg class="w-3 h-3" fill="currentColor" viewBox="0 0 24 24"><path d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z"/></svg>
              {{ f.likes }}
            </span>
          </div>
          <p v-if="stats.top_fiches.length === 0" class="text-sm text-center py-2" style="color: rgb(var(--c-muted));">Aucun like pour l'instant</p>
        </div>
      </div>
    </div>

    <!-- Filtres -->
    <div class="flex flex-wrap gap-3 mb-5">
      <div class="relative flex-1 min-w-48">
        <svg class="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-text-muted" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M21 21l-4.35-4.35M17 11A6 6 0 1 1 5 11a6 6 0 0 1 12 0z"/>
        </svg>
        <input v-model="searchQ" @input="onSearch" type="text" placeholder="Filtrer par titre…" class="input-field pl-9 py-2 text-sm" />
      </div>
      <select v-model="filterType" @change="load" class="input-field py-2 text-sm w-auto">
        <option value="">Tous types</option>
        <option value="pdf">PDF</option>
        <option value="md">Markdown</option>
        <option value="txt">TXT</option>
      </select>
    </div>

    <!-- Tableau -->
    <div class="admin-table-wrap">
      <div v-if="loading" class="flex justify-center py-16">
        <svg class="animate-spin w-7 h-7" style="color: rgb(var(--c-accent));" fill="none" viewBox="0 0 24 24">
          <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"/>
          <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8H4z"/>
        </svg>
      </div>

      <table v-else class="w-full text-sm">
        <thead>
          <tr class="admin-thead-row">
            <th class="th">ID</th>
            <th class="th">Titre</th>
            <th class="th">Type</th>
            <th class="th">Tags</th>
            <th class="th">Date</th>
            <th class="th text-right">Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-if="fiches.length === 0">
            <td colspan="6" class="text-center py-10 text-text-muted">Aucune fiche.</td>
          </tr>
          <tr
            v-for="f in fiches"
            :key="f.id"
            class="admin-row"
          >
            <td class="td text-text-muted font-mono">#{{ f.id }}</td>
            <td class="td font-medium" style="color: rgb(var(--c-heading)); max-width: 260px;">
              <RouterLink :to="`/fiche/${f.id}`" class="hover:underline truncate block">{{ f.titre }}</RouterLink>
            </td>
            <td class="td">
              <span :class="typeClass(f.filetype)" class="tag-pill text-xs font-semibold uppercase tracking-wide">{{ f.filetype }}</span>
            </td>
            <td class="td">
              <div class="flex flex-wrap gap-1">
                <span v-for="t in f.tags.slice(0,3)" :key="t" class="tag-pill bg-surface-secondary border border-surface-border text-text-secondary text-xs">{{ t }}</span>
                <span v-if="f.tags.length > 3" class="text-text-muted text-xs">+{{ f.tags.length - 3 }}</span>
              </div>
            </td>
            <td class="td text-text-muted whitespace-nowrap">{{ formatDate(f.created_at) }}</td>
            <td class="td text-right">
              <div class="flex items-center justify-end gap-2">
                <button @click="openEdit(f)" class="action-btn action-btn--edit" title="Modifier">
                  <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"/>
                  </svg>
                </button>
                <button @click="deleteFiche(f)" class="action-btn action-btn--delete" title="Supprimer">
                  <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"/>
                  </svg>
                </button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Pagination -->
    <Pagination
      v-if="total > limit"
      :page="page"
      :total="total"
      :limit="limit"
      @change="goToPage"
      class="mt-6"
    />

    <!-- Modal édition -->
    <Transition name="modal-fade">
      <div v-if="editTarget" class="modal-backdrop" @click.self="editTarget = null">
        <div class="modal-box">
          <h2 class="font-display font-bold text-lg mb-5" style="color: rgb(var(--c-heading));">Modifier la fiche #{{ editTarget.id }}</h2>
          <div class="space-y-4">
            <div>
              <label class="label">Titre</label>
              <input v-model="editForm.titre" type="text" class="input-field" />
            </div>
            <div>
              <label class="label">Description</label>
              <textarea v-model="editForm.description" rows="3" class="input-field resize-none"></textarea>
            </div>
            <div>
              <label class="label">Tags <span class="text-text-muted font-normal">(séparés par des virgules)</span></label>
              <input v-model="editForm.tags" type="text" class="input-field" />
            </div>
          </div>
          <div class="flex justify-end gap-3 mt-6">
            <button @click="editTarget = null" class="btn-ghost">Annuler</button>
            <button @click="saveEdit" :disabled="saving" class="btn-primary disabled:opacity-50">
              {{ saving ? 'Sauvegarde…' : 'Enregistrer' }}
            </button>
          </div>
        </div>
      </div>
    </Transition>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useAuth } from '../composables/useAuth'
import { useToast } from '../composables/useToast'
import Pagination from '../components/Pagination.vue'
import AdminUsers from '../components/AdminUsers.vue'

const { isAdmin, authHeaders } = useAuth()
const toast = useToast()

const stats = ref(null)
const fiches = ref([])
const loading = ref(false)
const page = ref(1)
const total = ref(0)
const limit = 25
const searchQ = ref('')
const filterType = ref('')

let searchTimer = null
function onSearch() {
  clearTimeout(searchTimer)
  searchTimer = setTimeout(() => { page.value = 1; load() }, 300)
}

function goToPage(p) {
  page.value = p
  load()
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

async function load() {
  if (!isAdmin.value) return
  loading.value = true
  try {
    const params = new URLSearchParams({ page: String(page.value), limit: String(limit) })
    if (filterType.value) params.set('type', filterType.value)
    // Recherche textuelle : utilise /search si query, sinon /fiches
    let url = `/fiches?${params}`
    if (searchQ.value.trim()) {
      const sp = new URLSearchParams({ q: searchQ.value.trim(), limit: String(limit) })
      url = `/search?${sp}`
    }
    const res = await fetch(url, { headers: authHeaders() })
    if (!searchQ.value.trim()) {
      total.value = parseInt(res.headers.get('X-Total-Count') ?? '0', 10)
    }
    const data = await res.json()
    fiches.value = filterType.value && searchQ.value.trim()
      ? data.filter(f => f.filetype === filterType.value)
      : data
    if (searchQ.value.trim()) total.value = fiches.value.length
  } finally {
    loading.value = false
  }
}

// ── Édition ────────────────────────────────────────────────────────────────
const editTarget = ref(null)
const editForm = ref({ titre: '', description: '', tags: '' })
const saving = ref(false)

function openEdit(f) {
  editTarget.value = f
  editForm.value = { titre: f.titre, description: f.description, tags: f.tags.join(', ') }
}

async function saveEdit() {
  saving.value = true
  try {
    const body = {
      titre: editForm.value.titre,
      description: editForm.value.description,
      tags: editForm.value.tags.split(',').map(t => t.trim()).filter(Boolean),
    }
    const res = await fetch(`/fiches/${editTarget.value.id}`, {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json', ...authHeaders() },
      body: JSON.stringify(body),
    })
    if (res.ok) {
      const updated = await res.json()
      const idx = fiches.value.findIndex(f => f.id === updated.id)
      if (idx !== -1) fiches.value[idx] = updated
      editTarget.value = null
      toast.success('Fiche mise à jour')
    } else {
      toast.error('Erreur lors de la sauvegarde')
    }
  } finally {
    saving.value = false
  }
}

// ── Suppression ────────────────────────────────────────────────────────────
async function deleteFiche(f) {
  if (!confirm(`Supprimer définitivement "${f.titre}" ?`)) return
  const res = await fetch(`/fiches/${f.id}`, { method: 'DELETE', headers: authHeaders() })
  if (res.ok || res.status === 204) {
    fiches.value = fiches.value.filter(x => x.id !== f.id)
    total.value--
    toast.success('Fiche supprimée')
  } else {
    toast.error('Erreur lors de la suppression')
  }
}

function typeClass(type) {
  return { pdf: 'bg-red-500/15 text-red-400', md: 'bg-blue-500/15 text-blue-400', txt: 'bg-green-500/15 text-green-400' }[type] ?? 'bg-surface-tertiary text-text-secondary'
}

function formatDate(iso) {
  return new Date(iso).toLocaleDateString('fr-FR', { day: 'numeric', month: 'short', year: 'numeric' })
}

async function loadStats() {
  try {
    const res = await fetch('/admin/stats', { headers: authHeaders() })
    if (res.ok) stats.value = await res.json()
  } catch {}
}

onMounted(() => { load(); loadStats() })
</script>

<style scoped>
.admin-table-wrap {
  background: rgb(var(--c-surface) / 0.9);
  border: 1px solid rgb(var(--c-ink) / 0.08);
  border-radius: 14px;
  overflow: hidden;
  box-shadow: 0 2px 12px rgb(var(--c-shadow) / 0.06);
}
.admin-thead-row { background: rgb(var(--c-ink) / 0.03); border-bottom: 1px solid rgb(var(--c-ink) / 0.08); }
.th { padding: 0.75rem 1rem; text-align: left; font-size: 11px; font-weight: 600; letter-spacing: 0.06em; text-transform: uppercase; color: rgb(var(--c-muted)); }
.td { padding: 0.75rem 1rem; border-bottom: 1px solid rgb(var(--c-ink) / 0.05); vertical-align: middle; }
.admin-row:last-child .td { border-bottom: none; }
.admin-row:hover { background: rgb(var(--c-ink) / 0.02); }

.action-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 1.875rem;
  height: 1.875rem;
  border-radius: 6px;
  border: 1px solid transparent;
  cursor: pointer;
  transition: all 130ms ease;
}
.action-btn--edit { background: rgb(var(--c-accent) / 0.1); color: rgb(var(--c-accent)); border-color: rgb(var(--c-accent) / 0.2); }
.action-btn--edit:hover { background: rgb(var(--c-accent) / 0.2); }
.action-btn--delete { background: rgb(var(--c-danger) / 0.08); color: rgb(var(--c-danger)); border-color: rgb(var(--c-danger) / 0.2); }
.action-btn--delete:hover { background: rgb(var(--c-danger) / 0.18); }

.modal-backdrop {
  position: fixed; inset: 0; background: rgb(var(--c-shadow) / 0.35);
  display: flex; align-items: center; justify-content: center; z-index: 200; padding: 1rem;
}
.modal-box {
  background: rgb(var(--c-surface)); border-radius: 16px; padding: 2rem;
  width: 100%; max-width: 480px; box-shadow: 0 16px 48px rgb(var(--c-shadow) / 0.18);
}
.modal-fade-enter-active, .modal-fade-leave-active { transition: opacity 200ms ease; }
.modal-fade-enter-from, .modal-fade-leave-to { opacity: 0; }

.stat-card {
  background: rgb(var(--c-surface) / 0.9);
  border: 1px solid rgb(var(--c-ink) / 0.08);
  border-radius: 12px;
  padding: 1.25rem 1.5rem;
  box-shadow: 0 2px 8px rgb(var(--c-shadow) / 0.05);
}
.stat-label { font-size: 11px; font-weight: 600; letter-spacing: 0.06em; text-transform: uppercase; color: rgb(var(--c-muted)); margin-bottom: 0.5rem; }
.stat-value { font-size: 2rem; font-weight: 700; color: rgb(var(--c-heading)); line-height: 1; }

.stat-panel {
  background: rgb(var(--c-surface) / 0.9);
  border: 1px solid rgb(var(--c-ink) / 0.08);
  border-radius: 12px;
  padding: 1.25rem 1.5rem;
  box-shadow: 0 2px 8px rgb(var(--c-shadow) / 0.05);
}
.stat-panel-title { font-size: 13px; font-weight: 600; color: rgb(var(--c-heading)); }
</style>
