<template>
  <div class="create-page">

    <!-- Header -->
    <div class="create-header">
      <div class="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
        <div>
          <h1 class="text-xl font-bold text-text-primary">{{ isEditMode ? 'Modifier la fiche' : 'Créer une fiche' }}</h1>
          <p class="text-text-secondary text-sm mt-0.5">Rédige directement en Markdown — aperçu en temps réel</p>
          <p v-if="!isAuthenticated" class="text-sm mt-1 text-text-secondary">
            <RouterLink to="/login" class="text-accent underline">Connecte-toi</RouterLink> pour publier.
          </p>
        </div>
        <div class="flex items-center gap-3">
          <button @click="toggleLayout" class="btn-secondary px-3 py-2 text-sm hidden sm:flex items-center gap-2">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" d="M9 3H5a2 2 0 0 0-2 2v4m6-6h10a2 2 0 0 1 2 2v4M9 3v18m0 0h10a2 2 0 0 0 2-2v-4M9 21H5a2 2 0 0 1-2-2v-4m0 0h18"/>
            </svg>
            {{ showPreview ? 'Masquer aperçu' : 'Afficher aperçu' }}
          </button>
          <button
            @click="submit"
            :disabled="!canSubmit || loading"
            class="btn-primary px-5 py-2 flex items-center gap-2 disabled:opacity-40"
          >
            <svg v-if="loading" class="w-4 h-4 animate-spin" fill="none" viewBox="0 0 24 24">
              <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"/>
              <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 0 1 8-8v8z"/>
            </svg>
            {{ loading ? 'Enregistrement…' : isEditMode ? 'Enregistrer les modifications' : 'Publier la fiche' }}
          </button>
        </div>
      </div>

      <!-- Meta du document -->
      <div class="meta-bar">
        <div class="max-w-7xl mx-auto px-6 py-3 flex flex-wrap gap-3">
          <input
            v-model="titre"
            type="text"
            placeholder="Titre de la fiche *"
            class="meta-input flex-1 min-w-48"
          />
          <input
            v-model="description"
            type="text"
            placeholder="Description courte *"
            class="meta-input flex-[2] min-w-64"
          />
          <!-- Tags -->
          <div class="flex flex-wrap gap-1.5 items-center">
            <button
              v-for="tag in PREDEFINED_TAGS"
              :key="tag"
              type="button"
              @click="toggleTag(tag)"
              :class="selectedTags.includes(tag) ? 'tag-active' : 'tag-inactive'"
              class="tag-btn"
            >
              {{ tag }}
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Erreur -->
    <Transition name="fade">
      <div v-if="error" class="max-w-7xl mx-auto px-6 pt-4">
        <div class="bg-red-500/10 border border-red-500/30 text-red-400 rounded-xl px-5 py-3 text-sm">
          {{ error }}
        </div>
      </div>
    </Transition>

    <!-- Éditeur split-pane -->
    <div class="editor-container" :class="showPreview ? 'split' : 'full'">

      <!-- Zone d'écriture -->
      <div class="editor-pane">
        <div class="pane-label">MARKDOWN</div>
        <textarea
          v-model="content"
          placeholder="# Titre de ta fiche&#10;&#10;Commence à écrire en Markdown…&#10;&#10;## Section&#10;&#10;- Point 1&#10;- Point 2&#10;&#10;```bash&#10;commande exemple&#10;```"
          class="editor-textarea"
          spellcheck="false"
        />
      </div>

      <!-- Aperçu rendu -->
      <div v-if="showPreview" class="preview-pane">
        <div class="pane-label">APERÇU</div>
        <div
          class="preview-content prose prose-invert prose-sm max-w-none"
          v-html="renderedContent"
        />
      </div>

    </div>

  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { marked } from 'marked'
import DOMPurify from 'dompurify'
import { useAuth } from '../composables/useAuth'

const router = useRouter()
const { authHeaders, isAuthenticated } = useAuth()

// Éditeur en création uniquement : le backend (socle scaffold) n'expose pas
// d'endpoint d'édition de contenu — la gestion des fiches passe par /admin.
const isEditMode = false

const PREDEFINED_TAGS = [
  'Réseau',
  'Linux',
  'Sécurité',
  'DevOps',
  'Système',
  'Algorithmique',
  'Programmation',
  'Docker',
  'Kubernetes',
  'Terraform',
  'Git',
  'CI/CD',
  'OWASP',
  'Cryptographie',
  'Pentest',
  'IPv4',
  'IPv6',
  'DNS',
  'HTTP',
  'HTTPS',
]

const titre = ref('')
const description = ref('')
const content = ref('')
const selectedTags = ref([])
const loading = ref(false)
const error = ref('')
const showPreview = ref(true)

const canSubmit = computed(() =>
  isAuthenticated.value && titre.value.trim() && description.value.trim() && content.value.trim()
)

// Aperçu assaini (DOMPurify) — même protection XSS que la page fiche.
const renderedContent = computed(() =>
  content.value
    ? DOMPurify.sanitize(marked(content.value))
    : '<p style="color:rgb(var(--c-text-2));font-style:italic">L\'aperçu apparaîtra ici…</p>'
)

function toggleTag(tag) {
  const idx = selectedTags.value.indexOf(tag)
  idx === -1 ? selectedTags.value.push(tag) : selectedTags.value.splice(idx, 1)
}

function toggleLayout() {
  showPreview.value = !showPreview.value
}

async function submit() {
  if (!canSubmit.value) return
  loading.value = true
  error.value = ''

  try {
    const blob = new Blob([content.value], { type: 'text/markdown' })
    const filename = `${titre.value.trim().toLowerCase().replace(/\s+/g, '-') || 'fiche'}.md`

    const fd = new FormData()
    fd.append('titre', titre.value.trim())
    fd.append('description', description.value.trim())
    fd.append('tags', selectedTags.value.join(','))
    fd.append('file', blob, filename)

    // Pas de Content-Type manuel : le navigateur pose la boundary multipart.
    const res = await fetch('/fiches/upload', { method: 'POST', headers: { ...authHeaders() }, body: fd })
    if (!res.ok) {
      const data = await res.json().catch(() => ({}))
      throw new Error(data.detail ?? `Erreur ${res.status}`)
    }

    const fiche = await res.json()
    router.push(`/fiche/${fiche.id}`)
  } catch (e) {
    error.value = e.message
    loading.value = false
  }
}
</script>

<style scoped>
.create-page {
  display: flex;
  flex-direction: column;
  height: 100vh;
  overflow: hidden;
}

.create-header {
  background: rgb(var(--c-surface) / 0.92);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid rgb(var(--c-ink) / 0.08);
  flex-shrink: 0;
  position: sticky;
  top: 0;
  z-index: 10;
}

.meta-bar {
  background: rgb(var(--c-surface-2) / 0.9);
  border-top: 1px solid rgb(var(--c-ink) / 0.06);
}

.meta-input {
  background: rgb(var(--c-surface));
  border: 1px solid rgb(var(--c-ink) / 0.12);
  border-radius: 8px;
  padding: 7px 12px;
  font-size: 14px;
  font-family: 'Montserrat', system-ui, sans-serif;
  color: rgb(var(--c-heading));
  outline: none;
  transition: border-color 150ms ease;
}
.meta-input:focus { border-color: rgb(var(--c-accent)); }
.meta-input::placeholder { color: rgb(var(--c-muted)); }

.tag-btn {
  font-size: 12px;
  padding: 3px 10px;
  border-radius: 20px;
  border: 1px solid transparent;
  cursor: pointer;
  font-family: 'Montserrat', system-ui, sans-serif;
  font-weight: 500;
  transition: all 150ms ease;
}
.tag-active   { background: rgb(var(--c-accent)); color: rgb(var(--c-surface)); border-color: rgb(var(--c-accent)); }
.tag-inactive { background: rgb(var(--c-surface-2)); color: rgb(var(--c-text-2)); border-color: rgb(var(--c-border)); }
.tag-inactive:hover { border-color: rgb(var(--c-accent)); color: rgb(var(--c-accent)); }

.editor-container {
  display: grid;
  flex: 1;
  overflow: hidden;
}
.editor-container.split { grid-template-columns: 1fr 1fr; }
.editor-container.full  { grid-template-columns: 1fr; }

.editor-pane,
.preview-pane {
  display: flex;
  flex-direction: column;
  overflow: hidden;
  border-right: 1px solid rgb(var(--c-ink) / 0.08);
}
.preview-pane { border-right: none; }

.pane-label {
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 0.12em;
  color: rgb(var(--c-muted));
  padding: 8px 20px;
  border-bottom: 1px solid rgb(var(--c-ink) / 0.06);
  background: rgb(var(--c-surface-2) / 0.8);
  font-family: 'Montserrat', system-ui, sans-serif;
}

.editor-textarea {
  flex: 1;
  resize: none;
  border: none;
  outline: none;
  padding: 24px;
  font-size: 14px;
  font-family: 'JetBrains Mono', 'Fira Code', 'Courier New', monospace;
  line-height: 1.7;
  color: rgb(var(--c-heading));
  background: rgb(var(--c-surface-2));
  tab-size: 2;
}
.editor-textarea::placeholder { color: rgb(var(--c-muted)); }

.preview-content {
  flex: 1;
  overflow-y: auto;
  padding: 24px;
  background: rgb(var(--c-surface));
}

/* Fade transition */
.fade-enter-active, .fade-leave-active { transition: all 0.25s ease; }
.fade-enter-from, .fade-leave-to { opacity: 0; transform: translateY(-6px); }
</style>

<style>
/* Prose Markdown dans l'aperçu — scope global pour v-html */
.preview-content h1, .preview-content h2, .preview-content h3 { color: rgb(var(--c-heading)); margin-top: 1.4em; font-family: 'Montserrat', system-ui, sans-serif; }
.preview-content p, .preview-content li { color: rgb(var(--c-text)); line-height: 1.75; font-family: 'Montserrat', system-ui, sans-serif; }
.preview-content code { background: rgb(var(--c-info) / .08); color: rgb(var(--c-accent)); padding: 2px 6px; border-radius: 4px; font-size: 0.85em; }
.preview-content pre { background: rgb(var(--c-code-bg)); padding: 1rem; border-radius: 10px; overflow-x: auto; }
.preview-content pre code { background: none; color: #E2E8F0; padding: 0; }
.preview-content a { color: rgb(var(--c-accent)); }
.preview-content blockquote { border-left: 3px solid rgb(var(--c-accent)); padding-left: 1rem; color: rgb(var(--c-text-2)); }
.preview-content hr { border-color: rgb(var(--c-border)); }
.preview-content table { width: 100%; border-collapse: collapse; }
.preview-content th, .preview-content td { padding: 8px 12px; border: 1px solid rgb(var(--c-border)); font-size: 14px; }
.preview-content th { background: rgb(var(--c-surface-2)); font-weight: 600; color: rgb(var(--c-heading)); }
</style>
