<template>
  <!-- Pliée : rail d'icônes ; dépliée : panneau complet -->
  <div class="sidebar-panel fixed left-0 top-0 h-full z-50 flex flex-col"
       :class="isOpen ? 'w-[284px]' : 'w-[52px] is-collapsed'">

    <!-- Header : le bouton menu est le seul contrôle pour plier / déplier -->
    <div class="sidebar-header pt-6 pb-4">
      <div class="flex items-center gap-4">
        <button
          @click="toggle"
          class="menu-btn flex-shrink-0"
          :title="isOpen ? 'Plier le menu' : 'Déplier le menu'"
          :aria-label="isOpen ? 'Plier le menu' : 'Déplier le menu'"
          :aria-expanded="isOpen"
        >
          <svg class="nav-icon" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M4 6h16M4 12h16M4 18h16"/>
          </svg>
        </button>
        <span class="sb-label font-display font-bold tracking-wide" style="font-size: 22px; color: rgb(var(--c-heading));">BABUS</span>
      </div>
      <p class="sb-label mt-1 italic" style="font-size: 13px; color: rgb(var(--c-text-2)); padding-left: 3.5rem;">Base de connaissances</p>
    </div>

    <div class="separator mx-2" />

    <!-- Navigation -->
    <nav class="sidebar-nav flex-1 py-6 space-y-1 overflow-y-auto overflow-x-hidden">

      <RouterLink to="/" class="sidebar-item" title="Accueil" active-class="sidebar-item-active">
        <svg class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M3 12l2-2m0 0l7-7 7 7m-9 2v8m4-8v8m-7 0h14"/>
        </svg>
        <span class="sb-label">Accueil</span>
      </RouterLink>

      <RouterLink to="/recherche" class="sidebar-item" title="Rechercher" active-class="sidebar-item-active">
        <svg class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M21 21l-4.35-4.35M17 11A6 6 0 1 1 5 11a6 6 0 0 1 12 0z"/>
        </svg>
        <span class="sb-label">Rechercher</span>
      </RouterLink>

      <RouterLink v-if="canContribute" to="/upload" class="sidebar-item" title="Uploader" active-class="sidebar-item-active">
        <svg class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M4 16v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2M12 12V4m0 0L8 8m4-4 4 4"/>
        </svg>
        <span class="sb-label">Uploader</span>
      </RouterLink>

      <RouterLink v-if="canContribute" to="/creer" class="sidebar-item" title="Créer une fiche" active-class="sidebar-item-active">
        <svg class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M16.862 4.487l1.687-1.688a1.875 1.875 0 112.652 2.652L10.582 16.07a4.5 4.5 0 01-1.897 1.13L6 18l.8-2.685a4.5 4.5 0 011.13-1.897l8.932-8.931z"/>
        </svg>
        <span class="sb-label">Créer une fiche</span>
      </RouterLink>

      <RouterLink v-if="canContribute" to="/mes-fiches" class="sidebar-item" title="Mes fiches" active-class="sidebar-item-active">
        <svg class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/>
        </svg>
        <span class="sb-label">Mes fiches</span>
      </RouterLink>

      <RouterLink to="/tags" class="sidebar-item" title="Tags" active-class="sidebar-item-active">
        <svg class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M7 7h.01M7 3h5c.512 0 1.024.195 1.414.586l7 7a2 2 0 010 2.828l-7 7a2 2 0 01-2.828 0l-7-7A1.994 1.994 0 013 12V7a4 4 0 014-4z"/>
        </svg>
        <span class="sb-label">Tags</span>
      </RouterLink>

      <!-- Modération — modérateurs et admins -->
      <RouterLink v-if="canModerate" to="/moderation" class="sidebar-item" title="Modération" active-class="sidebar-item-active">
        <svg class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M3 21V5a1 1 0 011-1h11l-2 4 2 4H4"/>
        </svg>
        <span class="sb-label">Modération</span>
      </RouterLink>

      <!-- Admin — admin uniquement -->
      <RouterLink v-if="isAdmin" to="/admin" class="sidebar-item" title="Admin" active-class="sidebar-item-active">
        <svg class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z"/><path stroke-linecap="round" stroke-linejoin="round" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/>
        </svg>
        <span class="sb-label">Admin</span>
      </RouterLink>

      <div class="py-3"><div class="separator" /></div>

      <!-- FAVORIS — connecté uniquement -->
      <div v-if="isAuthenticated">
        <button @click="toggleSection('fav')" class="sidebar-item w-full justify-between" title="Favoris">
          <span class="flex items-center gap-4">
            <svg class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" d="M11.049 2.927c.3-.921 1.603-.921 1.902 0l1.519 4.674a1 1 0 00.95.69h4.915c.969 0 1.371 1.24.588 1.81l-3.976 2.888a1 1 0 00-.363 1.118l1.518 4.674c.3.922-.755 1.688-1.538 1.118l-3.976-2.888a1 1 0 00-1.176 0l-3.976 2.888c-.783.57-1.838-.197-1.538-1.118l1.518-4.674a1 1 0 00-.363-1.118l-3.976-2.888c-.784-.57-.38-1.81.588-1.81h4.914a1 1 0 00.951-.69l1.519-4.674z"/>
            </svg>
            <span class="sb-label">Favoris</span>
          </span>
          <div class="sb-label flex items-center gap-1">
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
              class="flex-1 text-xs px-2 py-1.5 rounded-lg border border-surface-border focus:outline-none focus:border-accent bg-surface"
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
            <div v-if="dossiers.length === 0" class="px-3 py-2 text-xs" style="color: rgb(var(--c-muted));">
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
        <span class="sb-label">Se connecter</span>
      </RouterLink>

      <!-- HISTORIQUE -->
      <div v-if="history.length > 0" class="mt-1">
        <button @click="toggleSection('hist')" class="sidebar-item w-full justify-between" title="Récemment vus">
          <span class="flex items-center gap-4">
            <svg class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/>
            </svg>
            <span class="sb-label">Récemment vus</span>
          </span>
          <svg class="sb-label w-3.5 h-3.5 transition-transform duration-200 flex-shrink-0" :class="histOpen ? 'rotate-90' : ''"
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
    <div class="separator mx-2" />
    <div class="sidebar-footer py-5">
      <!-- Choix du thème -->
      <button @click="toggleSection('theme')" class="auth-btn w-full mb-2" title="Thème" :aria-expanded="isOpen && themeOpen">
        <svg class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M12 3a9 9 0 100 18c.8 0 1.5-.7 1.5-1.5 0-.4-.15-.74-.39-1-.23-.26-.38-.6-.38-1 0-.83.67-1.5 1.5-1.5H16a5 5 0 005-5c0-4.42-4.03-8-9-8zM7.5 11.5h.01M10.5 7.5h.01M15 7.5h.01"/>
        </svg>
        <span class="sb-label">Thème : {{ themeNom }}</span>
      </button>
      <Transition name="expand">
        <div v-if="isOpen && themeOpen" class="mb-2 grid grid-cols-2 gap-1">
          <button
            v-for="t in THEMES" :key="t.id"
            @click="setTheme(t.id)"
            class="theme-choice" :class="{ 'theme-choice--active': theme === t.id }"
            :aria-pressed="theme === t.id"
          >
            <span class="theme-dot" :style="{ background: t.fond, borderColor: t.accent }" />
            {{ t.nom }}
          </button>
        </div>
      </Transition>

      <!-- Connecté : info user + logout -->
      <div v-if="isAuthenticated" class="space-y-2">
        <RouterLink to="/profil" class="profile-link text-xs flex items-center gap-1.5 group" style="color: rgb(var(--c-text-2));" :title="user?.username">
          <svg class="w-3 h-3 flex-shrink-0" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"/>
          </svg>
          <span class="sb-label group-hover:underline">{{ user?.username }}</span>
        </RouterLink>
        <button @click="handleLogout" class="auth-btn w-full" title="Se déconnecter">
          <svg class="nav-icon flex-shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M15.75 9V5.25A2.25 2.25 0 0 0 13.5 3h-6a2.25 2.25 0 0 0-2.25 2.25v13.5A2.25 2.25 0 0 0 7.5 21h6a2.25 2.25 0 0 0 2.25-2.25V15m-6-6 3-3m0 0 3 3m-3-3v12"/>
          </svg>
          <span class="sb-label">Se déconnecter</span>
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
import { useTheme, THEMES } from '../composables/useTheme'
import { useHistory } from '../composables/useHistory'

const { isOpen, toggle } = useSidebar()
const { isAuthenticated, isAdmin, canContribute, canModerate, user, authHeaders, logout } = useAuth()
const toast = useToast()
const router = useRouter()
const { theme, setTheme } = useTheme()
const themeNom = computed(() => THEMES.find(t => t.id === theme.value)?.nom)
const themeOpen = ref(false)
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
  const section = { fav: favOpen, hist: histOpen, theme: themeOpen }[name]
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
  background: rgb(var(--c-surface) / 0.9);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  border-radius: 0 16px 16px 0;
  box-shadow: 8px 0 32px rgb(var(--c-shadow) / 0.12);
  border-right: 1px solid rgb(var(--c-ink) / 0.08);
  overflow: hidden;
  white-space: nowrap;
  transition: width 250ms ease-out;
}

/* Même mise en page pliée ou dépliée : les icônes ne bougent pas,
   seule la largeur change et les libellés apparaissent en fondu. */
.sidebar-header,
.sidebar-nav,
.sidebar-footer { padding-left: 0.375rem; padding-right: 0.375rem; }
.sb-label { transition: opacity 200ms ease-out; }
.is-collapsed .sb-label { opacity: 0; pointer-events: none; }

.menu-btn { padding: 0.625rem; border-radius: 0.625rem; transition: background 150ms ease; }
.menu-btn:hover { background: rgb(var(--c-cta) / 0.08); }
.menu-btn .nav-icon { color: rgb(var(--c-heading)); }
.menu-btn:hover .nav-icon { color: rgb(var(--c-cta)); }

.separator { height: 1px; background: rgb(var(--c-shadow) / 0.06); }
.nav-icon { width: 20px; height: 20px; color: rgb(var(--c-accent)); }

.sidebar-item {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 0.625rem;
  overflow: hidden;
  border-radius: 0.625rem;
  font-size: 16px;
  font-weight: 500;
  font-family: 'Montserrat', system-ui, sans-serif;
  letter-spacing: 0.02em;
  color: rgb(var(--c-text));
  cursor: pointer;
  transition: color 150ms ease, transform 150ms ease;
  width: 100%;
}
.sidebar-item:hover { color: rgb(var(--c-cta)); }
.sidebar-panel:not(.is-collapsed) .sidebar-item:hover { transform: translateX(4px); }
.sidebar-item:hover .nav-icon { color: rgb(var(--c-cta)); }
.sidebar-item-active { color: rgb(var(--c-cta)) !important; }
.sidebar-item-active .nav-icon { color: rgb(var(--c-cta)) !important; }

.sidebar-subitem {
  display: flex;
  padding: 0.5rem 0.75rem;
  border-radius: 0.5rem;
  font-size: 13px;
  font-family: 'Montserrat', system-ui, sans-serif;
  letter-spacing: 0.03em;
  color: rgb(var(--c-text-2));
  transition: color 150ms ease, transform 150ms ease;
  text-decoration: none;
}
.sidebar-subitem:hover { color: rgb(var(--c-cta)); transform: translateX(4px); }

.hist-type {
  flex-shrink: 0;
  font-size: 10px;
  font-weight: 700;
  text-transform: uppercase;
  padding: 0.05rem 0.35rem;
  border-radius: 4px;
}
.hist-type--pdf { background: rgb(var(--c-danger) / 0.12); color: rgb(var(--c-danger)); }
.hist-type--md  { background: rgb(var(--c-info) / 0.12); color: rgb(var(--c-info)); }
.hist-type--txt { background: rgb(var(--c-success) / 0.12);  color: rgb(var(--c-success)); }

.auth-btn {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 0.625rem;
  overflow: hidden;
  border-radius: 0.625rem;
  font-size: 15px;
  font-weight: 500;
  font-family: 'Montserrat', system-ui, sans-serif;
  color: rgb(var(--c-text-2));
  cursor: pointer;
  border: 1px solid rgb(var(--c-shadow) / 0.08);
  background: rgb(var(--c-shadow) / 0.03);
  transition: color 150ms ease, background 150ms ease;
  width: 100%;
}
.auth-btn { padding-left: calc(0.625rem - 1px); }
.auth-btn .nav-icon { color: rgb(var(--c-text-2)); }
.profile-link { padding-left: 0.625rem; overflow: hidden; }
.profile-link svg { width: 20px; height: 20px; }
.auth-btn:hover { color: rgb(var(--c-cta)); background: rgb(var(--c-cta) / 0.06); }
.auth-btn:hover .nav-icon { color: rgb(var(--c-cta)); }

.theme-choice {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.45rem 0.6rem;
  border-radius: 0.5rem;
  border: 1px solid transparent;
  font-size: 13px;
  color: rgb(var(--c-text-2));
}
.theme-choice:hover { color: rgb(var(--c-cta)); }
.theme-choice--active { border-color: rgb(var(--c-accent)); color: rgb(var(--c-text)); }
.theme-dot { width: 14px; height: 14px; flex-shrink: 0; border-radius: 9999px; border: 3px solid; }

.expand-enter-active, .expand-leave-active { transition: all 0.2s ease; overflow: hidden; }
.expand-enter-from, .expand-leave-to { opacity: 0; max-height: 0; }
.expand-enter-to, .expand-leave-from { opacity: 1; max-height: 300px; }
</style>
