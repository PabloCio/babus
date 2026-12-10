<template>
  <!-- Bouton flèche — seul et unique contrôle -->
  <button
    @click="toggle"
    class="arrow-btn fixed top-1/2 -translate-y-1/2 z-[60] flex items-center justify-center rounded-full transition-all duration-[250ms] ease-out"
    :class="isOpen ? 'w-8 h-8' : 'w-6 h-6'"
    :style="{ left: isOpen ? '292px' : '40px' }"
    aria-label="Ouvrir/Fermer le menu"
  >
    <svg
      class="arrow-icon w-4 h-4 transition-transform duration-[250ms]"
      :class="isOpen ? 'rotate-180' : ''"
      fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"
    >
      <path stroke-linecap="round" stroke-linejoin="round" d="M9 18l6-6-6-6"/>
    </svg>
  </button>

  <!-- Panneau glassmorphism -->
  <!-- Pliée : rail d'icônes ; dépliée : panneau complet -->
  <div class="sidebar-panel fixed left-0 top-0 h-full z-50 flex flex-col"
       :class="isOpen ? 'w-[284px]' : 'w-[52px] is-collapsed'">

    <!-- Header -->
    <div class="sidebar-header px-7 pt-8 pb-6">
      <span class="font-display font-bold tracking-wide" style="font-size: 22px; color: #1B2A4A;">{{ isOpen ? 'BABUS' : 'B' }}</span>
      <p class="label mt-1 italic" style="font-size: 13px; color: #6B7280;">Base de connaissances</p>
    </div>

    <div class="separator mx-6" />

    <!-- Navigation -->
    <nav class="sidebar-nav flex-1 px-4 py-6 space-y-1 overflow-y-auto overflow-x-hidden">

      <RouterLink to="/" class="sidebar-item" title="Accueil" active-class="sidebar-item-active">
        <svg class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M3 12l2-2m0 0l7-7 7 7m-9 2v8m4-8v8m-7 0h14"/>
        </svg>
        <span class="label">Accueil</span>
      </RouterLink>

      <RouterLink to="/recherche" class="sidebar-item" title="Rechercher" active-class="sidebar-item-active">
        <svg class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M21 21l-4.35-4.35M17 11A6 6 0 1 1 5 11a6 6 0 0 1 12 0z"/>
        </svg>
        <span class="label">Rechercher</span>
      </RouterLink>

      <RouterLink to="/upload" class="sidebar-item" title="Uploader" active-class="sidebar-item-active">
        <svg class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M4 16v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2M12 12V4m0 0L8 8m4-4 4 4"/>
        </svg>
        <span class="label">Uploader</span>
      </RouterLink>

      <RouterLink to="/creer" class="sidebar-item" title="Créer une fiche" active-class="sidebar-item-active">
        <svg class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M16.862 4.487l1.687-1.688a1.875 1.875 0 112.652 2.652L10.582 16.07a4.5 4.5 0 01-1.897 1.13L6 18l.8-2.685a4.5 4.5 0 011.13-1.897l8.932-8.931z"/>
        </svg>
        <span class="label">Créer une fiche</span>
      </RouterLink>

      <RouterLink to="/tags" class="sidebar-item" title="Tags" active-class="sidebar-item-active">
        <svg class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M7 7h.01M7 3h5c.512 0 1.024.195 1.414.586l7 7a2 2 0 010 2.828l-7 7a2 2 0 01-2.828 0l-7-7A1.994 1.994 0 013 12V7a4 4 0 014-4z"/>
        </svg>
        <span class="label">Tags</span>
      </RouterLink>

      <!-- Admin — admin uniquement -->
      <RouterLink v-if="isAdmin" to="/admin" class="sidebar-item" title="Admin" active-class="sidebar-item-active">
        <svg class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z"/><path stroke-linecap="round" stroke-linejoin="round" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/>
        </svg>
        <span class="label">Admin</span>
      </RouterLink>

      <div class="py-3"><div class="separator" /></div>

      <!-- FAVORIS — connecté uniquement -->
      <div v-if="isAuthenticated">
        <button @click="toggleSection('fav')" class="sidebar-item w-full justify-between" title="Favoris">
          <span class="flex items-center gap-4">
            <svg class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" d="M11.049 2.927c.3-.921 1.603-.921 1.902 0l1.519 4.674a1 1 0 00.95.69h4.915c.969 0 1.371 1.24.588 1.81l-3.976 2.888a1 1 0 00-.363 1.118l1.518 4.674c.3.922-.755 1.688-1.538 1.118l-3.976-2.888a1 1 0 00-1.176 0l-3.976 2.888c-.783.57-1.838-.197-1.538-1.118l1.518-4.674a1 1 0 00-.363-1.118l-3.976-2.888c-.784-.57-.38-1.81.588-1.81h4.914a1 1 0 00.951-.69l1.519-4.674z"/>
            </svg>
            <span class="label">Favoris</span>
          </span>
          <div class="label flex items-center gap-1">
            <!-- Bouton + pour créer un dossier -->
            <button
              @click.stop="showNewDossier = !showNewDossier"
              class="w-5 h-5 flex items-center justify-center rounded text-text-muted hover:text-accent transition-colors"
              title="Nouveau dossier"
            >
              <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M12 4v16m8-8H4"/>
              </svg>
            </button>
            <svg class="w-3.5 h-3.5 transition-transform duration-200 flex-shrink-0" :class="favOpen ? 'rotate-90' : ''"
                 fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" d="M9 18l6-6-6-6"/>
            </svg>
          </div>
        </button>

        <!-- Input inline nouveau dossier -->
        <Transition name="expand">
          <div v-if="isOpen && showNewDossier" class="mt-1 ml-9 flex gap-1">
            <input
              v-model="newDossierNom"
              @keydown.enter="createDossier"
              @keydown.esc="showNewDossier = false"
              type="text"
              placeholder="Nom du dossier…"
              class="flex-1 text-xs px-2 py-1.5 rounded-lg border border-surface-border focus:outline-none focus:border-accent bg-white"
              autofocus
            />
            <button @click="createDossier" class="px-2 py-1 rounded-lg bg-accent/10 text-accent text-xs hover:bg-accent/20 transition-colors">
              ✓
            </button>
          </div>
        </Transition>

        <!-- Liste des dossiers -->
        <Transition name="expand">
          <div v-if="isOpen && favOpen" class="mt-0.5 ml-9 space-y-0.5">
            <div v-if="dossiers.length === 0" class="px-3 py-2 text-xs" style="color: #9CA3AF;">
              Aucun dossier
            </div>
            <div
              v-for="d in dossiers" :key="d.id"
              class="group flex items-center justify-between"
            >
              <RouterLink :to="`/favoris?dossier=${d.id}`" class="sidebar-subitem flex-1">
                {{ d.nom }}
              </RouterLink>
              <button
                @click="deleteDossier(d.id)"
                class="opacity-0 group-hover:opacity-100 mr-1 text-text-muted hover:text-red-400 transition-all"
                title="Supprimer"
              >
                <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M19 7l-.867 12.142A2 2 0 0 1 16.138 21H7.862a2 2 0 0 1-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v3M4 7h16"/>
                </svg>
              </button>
            </div>
          </div>
        </Transition>
      </div>

      <!-- Se connecter — non connecté -->
      <RouterLink v-else to="/login" class="sidebar-item" title="Se connecter" active-class="sidebar-item-active">
        <svg class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M15.75 9V5.25A2.25 2.25 0 0 0 13.5 3h-6a2.25 2.25 0 0 0-2.25 2.25v13.5A2.25 2.25 0 0 0 7.5 21h6a2.25 2.25 0 0 0 2.25-2.25V15M12 9l-3 3m0 0 3 3m-3-3h12.75"/>
        </svg>
        <span class="label">Se connecter</span>
      </RouterLink>

      <!-- HISTORIQUE -->
      <div v-if="history.length > 0" class="mt-1">
        <button @click="toggleSection('hist')" class="sidebar-item w-full justify-between" title="Récemment vus">
          <span class="flex items-center gap-4">
            <svg class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/>
            </svg>
            <span class="label">Récemment vus</span>
          </span>
          <svg class="label w-3.5 h-3.5 transition-transform duration-200 flex-shrink-0" :class="histOpen ? 'rotate-90' : ''"
               fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M9 18l6-6-6-6"/>
          </svg>
        </button>

        <Transition name="expand">
          <div v-if="isOpen && histOpen" class="mt-0.5 ml-9 space-y-0.5">
            <RouterLink
              v-for="f in history"
              :key="f.id"
              :to="`/fiche/${f.id}`"
              class="sidebar-subitem flex items-center gap-2"
            >
              <span class="hist-type" :class="histTypeColor(f.filetype)">{{ f.filetype }}</span>
              <span class="truncate">{{ f.titre }}</span>
            </RouterLink>
          </div>
        </Transition>
      </div>

    </nav>

    <!-- Footer -->
    <div class="separator mx-6" />
    <div class="sidebar-footer px-4 py-5">
      <!-- Toggle dark mode -->
      <button @click="toggleDark" class="auth-btn w-full mb-2" :title="dark ? 'Passer en mode clair' : 'Passer en mode sombre'">
        <svg v-if="dark" class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364-6.364l-.707.707M6.343 17.657l-.707.707M17.657 17.657l-.707-.707M6.343 6.343l-.707-.707M12 7a5 5 0 100 10A5 5 0 0012 7z"/>
        </svg>
        <svg v-else class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M21 12.79A9 9 0 1111.21 3 7 7 0 0021 12.79z"/>
        </svg>
        <span class="label">{{ dark ? 'Mode clair' : 'Mode sombre' }}</span>
      </button>

      <!-- Connecté : info user + logout -->
      <div v-if="isAuthenticated" class="space-y-2">
        <RouterLink to="/profil" class="profile-link px-3 text-xs flex items-center gap-1.5 group" style="color: #6B7280;" :title="user?.username">
          <svg class="w-3 h-3 flex-shrink-0" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"/>
          </svg>
          <span class="label group-hover:underline">{{ user?.username }}</span>
        </RouterLink>
        <button @click="handleLogout" class="auth-btn w-full" title="Se déconnecter">
          <svg class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M15.75 9V5.25A2.25 2.25 0 0 0 13.5 3h-6a2.25 2.25 0 0 0-2.25 2.25v13.5A2.25 2.25 0 0 0 7.5 21h6a2.25 2.25 0 0 0 2.25-2.25V15m-6-6 3-3m0 0 3 3m-3-3v12"/>
          </svg>
          <span class="label">Se déconnecter</span>
        </button>
      </div>
    </div>

  </div>
</template>

<script setup>
import { ref, watch, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useSidebar } from '../composables/useSidebar'
import { useAuth } from '../composables/useAuth'
import { useToast } from '../composables/useToast'
import { useDarkMode } from '../composables/useDarkMode'
import { useHistory } from '../composables/useHistory'

const { isOpen, toggle } = useSidebar()
const { isAuthenticated, user, authHeaders, logout } = useAuth()
const isAdmin = computed(() => user.value?.role === 'admin')
const toast = useToast()
const router = useRouter()
const { dark, toggle: toggleDark } = useDarkMode()
const { getHistory } = useHistory()

const favOpen = ref(false)
const showNewDossier = ref(false)
const newDossierNom = ref('')
const dossiers = ref([])

const histOpen = ref(false)
const history = ref(getHistory().slice(0, 5))

watch(histOpen, (val) => { if (val) history.value = getHistory().slice(0, 5) })
watch(isOpen, () => { history.value = getHistory().slice(0, 5) })

// Rail plié : cliquer sur une section déplie la barre et ouvre la section
function toggleSection(name) {
  const section = name === 'fav' ? favOpen : histOpen
  if (!isOpen.value) {
    toggle()
    section.value = true
  } else {
    section.value = !section.value
  }
}

function histTypeColor(type) {
  return { pdf: 'hist-type--pdf', md: 'hist-type--md', txt: 'hist-type--txt' }[type] ?? ''
}

// Charge les dossiers quand l'utilisateur se connecte ou ouvre les favoris
async function loadDossiers() {
  if (!isAuthenticated.value) return
  try {
    const res = await fetch('/favoris/dossiers', { headers: authHeaders() })
    if (res.ok) dossiers.value = await res.json()
  } catch {}
}

watch(isAuthenticated, (val) => { if (val) loadDossiers() }, { immediate: true })
watch(favOpen, (val) => { if (val) loadDossiers() })

async function createDossier() {
  const nom = newDossierNom.value.trim()
  if (!nom) return
  const res = await fetch('/favoris/dossiers', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', ...authHeaders() },
    body: JSON.stringify({ nom }),
  })
  if (res.ok) {
    const d = await res.json()
    dossiers.value.push(d)
    newDossierNom.value = ''
    showNewDossier.value = false
    favOpen.value = true
    toast.success('Dossier créé')
  }
}

async function deleteDossier(id) {
  await fetch(`/favoris/dossiers/${id}`, { method: 'DELETE', headers: authHeaders() })
  dossiers.value = dossiers.value.filter(d => d.id !== id)
  toast.success('Dossier supprimé')
}

function handleLogout() {
  logout()
  toast.success('Déconnecté')
  router.push('/')
}
</script>

<style scoped>
.sidebar-panel {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  border-radius: 0 16px 16px 0;
  box-shadow: 8px 0 32px rgba(27, 42, 74, 0.12);
  border-right: 1px solid rgba(27, 42, 74, 0.08);
  transition: width 250ms ease-out;
}

.is-collapsed .label { display: none; }
.is-collapsed .sidebar-header { padding-left: 0; padding-right: 0; text-align: center; }
.is-collapsed .sidebar-nav,
.is-collapsed .sidebar-footer { padding-left: 0.375rem; padding-right: 0.375rem; }
.is-collapsed .separator { margin-left: 0.5rem; margin-right: 0.5rem; }
.is-collapsed .sidebar-item,
.is-collapsed .auth-btn { padding: 0.625rem 0; }
.is-collapsed .nav-icon { width: 20px; height: 20px; }
.is-collapsed .sidebar-item,
.is-collapsed .auth-btn,
.is-collapsed .profile-link { justify-content: center; }
.is-collapsed .sidebar-item:hover { transform: none; }
.is-collapsed .profile-link { padding-left: 0; padding-right: 0; }
.is-collapsed .profile-link svg { width: 20px; height: 20px; }

.arrow-btn {
  background: rgba(255, 255, 255, 0.94);
  border: 1px solid rgba(27, 42, 74, 0.12);
  box-shadow: 2px 0 10px rgba(27, 42, 74, 0.1);
}
.arrow-icon { color: #1B2A4A; }
.arrow-btn:hover .arrow-icon { color: #E07840; }

.separator { height: 1px; background: rgba(0, 0, 0, 0.06); }
.nav-icon { width: 22px; height: 22px; color: #4AADCE; }

.sidebar-item {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 0.75rem 0.875rem;
  border-radius: 0.625rem;
  font-size: 16px;
  font-weight: 500;
  font-family: 'Montserrat', system-ui, sans-serif;
  letter-spacing: 0.02em;
  color: #2D3748;
  cursor: pointer;
  transition: color 150ms ease, transform 150ms ease;
  width: 100%;
}
.sidebar-item:hover { color: #E07840; transform: translateX(4px); }
.sidebar-item:hover .nav-icon { color: #E07840; }
.sidebar-item-active { color: #E07840 !important; }
.sidebar-item-active .nav-icon { color: #E07840 !important; }

.sidebar-subitem {
  display: flex;
  padding: 0.5rem 0.75rem;
  border-radius: 0.5rem;
  font-size: 13px;
  font-family: 'Montserrat', system-ui, sans-serif;
  letter-spacing: 0.03em;
  color: #6B7280;
  transition: color 150ms ease, transform 150ms ease;
  text-decoration: none;
}
.sidebar-subitem:hover { color: #E07840; transform: translateX(4px); }

.hist-type {
  flex-shrink: 0;
  font-size: 10px;
  font-weight: 700;
  text-transform: uppercase;
  padding: 0.05rem 0.35rem;
  border-radius: 4px;
}
.hist-type--pdf { background: rgba(239,68,68,0.12); color: #EF4444; }
.hist-type--md  { background: rgba(59,130,246,0.12); color: #3B82F6; }
.hist-type--txt { background: rgba(34,197,94,0.12);  color: #22C55E; }

.auth-btn {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 0.75rem 0.875rem;
  border-radius: 0.625rem;
  font-size: 15px;
  font-weight: 500;
  font-family: 'Montserrat', system-ui, sans-serif;
  color: #6B7280;
  cursor: pointer;
  border: 1px solid rgba(0, 0, 0, 0.08);
  background: rgba(0, 0, 0, 0.03);
  transition: color 150ms ease, background 150ms ease;
  width: 100%;
}
.auth-btn .nav-icon { color: #6B7280; }
.auth-btn:hover { color: #E07840; background: rgba(224, 120, 64, 0.06); }
.auth-btn:hover .nav-icon { color: #E07840; }

.expand-enter-active, .expand-leave-active { transition: all 0.2s ease; overflow: hidden; }
.expand-enter-from, .expand-leave-to { opacity: 0; max-height: 0; }
.expand-enter-to, .expand-leave-from { opacity: 1; max-height: 300px; }
</style>

<style>
/* Dark mode overrides pour les éléments scoped de la sidebar */
.dark .sidebar-panel {
  background: rgba(15, 23, 42, 0.96);
  box-shadow: 8px 0 32px rgba(0, 0, 0, 0.35);
  border-right-color: rgba(255, 255, 255, 0.06);
}
.dark .arrow-btn {
  background: rgba(15, 23, 42, 0.95);
  border-color: rgba(255, 255, 255, 0.1);
}
.dark .arrow-icon { color: #CBD5E1; }
.dark .separator { background: rgba(255, 255, 255, 0.07); }
.dark .sidebar-item { color: #CBD5E1; }
.dark .sidebar-item:hover { color: #E07840; }
.dark .sidebar-subitem { color: #94A3B8; }
.dark .sidebar-subitem:hover { color: #E07840; }
.dark .auth-btn {
  color: #94A3B8;
  border-color: rgba(255, 255, 255, 0.08);
  background: rgba(255, 255, 255, 0.04);
}
.dark .auth-btn .nav-icon { color: #94A3B8; }
</style>
