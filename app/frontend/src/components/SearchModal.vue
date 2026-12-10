<template>
  <Teleport to="body">
    <Transition name="modal">
      <div
        v-if="isOpen"
        class="modal-backdrop"
        @click.self="close"
        @keydown.escape="close"
      >
        <div class="modal-panel" role="dialog" aria-modal="true" aria-label="Recherche rapide">

          <!-- Input de recherche -->
          <div class="search-header">
            <svg class="search-icon" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" d="M21 21l-4.35-4.35M17 11A6 6 0 1 1 5 11a6 6 0 0 1 12 0z"/>
            </svg>
            <input
              ref="inputRef"
              v-model="query"
              type="text"
              placeholder="Rechercher une fiche…"
              class="search-input"
              @keydown.down.prevent="moveSelection(1)"
              @keydown.up.prevent="moveSelection(-1)"
              @keydown.enter.prevent="confirmSelection"
            />
            <kbd class="kbd-hint">esc</kbd>
          </div>

          <div class="modal-divider" />

          <!-- Résultats -->
          <div class="results-list" ref="listRef">
            <div v-if="loading" class="results-empty">Recherche en cours…</div>

            <div v-else-if="query && results.length === 0" class="results-empty">
              Aucune fiche trouvée pour « {{ query }} »
            </div>

            <div v-else-if="!query" class="results-empty">
              Commence à taper pour rechercher…
            </div>

            <RouterLink
              v-for="(fiche, index) in results"
              :key="fiche.id"
              :to="`/fiche/${fiche.id}`"
              class="result-item"
              :class="{ 'result-item-active': index === selectedIndex }"
              @click="close"
              @mouseenter="selectedIndex = index"
            >
              <span :class="typeColor(fiche.filetype)" class="result-badge">
                {{ fiche.filetype }}
              </span>
              <div class="result-content">
                <span class="result-title">{{ fiche.titre }}</span>
                <span class="result-desc">{{ fiche.description }}</span>
              </div>
              <div class="result-tags">
                <span v-for="tag in fiche.tags.slice(0, 2)" :key="tag" class="result-tag">
                  {{ tag }}
                </span>
              </div>
            </RouterLink>
          </div>

          <!-- Footer hint -->
          <div class="modal-footer">
            <span><kbd class="kbd">↑</kbd><kbd class="kbd">↓</kbd> naviguer</span>
            <span><kbd class="kbd">↵</kbd> ouvrir</span>
            <span><kbd class="kbd">esc</kbd> fermer</span>
          </div>

        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<script setup>
import { ref, watch, nextTick } from 'vue'
import { useRouter } from 'vue-router'
import { useSearchModal } from '../composables/useSearchModal'

const { isOpen, close } = useSearchModal()
const router = useRouter()

const query = ref('')
const results = ref([])
const loading = ref(false)
const selectedIndex = ref(0)
const inputRef = ref(null)
const listRef = ref(null)

let debounceTimer = null

watch(isOpen, async (val) => {
  if (val) {
    query.value = ''
    results.value = []
    selectedIndex.value = 0
    await nextTick()
    inputRef.value?.focus()
  }
})

watch(query, (val) => {
  clearTimeout(debounceTimer)
  if (!val.trim()) {
    results.value = []
    loading.value = false
    return
  }
  loading.value = true
  debounceTimer = setTimeout(() => fetchResults(val.trim()), 200)
})

async function fetchResults(q) {
  const params = new URLSearchParams({ q })
  const res = await fetch(`/search?${params}`)
  results.value = await res.json()
  selectedIndex.value = 0
  loading.value = false
}

function moveSelection(dir) {
  if (!results.value.length) return
  selectedIndex.value = (selectedIndex.value + dir + results.value.length) % results.value.length
}

function confirmSelection() {
  const fiche = results.value[selectedIndex.value]
  if (!fiche) return
  router.push(`/fiche/${fiche.id}`)
  close()
}

function typeColor(type) {
  return {
    pdf: 'result-badge-pdf',
    md: 'result-badge-md',
    txt: 'result-badge-txt',
  }[type] ?? ''
}
</script>

<style scoped>
.modal-backdrop {
  position: fixed;
  inset: 0;
  z-index: 200;
  background: rgb(var(--c-shadow) / 0.5);
  backdrop-filter: blur(4px);
  display: flex;
  align-items: flex-start;
  justify-content: center;
  padding-top: 12vh;
}

.modal-panel {
  width: 100%;
  max-width: 640px;
  background: rgb(var(--c-surface) / 0.97);
  border-radius: 16px;
  box-shadow: 0 24px 64px rgb(var(--c-shadow) / 0.25);
  border: 1px solid rgb(var(--c-ink) / 0.08);
  overflow: hidden;
}

.search-header {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 16px 20px;
}
.search-icon {
  width: 20px;
  height: 20px;
  color: rgb(var(--c-muted));
  flex-shrink: 0;
}
.search-input {
  flex: 1;
  background: transparent;
  border: none;
  outline: none;
  font-size: 17px;
  font-family: 'Montserrat', system-ui, sans-serif;
  color: rgb(var(--c-heading));
  caret-color: rgb(var(--c-accent));
}
.search-input::placeholder { color: rgb(var(--c-muted)); }

.kbd-hint {
  font-size: 11px;
  font-family: 'Montserrat', system-ui, sans-serif;
  background: rgb(var(--c-surface-2));
  color: rgb(var(--c-text-2));
  border: 1px solid rgb(var(--c-border));
  border-radius: 4px;
  padding: 2px 6px;
  flex-shrink: 0;
}

.modal-divider { height: 1px; background: rgb(var(--c-shadow) / 0.06); }

.results-list {
  max-height: 360px;
  overflow-y: auto;
  padding: 6px;
}

.results-empty {
  padding: 24px;
  text-align: center;
  font-size: 14px;
  color: rgb(var(--c-muted));
  font-family: 'Montserrat', system-ui, sans-serif;
}

.result-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 12px;
  border-radius: 10px;
  text-decoration: none;
  cursor: pointer;
  transition: background 120ms ease;
}
.result-item:hover,
.result-item-active { background: rgb(var(--c-accent) / 0.08); }

.result-badge {
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  padding: 2px 7px;
  border-radius: 5px;
  flex-shrink: 0;
}
.result-badge-pdf { background: rgb(var(--c-danger) / 0.12); color: rgb(var(--c-danger)); }
.result-badge-md  { background: rgb(var(--c-info) / 0.12); color: rgb(var(--c-info)); }
.result-badge-txt { background: rgb(var(--c-success) / 0.12);  color: rgb(var(--c-success)); }

.result-content {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 1px;
}
.result-title {
  font-size: 14px;
  font-weight: 600;
  color: rgb(var(--c-heading));
  font-family: 'Montserrat', system-ui, sans-serif;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.result-desc {
  font-size: 12px;
  color: rgb(var(--c-text-2));
  font-family: 'Montserrat', system-ui, sans-serif;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.result-tags {
  display: flex;
  gap: 4px;
  flex-shrink: 0;
}
.result-tag {
  font-size: 11px;
  background: rgb(var(--c-surface-2));
  color: rgb(var(--c-text-2));
  border-radius: 4px;
  padding: 1px 6px;
  font-family: 'Montserrat', system-ui, sans-serif;
}

.modal-footer {
  display: flex;
  gap: 16px;
  padding: 10px 20px;
  border-top: 1px solid rgb(var(--c-shadow) / 0.06);
  font-size: 11px;
  color: rgb(var(--c-muted));
  font-family: 'Montserrat', system-ui, sans-serif;
}
.kbd {
  display: inline-block;
  background: rgb(var(--c-surface-2));
  border: 1px solid rgb(var(--c-border));
  border-radius: 3px;
  padding: 1px 5px;
  font-size: 10px;
  color: rgb(var(--c-text-2));
  margin-right: 3px;
}

/* Transitions */
.modal-enter-active { transition: all 180ms ease-out; }
.modal-leave-active { transition: all 140ms ease-in; }
.modal-enter-from  { opacity: 0; }
.modal-leave-to    { opacity: 0; }
.modal-enter-from .modal-panel  { transform: translateY(-12px) scale(0.97); }
.modal-leave-to   .modal-panel  { transform: translateY(-8px) scale(0.98); }
.modal-enter-active .modal-panel,
.modal-leave-active .modal-panel { transition: transform 180ms ease-out; }
</style>
