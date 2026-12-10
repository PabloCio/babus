<template>
  <div class="max-w-2xl mx-auto px-6 py-10">
    <!-- Confirmation -->
    <transition name="fade">
      <div v-if="success" class="mb-6 bg-green-500/10 border border-green-500/30 text-green-400 rounded-xl px-5 py-4 flex items-center gap-3">
        <svg class="w-5 h-5 flex-shrink-0" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M5 13l4 4L19 7"/>
        </svg>
        <span>Fiche uploadée avec succès !</span>
      </div>
    </transition>

    <h1 class="text-2xl font-bold text-text-primary mb-1">Uploader une fiche</h1>
    <p class="text-text-secondary text-sm mb-8">Partage tes notes avec la promo. Aucun compte requis.</p>

    <form @submit.prevent="submit" class="space-y-5">
      <!-- Titre -->
      <div>
        <label class="label">Titre <span class="text-accent-light">*</span></label>
        <input v-model="form.titre" type="text" required placeholder="ex: TP Nmap — scan de ports" class="input-field" />
      </div>

      <!-- Description -->
      <div>
        <label class="label">Description courte <span class="text-accent-light">*</span></label>
        <textarea v-model="form.description" required rows="3" placeholder="Résumé rapide du contenu de la fiche…" class="input-field resize-none"></textarea>
      </div>

      <!-- Tags prédéfinis -->
      <div>
        <label class="label">Tags</label>
        <div class="flex flex-wrap gap-2 mb-2">
          <button
            type="button"
            v-for="tag in PREDEFINED_TAGS"
            :key="tag"
            @click="toggleTag(tag)"
            :class="form.tags.includes(tag)
              ? 'bg-accent text-on-accent border-accent'
              : 'bg-surface-secondary text-text-secondary border-surface-border hover:border-accent/50'"
            class="tag-pill border text-sm transition-all duration-150"
          >
            {{ tag }}
          </button>
        </div>
        <!-- Tag libre avec autocomplete -->
        <div class="flex gap-2">
          <input
            v-model="customTag"
            type="text"
            list="tags-suggestions"
            placeholder="Ajouter un tag libre…"
            class="input-field"
            @keydown.enter.prevent="addCustomTag"
          />
          <datalist id="tags-suggestions">
            <option v-for="s in tagSuggestions" :key="s.tag" :value="s.tag">{{ s.tag }} ({{ s.count }})</option>
          </datalist>
          <button type="button" @click="addCustomTag" class="btn-secondary px-4 py-2.5 whitespace-nowrap">Ajouter</button>
        </div>
        <!-- Tags libres ajoutés -->
        <div class="flex flex-wrap gap-1.5 mt-2" v-if="customTags.length">
          <span v-for="ct in customTags" :key="ct" class="tag-pill bg-surface-tertiary text-text-secondary text-xs flex items-center gap-1">
            {{ ct }}
            <button type="button" @click="removeCustomTag(ct)" class="hover:text-red-400 transition-colors">×</button>
          </span>
        </div>
      </div>

      <!-- Fichier -->
      <div>
        <label class="label">Fichier <span class="text-accent-light">*</span></label>

        <!-- Drop zone -->
        <div
          v-if="!form.file"
          class="border-2 border-dashed border-surface-border rounded-xl p-8 text-center hover:border-accent/40 transition-colors duration-200 cursor-pointer"
          :class="dragOver ? 'border-accent/60 bg-accent/5' : ''"
          @click="$refs.fileInput.click()"
          @dragover.prevent="dragOver = true"
          @dragleave="dragOver = false"
          @drop.prevent="onDrop"
        >
          <svg class="w-8 h-8 mx-auto mb-2 text-text-muted" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M3 16.5v2.25A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75V16.5m-13.5-9L12 3m0 0 4.5 4.5M12 3v13.5"/>
          </svg>
          <p class="text-text-secondary text-sm">Glisse ton fichier ici ou <span class="text-accent-light">clique pour parcourir</span></p>
          <p class="text-text-muted text-xs mt-1">PDF · Markdown · TXT</p>
        </div>

        <!-- Prévisualisation fichier sélectionné -->
        <div v-else class="border border-surface-border rounded-xl p-4 flex items-center gap-4 bg-surface-secondary">
          <div class="file-icon" :class="fileIconClass">
            {{ form.file.name.rsplit ? fileExt.toUpperCase() : fileExt.toUpperCase() }}
          </div>
          <div class="flex-1 min-w-0">
            <p class="text-sm font-medium text-text-primary truncate">{{ form.file.name }}</p>
            <p class="text-xs text-text-muted mt-0.5">{{ fileSize }}</p>
          </div>
          <button
            type="button"
            @click="clearFile"
            class="text-text-muted hover:text-red-400 transition-colors flex-shrink-0"
            title="Changer le fichier"
          >
            <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>

        <input ref="fileInput" type="file" accept=".pdf,.md,.txt" class="hidden" @change="onFileChange" />
      </div>

      <!-- Barre de progression -->
      <div v-if="uploadProgress > 0 && uploadProgress < 100" class="space-y-1.5">
        <div class="flex justify-between text-xs text-text-muted">
          <span>Envoi en cours…</span>
          <span>{{ uploadProgress }}%</span>
        </div>
        <div class="w-full bg-surface-border rounded-full h-2 overflow-hidden">
          <div
            class="h-2 rounded-full transition-all duration-200"
            style="background: linear-gradient(90deg, rgb(var(--c-accent)), rgb(var(--c-cta)));"
            :style="{ width: uploadProgress + '%' }"
          />
        </div>
      </div>

      <p v-if="!isAuthenticated" class="text-sm text-center text-text-secondary">
        <RouterLink to="/login" class="text-accent underline">Connecte-toi</RouterLink> pour déposer une fiche.
      </p>
      <button type="submit" :disabled="loading || !isAuthenticated" class="btn-primary w-full justify-center py-3 disabled:opacity-50">
        <svg v-if="loading" class="w-4 h-4 animate-spin" fill="none" viewBox="0 0 24 24">
          <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"/>
          <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 0 1 8-8v8z"/>
        </svg>
        {{ loading ? `Envoi… ${uploadProgress}%` : 'Uploader la fiche' }}
      </button>
    </form>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { useAuth } from '../composables/useAuth'
import { useToast } from '../composables/useToast'

const MAX_UPLOAD_MB = 20
const { isAuthenticated, authHeaders } = useAuth()
const toast = useToast()

const PREDEFINED_TAGS = ['Réseau', 'Linux', 'Sécurité', 'DevOps', 'Système']
const tagSuggestions = ref([])
onMounted(async () => {
  try {
    const res = await fetch('/fiches/tags')
    if (res.ok) tagSuggestions.value = await res.json()
  } catch {}
})

const form = reactive({ titre: '', description: '', tags: [], file: null })
const customTag = ref('')
const customTags = ref([])
const loading = ref(false)
const success = ref(false)
const uploadProgress = ref(0)
const dragOver = ref(false)
const fileInput = ref(null)

const fileExt = computed(() => form.file ? form.file.name.split('.').pop().toLowerCase() : '')

const fileSize = computed(() => {
  if (!form.file) return ''
  const bytes = form.file.size
  if (bytes < 1024) return `${bytes} o`
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} Ko`
  return `${(bytes / (1024 * 1024)).toFixed(1)} Mo`
})

const fileIconClass = computed(() => ({
  'file-icon--pdf': fileExt.value === 'pdf',
  'file-icon--md': fileExt.value === 'md',
  'file-icon--txt': fileExt.value === 'txt',
}))

function toggleTag(tag) {
  form.tags.includes(tag) ? form.tags.splice(form.tags.indexOf(tag), 1) : form.tags.push(tag)
}

function addCustomTag() {
  const t = customTag.value.trim()
  if (t && !customTags.value.includes(t)) customTags.value.push(t)
  customTag.value = ''
}

function removeCustomTag(t) {
  customTags.value = customTags.value.filter(x => x !== t)
}

function onFileChange(e) { form.file = e.target.files[0] ?? null }
function onDrop(e) {
  dragOver.value = false
  form.file = e.dataTransfer.files[0] ?? null
}
function clearFile() {
  form.file = null
  if (fileInput.value) fileInput.value.value = ''
}

async function submit() {
  if (!form.file || !isAuthenticated.value) return
  if (form.file.size > MAX_UPLOAD_MB * 1024 * 1024) {
    toast.error(`Fichier trop volumineux (${MAX_UPLOAD_MB} Mo maximum)`)
    return
  }
  loading.value = true
  uploadProgress.value = 0
  const allTags = [...form.tags, ...customTags.value]
  const fd = new FormData()
  fd.append('titre', form.titre)
  fd.append('description', form.description)
  fd.append('tags', allTags.join(','))
  fd.append('file', form.file)

  try {
    await new Promise((resolve, reject) => {
      const xhr = new XMLHttpRequest()
      xhr.open('POST', '/fiches/upload')
      Object.entries(authHeaders()).forEach(([k, v]) => xhr.setRequestHeader(k, v))
      xhr.upload.onprogress = (e) => {
        if (e.lengthComputable) uploadProgress.value = Math.round((e.loaded / e.total) * 100)
      }
      xhr.onload = () => {
        if (xhr.status < 300) return resolve()
        let detail
        try { detail = JSON.parse(xhr.responseText).detail } catch {}
        reject(new Error(typeof detail === 'string' ? detail : `Erreur ${xhr.status}`))
      }
      xhr.onerror = () => reject(new Error('Erreur réseau'))
      xhr.send(fd)
    })
  } catch (e) {
    toast.error(e.message)
    return
  } finally {
    loading.value = false
    uploadProgress.value = 0
  }

  success.value = true
  Object.assign(form, { titre: '', description: '', tags: [], file: null })
  customTags.value = []
  if (fileInput.value) fileInput.value.value = ''
  setTimeout(() => (success.value = false), 4000)
}
</script>

<style scoped>
.fade-enter-active, .fade-leave-active { transition: all 0.3s ease; }
.fade-enter-from, .fade-leave-to { opacity: 0; transform: translateY(-8px); }

.file-icon {
  width: 2.75rem;
  height: 2.75rem;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 10px;
  font-weight: 700;
  font-family: 'Montserrat', system-ui, sans-serif;
  letter-spacing: 0.04em;
  flex-shrink: 0;
}
.file-icon--pdf { background: rgb(var(--c-danger) / 0.12); color: rgb(var(--c-danger)); }
.file-icon--md  { background: rgb(var(--c-accent) / 0.12); color: rgb(var(--c-accent)); }
.file-icon--txt { background: rgb(var(--c-success) / 0.12);  color: rgb(var(--c-success)); }
</style>
