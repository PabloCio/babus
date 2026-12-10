<template>
  <div class="max-w-4xl mx-auto px-6 py-10">
    <!-- Chargement -->
    <div v-if="loading" class="text-center py-16 text-text-muted">Chargement de la fiche…</div>

    <!-- Erreur -->
    <div v-else-if="error" class="text-center py-16">
      <p class="text-text-muted text-lg">Fiche introuvable.</p>
      <RouterLink to="/recherche" class="text-accent-light hover:underline text-sm mt-2 block">← Retour à la recherche</RouterLink>
    </div>

    <template v-else-if="fiche">
      <!-- Header -->
      <div class="mb-6">
        <RouterLink to="/recherche" class="text-text-muted text-sm hover:text-text-secondary transition-colors mb-4 inline-flex items-center gap-1">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M15 19l-7-7 7-7"/>
          </svg>
          Retour
        </RouterLink>
        <div class="flex items-start justify-between gap-4 mt-2">
          <div>
            <h1 class="text-2xl font-bold text-text-primary">{{ fiche.titre }}</h1>
            <p class="text-text-secondary mt-1 text-sm">{{ fiche.description }}</p>
            <p v-if="fiche.auteur" class="text-text-muted mt-1 text-xs">Par {{ fiche.auteur }}</p>
          </div>

          <div class="flex items-center gap-2 flex-shrink-0 mt-1">
            <span :class="typeColor(fiche.filetype)" class="tag-pill text-xs font-semibold uppercase tracking-wide">
              {{ fiche.filetype }}
            </span>

            <!-- Boutons de l'auteur ou d'un modérateur -->
            <template v-if="canEdit">
              <button @click="openEditModal" class="admin-btn admin-btn--edit" title="Modifier la fiche">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"/>
                </svg>
                <span class="text-xs font-medium">Éditer</span>
              </button>
              <button @click="confirmDelete" class="admin-btn admin-btn--delete" title="Supprimer la fiche">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"/>
                </svg>
                <span class="text-xs font-medium">Supprimer</span>
              </button>
            </template>

            <!-- Signaler : tout membre, sauf sur sa propre fiche -->
            <button v-if="isAuthenticated && fiche.user_id !== user?.id" @click="signaler" class="fav-btn" title="Signaler la fiche">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M3 21V5a1 1 0 011-1h11l-2 4 2 4H4"/>
              </svg>
              <span class="text-xs font-medium">Signaler</span>
            </button>

            <!-- Bouton Ajouter aux favoris — connecté uniquement -->
            <div v-if="isAuthenticated" class="relative" ref="favMenuRef">
              <button
                @click="toggleFavMenu"
                class="fav-btn"
                :class="ajoutConfirm ? 'fav-btn--ok' : ''"
                title="Ajouter à un dossier favori"
              >
                <svg v-if="!ajoutConfirm" class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M11.049 2.927c.3-.921 1.603-.921 1.902 0l1.519 4.674a1 1 0 00.95.69h4.915c.969 0 1.371 1.24.588 1.81l-3.976 2.888a1 1 0 00-.363 1.118l1.518 4.674c.3.922-.755 1.688-1.538 1.118l-3.976-2.888a1 1 0 00-1.176 0l-3.976 2.888c-.783.57-1.838-.197-1.538-1.118l1.518-4.674a1 1 0 00-.363-1.118l-3.976-2.888c-.784-.57-.38-1.81.588-1.81h4.914a1 1 0 00.951-.69l1.519-4.674z"/>
                </svg>
                <svg v-else class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M5 13l4 4L19 7"/>
                </svg>
                <span class="text-xs font-medium">{{ ajoutConfirm ? 'Ajouté !' : 'Favoris' }}</span>
              </button>

              <!-- Dropdown dossiers -->
              <Transition name="fade-drop">
                <div v-if="favMenuOpen" class="fav-dropdown">
                  <p class="px-3 pt-2.5 pb-1 text-xs font-semibold" style="color: rgb(var(--c-muted)); letter-spacing: 0.06em;">AJOUTER DANS…</p>
                  <div v-if="loadingDossiers" class="px-3 py-2 text-xs" style="color: rgb(var(--c-muted));">Chargement…</div>
                  <div v-else-if="dossiers.length === 0" class="px-3 py-2 text-xs" style="color: rgb(var(--c-muted));">Aucun dossier — crée-en un depuis le menu.</div>
                  <button
                    v-for="d in dossiers"
                    :key="d.id"
                    @click="ajouterAuDossier(d.id)"
                    class="fav-dropdown-item"
                  >
                    <svg class="w-3.5 h-3.5 flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" d="M3 7a2 2 0 012-2h4l2 2h8a2 2 0 012 2v9a2 2 0 01-2 2H5a2 2 0 01-2-2V7z"/>
                    </svg>
                    {{ d.nom }}
                  </button>
                  <div class="pb-1.5" />
                </div>
              </Transition>
            </div>
          </div>
        </div>

        <!-- Tags + date + like + télécharger -->
        <div class="flex flex-wrap items-center gap-2 mt-3">
          <span v-for="tag in fiche.tags" :key="tag" class="tag-pill bg-surface-secondary border border-surface-border text-text-secondary text-xs">
            {{ tag }}
          </span>
          <div class="ml-auto flex items-center gap-2">
            <!-- Like -->
            <button
              v-if="isAuthenticated"
              @click="toggleLike"
              class="like-btn"
              :class="liked ? 'like-btn--active' : ''"
              title="J'aime cette fiche"
            >
              <svg class="w-4 h-4" :fill="liked ? 'currentColor' : 'none'" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z"/>
              </svg>
              <span class="text-xs font-medium">{{ likeCount }}</span>
            </button>
            <span v-else class="flex items-center gap-1 text-text-muted text-xs">
              <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z"/>
              </svg>
              {{ likeCount }}
            </span>
            <!-- Télécharger -->
            <a
              :href="`/uploads/${fiche.filename}`"
              :download="fiche.original_filename || fiche.filename"
              class="fav-btn"
              title="Télécharger le fichier"
            >
              <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M4 16v2a2 2 0 002 2h12a2 2 0 002-2v-2M7 10l5 5 5-5M12 15V3"/>
              </svg>
              <span class="text-xs font-medium">Télécharger</span>
            </a>
            <span class="flex items-center gap-1 text-text-muted text-xs">
              <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/>
                <path stroke-linecap="round" stroke-linejoin="round" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"/>
              </svg>
              {{ fiche.views }}
            </span>
            <span class="text-text-muted text-xs">{{ formatDate(fiche.created_at) }}</span>
          </div>
        </div>
      </div>

      <!-- Visionneuse -->
      <div class="bg-surface-secondary border border-surface-border rounded-2xl overflow-hidden">
        <!-- PDF -->
        <iframe
          v-if="fiche.filetype === 'pdf'"
          :src="`/uploads/${fiche.filename}`"
          class="w-full h-[75vh]"
          title="Visionneuse PDF"
        />
        <!-- Markdown -->
        <div
          v-else-if="fiche.filetype === 'md'"
          ref="mdContainer"
          class="prose prose-sm md-content max-w-none p-8 bg-surface"
          v-html="renderedMd"
        />
        <!-- TXT -->
        <pre
          v-else
          class="p-8 text-text-secondary text-sm leading-relaxed overflow-auto whitespace-pre-wrap font-mono"
        >{{ fileContent }}</pre>
      </div>
      <!-- Fiches similaires -->
      <div v-if="similarFiches.length > 0" class="mt-10">
        <h2 class="font-display font-bold text-lg mb-4" style="color: rgb(var(--c-heading));">Fiches similaires</h2>
        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <FicheCard v-for="f in similarFiches" :key="f.id" :fiche="f" />
        </div>
      </div>

      <!-- Section commentaires -->
      <div class="mt-8">
        <h2 class="font-display font-bold text-lg mb-4" style="color: rgb(var(--c-heading));">
          Commentaires
          <span class="text-sm font-normal text-text-muted ml-2">{{ comments.length }}</span>
        </h2>

        <!-- Formulaire ajout -->
        <div v-if="isAuthenticated" class="mb-6">
          <div class="flex gap-3">
            <textarea
              v-model="newComment"
              rows="2"
              placeholder="Ajouter un commentaire…"
              class="input-field resize-none flex-1"
              @keydown.ctrl.enter="submitComment"
            ></textarea>
            <button
              @click="submitComment"
              :disabled="!newComment.trim() || submittingComment"
              class="btn-primary px-4 self-end disabled:opacity-40"
            >Envoyer</button>
          </div>
        </div>
        <p v-else class="text-sm text-text-muted mb-6">
          <RouterLink to="/login" class="text-accent-light hover:underline">Connecte-toi</RouterLink> pour commenter.
        </p>

        <!-- Liste -->
        <div v-if="loadingComments" class="text-center py-6 text-text-muted text-sm">Chargement…</div>
        <div v-else-if="comments.length === 0" class="text-center py-8 text-text-muted text-sm">Aucun commentaire pour l'instant.</div>
        <div v-else class="space-y-4">
          <div
            v-for="c in comments"
            :key="c.id"
            class="comment-card group"
          >
            <div class="flex items-start justify-between gap-3">
              <div class="flex-1 min-w-0">
                <div class="flex items-center gap-2 mb-1">
                  <span class="text-sm font-semibold" style="color: rgb(var(--c-heading));">{{ c.username }}</span>
                  <span class="text-xs text-text-muted">{{ formatDate(c.created_at) }}</span>
                </div>
                <p class="text-sm text-text-secondary leading-relaxed whitespace-pre-wrap">{{ c.contenu }}</p>
              </div>
              <button
                v-if="isAuthenticated && (user?.id === c.user_id || canModerate)"
                @click="deleteComment(c.id)"
                class="opacity-0 group-hover:opacity-100 transition-opacity text-text-muted hover:text-red-400 flex-shrink-0 mt-0.5"
                title="Supprimer"
              >
                <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12"/>
                </svg>
              </button>
            </div>
          </div>
        </div>
      </div>
    </template>

    <!-- Modal édition admin -->
    <Transition name="modal-fade">
      <div v-if="editModalOpen" class="modal-backdrop" @click.self="editModalOpen = false">
        <div class="modal-box">
          <h2 class="font-display font-bold text-lg mb-5" style="color: rgb(var(--c-heading));">Modifier la fiche</h2>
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
              <input v-model="editForm.tags" type="text" class="input-field" placeholder="droit, contrat, civil" />
            </div>
          </div>
          <div class="flex justify-end gap-3 mt-6">
            <button @click="editModalOpen = false" class="btn-ghost">Annuler</button>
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
import { ref, onMounted, onUnmounted, computed, watch, nextTick } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import mermaid from 'mermaid'
import { renderMarkdown } from '../markdown'
import { useAuth } from '../composables/useAuth'
import { useToast } from '../composables/useToast'
import { useHistory } from '../composables/useHistory'
import FicheCard from '../components/FicheCard.vue'

const route = useRoute()
const router = useRouter()
const { isAuthenticated, canModerate, canContribute, authHeaders, user } = useAuth()
const toast = useToast()
const { pushFiche } = useHistory()

const canEdit = computed(() => canModerate.value || (canContribute.value && fiche.value?.user_id === user.value.id))

const fiche = ref(null)
const fileContent = ref('')
const loading = ref(true)
const error = ref(false)

// Favoris
const favMenuOpen = ref(false)
const favMenuRef = ref(null)
const dossiers = ref([])
const loadingDossiers = ref(false)
const ajoutConfirm = ref(false)

async function loadFiche() {
  // Réinitialise l'état (le composant est réutilisé d'une fiche à l'autre)
  loading.value = true
  error.value = false
  fiche.value = null
  fileContent.value = ''
  similarFiches.value = []
  try {
    const res = await fetch(`/fiches/${route.params.id}`)
    if (!res.ok) { error.value = true; return }
    fiche.value = await res.json()
    pushFiche(fiche.value)
    if (fiche.value.filetype !== 'pdf') {
      const r = await fetch(`/uploads/${fiche.value.filename}`)
      fileContent.value = await r.text()
    }
    await Promise.all([loadLikeStatus(), loadComments(), loadSimilar()])
  } catch {
    error.value = true
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadFiche()
  document.addEventListener('click', onClickOutside)
})

onUnmounted(() => document.removeEventListener('click', onClickOutside))

// Recharge quand on navigue vers une autre fiche (ex: clic sur « fiches similaires »)
watch(() => route.params.id, (id) => {
  if (id) {
    window.scrollTo({ top: 0, behavior: 'smooth' })
    loadFiche()
  }
})

function onClickOutside(e) {
  if (favMenuRef.value && !favMenuRef.value.contains(e.target)) {
    favMenuOpen.value = false
  }
}

async function toggleFavMenu() {
  if (ajoutConfirm.value) return
  favMenuOpen.value = !favMenuOpen.value
  if (favMenuOpen.value && dossiers.value.length === 0) {
    loadingDossiers.value = true
    try {
      const res = await fetch('/favoris/dossiers', { headers: authHeaders() })
      if (res.ok) dossiers.value = await res.json()
    } finally {
      loadingDossiers.value = false
    }
  }
}

async function ajouterAuDossier(dossierId) {
  favMenuOpen.value = false
  const res = await fetch(`/favoris/dossiers/${dossierId}/fiches`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', ...authHeaders() },
    body: JSON.stringify({ fiche_id: fiche.value.id }),
  })
  if (res.status === 409) {
    toast.error('Cette fiche est déjà dans ce dossier')
    return
  }
  ajoutConfirm.value = true
  setTimeout(() => { ajoutConfirm.value = false }, 2500)
}

// ── Signalement ────────────────────────────────────────────────────────────
async function signaler() {
  const motif = prompt('Pourquoi signaler cette fiche ? (5 à 500 caractères)')?.trim()
  if (!motif) return
  if (motif.length < 5 || motif.length > 500) return toast.error('Le motif doit faire entre 5 et 500 caractères')
  const res = await fetch(`/reports/fiches/${fiche.value.id}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', ...authHeaders() },
    body: JSON.stringify({ motif }),
  })
  if (res.ok) toast.success('Signalement envoyé aux modérateurs')
  else if (res.status === 409) toast.error('Tu as déjà signalé cette fiche')
  else toast.error('Impossible d\'envoyer le signalement')
}

// ── Similaires ─────────────────────────────────────────────────────────────
const similarFiches = ref([])

async function loadSimilar() {
  try {
    const res = await fetch(`/fiches/${fiche.value.id}/similar`)
    if (res.ok) similarFiches.value = await res.json()
  } catch {}
}

// ── Like ───────────────────────────────────────────────────────────────────
const liked = ref(false)
const likeCount = ref(0)

async function loadLikeStatus() {
  if (!isAuthenticated.value) return
  try {
    const res = await fetch(`/fiches/${fiche.value.id}/like`, { headers: authHeaders() })
    if (res.ok) {
      const data = await res.json()
      liked.value = data.liked
      likeCount.value = data.like_count
    }
  } catch {}
}

async function toggleLike() {
  const res = await fetch(`/fiches/${fiche.value.id}/like`, {
    method: 'POST',
    headers: authHeaders(),
  })
  if (res.ok) {
    const data = await res.json()
    liked.value = data.liked
    likeCount.value = data.like_count
  }
}

// ── Commentaires ───────────────────────────────────────────────────────────
const comments = ref([])
const loadingComments = ref(false)
const newComment = ref('')
const submittingComment = ref(false)

async function loadComments() {
  loadingComments.value = true
  try {
    const res = await fetch(`/fiches/${fiche.value.id}/comments`)
    if (res.ok) comments.value = await res.json()
  } finally {
    loadingComments.value = false
  }
}

async function submitComment() {
  if (!newComment.value.trim()) return
  submittingComment.value = true
  try {
    const res = await fetch(`/fiches/${fiche.value.id}/comments`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', ...authHeaders() },
      body: JSON.stringify({ contenu: newComment.value.trim() }),
    })
    if (res.ok) {
      comments.value.push(await res.json())
      newComment.value = ''
    } else {
      toast.error('Erreur lors de l\'envoi')
    }
  } finally {
    submittingComment.value = false
  }
}

async function deleteComment(commentId) {
  const res = await fetch(`/fiches/${fiche.value.id}/comments/${commentId}`, {
    method: 'DELETE',
    headers: authHeaders(),
  })
  if (res.ok || res.status === 204) {
    comments.value = comments.value.filter(c => c.id !== commentId)
  }
}

// ── Admin : suppression ────────────────────────────────────────────────────
async function confirmDelete() {
  if (!confirm(`Supprimer définitivement "${fiche.value.titre}" ?`)) return
  const res = await fetch(`/fiches/${fiche.value.id}`, {
    method: 'DELETE',
    headers: authHeaders(),
  })
  if (res.ok || res.status === 204) {
    toast.success('Fiche supprimée')
    router.push('/recherche')
  } else {
    toast.error('Erreur lors de la suppression')
  }
}

// ── Admin : édition ────────────────────────────────────────────────────────
const editModalOpen = ref(false)
const editForm = ref({ titre: '', description: '', tags: '' })
const saving = ref(false)

function openEditModal() {
  editForm.value = {
    titre: fiche.value.titre,
    description: fiche.value.description,
    tags: fiche.value.tags.join(', '),
  }
  editModalOpen.value = true
}

async function saveEdit() {
  saving.value = true
  try {
    const body = {
      titre: editForm.value.titre,
      description: editForm.value.description,
      tags: editForm.value.tags.split(',').map(t => t.trim()).filter(Boolean),
    }
    const res = await fetch(`/fiches/${fiche.value.id}`, {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json', ...authHeaders() },
      body: JSON.stringify(body),
    })
    if (res.ok) {
      fiche.value = await res.json()
      editModalOpen.value = false
      toast.success('Fiche mise à jour')
    } else {
      toast.error('Erreur lors de la sauvegarde')
    }
  } finally {
    saving.value = false
  }
}

// Le Markdown provient d'un upload utilisateur : le HTML rendu est assaini
// (DOMPurify, dans renderMarkdown) pour neutraliser tout script injecté.
const mdContainer = ref(null)
const renderedMd = computed(() =>
  fiche.value?.filetype === 'md' ? renderMarkdown(fileContent.value) : ''
)

// Mermaid : sécurité stricte (contenu non fiable), pas de rendu auto.
const initMermaid = () => mermaid.initialize({
  startOnLoad: false,
  securityLevel: 'strict',
  theme: document.documentElement.dataset.theme === 'light' ? 'default' : 'dark',
})

// Lance Mermaid sur les diagrammes présents dans le conteneur Markdown.
async function runMermaid() {
  if (!renderedMd.value) return
  await nextTick()
  const el = mdContainer.value
  if (!el) return  // div pas encore monté (ex. loading encore true)
  const nodes = el.querySelectorAll('.mermaid:not([data-processed])')
  if (nodes.length) {
    initMermaid()
    try { await mermaid.run({ nodes: Array.from(nodes) }) } catch { /* diagramme invalide → ignoré */ }
  }
}
// On surveille AUSSI `loading` : le div Markdown n'apparaît qu'une fois le
// chargement terminé, donc c'est ce passage qui doit (re)déclencher Mermaid.
watch([renderedMd, loading], runMermaid, { immediate: true, flush: 'post' })

function formatDate(iso) {
  return new Date(iso).toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' })
}

function typeColor(type) {
  return { pdf: 'bg-red-500/15 text-red-400', md: 'bg-blue-500/15 text-blue-400', txt: 'bg-green-500/15 text-green-400' }[type] ?? 'bg-surface-tertiary text-text-secondary'
}
</script>

<style scoped>
.fav-btn {
  display: inline-flex;
  align-items: center;
  gap: 0.375rem;
  padding: 0.375rem 0.75rem;
  border-radius: 8px;
  border: 1px solid rgb(var(--c-ink) / 0.12);
  background: rgb(var(--c-surface) / 0.9);
  color: rgb(var(--c-text-2));
  cursor: pointer;
  transition: all 150ms ease;
  font-family: 'Montserrat', system-ui, sans-serif;
}
.fav-btn:hover { color: rgb(var(--c-cta)); border-color: rgb(var(--c-cta) / 0.3); background: rgb(var(--c-cta) / 0.05); }
.fav-btn--ok { color: rgb(var(--c-success)) !important; border-color: rgb(var(--c-success) / 0.3) !important; background: rgb(var(--c-success) / 0.06) !important; }

.fav-dropdown {
  position: absolute;
  right: 0;
  top: calc(100% + 6px);
  min-width: 200px;
  background: rgb(var(--c-surface) / 0.97);
  border: 1px solid rgb(var(--c-ink) / 0.1);
  border-radius: 12px;
  box-shadow: 0 8px 24px rgb(var(--c-shadow) / 0.14);
  z-index: 100;
  overflow: hidden;
}

.fav-dropdown-item {
  display: flex;
  align-items: center;
  gap: 0.625rem;
  width: 100%;
  padding: 0.5rem 0.75rem;
  font-size: 13px;
  font-family: 'Montserrat', system-ui, sans-serif;
  color: rgb(var(--c-text));
  cursor: pointer;
  transition: background 120ms ease, color 120ms ease;
  text-align: left;
}
.fav-dropdown-item:hover { background: rgb(var(--c-cta) / 0.08); color: rgb(var(--c-cta)); }

.fade-drop-enter-active, .fade-drop-leave-active { transition: opacity 150ms ease, transform 150ms ease; }
.fade-drop-enter-from, .fade-drop-leave-to { opacity: 0; transform: translateY(-6px); }

.admin-btn {
  display: inline-flex;
  align-items: center;
  gap: 0.375rem;
  padding: 0.375rem 0.75rem;
  border-radius: 8px;
  border: 1px solid transparent;
  cursor: pointer;
  transition: all 150ms ease;
  font-family: 'Montserrat', system-ui, sans-serif;
}
.admin-btn--edit { border-color: rgb(var(--c-accent) / 0.3); background: rgb(var(--c-accent) / 0.08); color: rgb(var(--c-accent)); }
.admin-btn--edit:hover { background: rgb(var(--c-accent) / 0.18); }
.admin-btn--delete { border-color: rgb(var(--c-danger) / 0.25); background: rgb(var(--c-danger) / 0.07); color: rgb(var(--c-danger)); }
.admin-btn--delete:hover { background: rgb(var(--c-danger) / 0.15); }

.modal-backdrop {
  position: fixed;
  inset: 0;
  background: rgb(var(--c-shadow) / 0.35);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 200;
  padding: 1rem;
}
.modal-box {
  background: rgb(var(--c-surface));
  border-radius: 16px;
  padding: 2rem;
  width: 100%;
  max-width: 480px;
  box-shadow: 0 16px 48px rgb(var(--c-shadow) / 0.18);
}
.modal-fade-enter-active, .modal-fade-leave-active { transition: opacity 200ms ease; }
.modal-fade-enter-from, .modal-fade-leave-to { opacity: 0; }

.like-btn {
  display: inline-flex;
  align-items: center;
  gap: 0.25rem;
  padding: 0.3rem 0.6rem;
  border-radius: 8px;
  border: 1px solid rgb(var(--c-ink) / 0.12);
  background: rgb(var(--c-surface) / 0.9);
  color: rgb(var(--c-muted));
  cursor: pointer;
  transition: all 150ms ease;
  font-family: 'Montserrat', system-ui, sans-serif;
}
.like-btn:hover { color: rgb(var(--c-danger)); border-color: rgb(var(--c-danger) / 0.3); }
.like-btn--active { color: rgb(var(--c-danger)) !important; border-color: rgb(var(--c-danger) / 0.3) !important; background: rgb(var(--c-danger) / 0.06) !important; }

.comment-card {
  padding: 1rem 1.25rem;
  border-radius: 12px;
  background: rgb(var(--c-surface) / 0.88);
  border: 1px solid rgb(var(--c-ink) / 0.07);
  box-shadow: 0 1px 6px rgb(var(--c-shadow) / 0.05);
}
</style>

<style>
/* ── Rendu Markdown des fiches (thème clair, fond blanc) ───────────────────── */
.md-content { color: rgb(var(--c-text)); }
.md-content h1, .md-content h2, .md-content h3, .md-content h4 {
  color: rgb(var(--c-heading)); font-family: 'Montserrat', system-ui, sans-serif; font-weight: 700;
}
.md-content h1 { font-size: 1.7em; margin: 0 0 .6em; }
.md-content h2 { font-size: 1.3em; margin: 1.4em 0 .5em; padding-bottom: .25em; border-bottom: 1px solid rgb(var(--c-border)); }
.md-content h3 { font-size: 1.1em; margin: 1.1em 0 .4em; }
.md-content p, .md-content li { line-height: 1.75; }
.md-content strong { color: rgb(var(--c-heading)); font-weight: 700; }
.md-content a { color: rgb(var(--c-accent)); text-decoration: underline; }
.md-content ul { list-style: disc; padding-left: 1.4em; }
.md-content ol { list-style: decimal; padding-left: 1.4em; }
.md-content code { background: rgb(var(--c-surface-3)); color: rgb(var(--c-accent)); padding: .12em .4em; border-radius: 4px; font-size: .88em; }
.md-content pre { background: rgb(var(--c-code-bg)); color: #E2E8F0; padding: 1rem; border-radius: 10px; overflow-x: auto; }
.md-content pre code { background: none; color: inherit; padding: 0; }
.md-content blockquote { border-left: 3px solid rgb(var(--c-accent)); padding: .2em 0 .2em 1rem; color: rgb(var(--c-text-2)); font-style: italic; }
.md-content hr { border: none; border-top: 1px solid rgb(var(--c-border)); margin: 1.6em 0; }

/* Tableaux */
.md-content table { width: 100%; border-collapse: collapse; margin: 1.2em 0; font-size: .92em; }
.md-content th, .md-content td { border: 1px solid rgb(var(--c-border)); padding: .55em .8em; text-align: left; }
.md-content thead th { background: rgb(var(--c-surface-3)); color: rgb(var(--c-heading)); font-weight: 600; }
.md-content tbody tr:nth-child(even) { background: rgb(var(--c-surface-2)); }

/* ── Callouts (façon Obsidian) ────────────────────────────────────────────── */
.md-content .callout {
  border-left: 4px solid var(--cl, rgb(var(--c-accent)));
  background: var(--clbg, rgb(var(--c-accent) / .12));
  border-radius: 8px; padding: .8em 1em; margin: 1.2em 0;
}
.md-content .callout-title { margin: 0 0 .3em; font-weight: 700; color: var(--cl, rgb(var(--c-heading))); font-family: 'Montserrat', system-ui, sans-serif; }
.md-content .callout-body { color: rgb(var(--c-text)); }
.md-content .callout-body :last-child { margin-bottom: 0; }
.md-content .callout-body p { margin: .3em 0; }

.md-content .callout-info,    .md-content .callout-note     { --cl:rgb(var(--c-info)); --clbg:rgb(var(--c-info) / .12); }
.md-content .callout-tip,     .md-content .callout-success,
.md-content .callout-check                                  { --cl:rgb(var(--c-success)); --clbg:rgb(var(--c-success) / .12); }
.md-content .callout-warning, .md-content .callout-caution  { --cl:rgb(var(--c-warning)); --clbg:rgb(var(--c-warning) / .12); }
.md-content .callout-danger,  .md-content .callout-bug      { --cl:rgb(var(--c-danger)); --clbg:rgb(var(--c-danger) / .12); }
.md-content .callout-important                              { --cl:rgb(var(--c-purple)); --clbg:rgb(var(--c-purple) / .1); }
.md-content .callout-example                                { --cl:rgb(var(--c-accent)); --clbg:rgb(var(--c-accent) / .12); }
.md-content .callout-question, .md-content .callout-faq     { --cl:rgb(var(--c-purple)); --clbg:rgb(var(--c-purple) / .1); }
.md-content .callout-abstract, .md-content .callout-summary,
.md-content .callout-key, .md-content .callout-quote        { --cl:rgb(var(--c-accent)); --clbg:rgb(var(--c-accent) / .12); }

/* Diagrammes Mermaid */
.md-content .mermaid { display: flex; justify-content: center; background: rgb(var(--c-surface)); border: 1px solid rgb(var(--c-border)); border-radius: 10px; padding: 1em; margin: 1.4em 0; overflow-x: auto; }
</style>
