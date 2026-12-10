<template>
  <div class="app-root min-h-screen flex flex-col relative pl-[52px]">

    <!-- Motifs décoratifs — uniquement sur les pages secondaires -->
    <div v-if="!isHome" class="fixed inset-0 pointer-events-none overflow-hidden" aria-hidden="true">

      <svg class="absolute -top-20 -right-20 w-[480px] h-[480px] opacity-[0.07]"
           viewBox="0 0 400 400" fill="none" xmlns="http://www.w3.org/2000/svg">
        <circle cx="200" cy="200" r="165" stroke="#1B3A5C" stroke-width="42"
                stroke-dasharray="870 200" stroke-linecap="round"/>
        <circle cx="200" cy="200" r="115" stroke="#4DB8B8" stroke-width="32"
                stroke-dasharray="610 180" stroke-linecap="round"
                transform="rotate(40 200 200)"/>
        <circle cx="200" cy="200" r="70"  stroke="#E8845A" stroke-width="24"
                stroke-dasharray="380 150" stroke-linecap="round"
                transform="rotate(80 200 200)"/>
      </svg>

      <svg class="absolute -bottom-24 -left-24 w-[380px] h-[380px] opacity-[0.05]"
           viewBox="0 0 400 400" fill="none" xmlns="http://www.w3.org/2000/svg"
           style="transform: rotate(180deg);">
        <circle cx="200" cy="200" r="160" stroke="#1B3A5C" stroke-width="38"
                stroke-dasharray="820 220" stroke-linecap="round"/>
        <circle cx="200" cy="200" r="110" stroke="#4DB8B8" stroke-width="28"
                stroke-dasharray="580 200" stroke-linecap="round"
                transform="rotate(40 200 200)"/>
        <circle cx="200" cy="200" r="68"  stroke="#E8845A" stroke-width="22"
                stroke-dasharray="360 160" stroke-linecap="round"
                transform="rotate(80 200 200)"/>
      </svg>

      <svg class="absolute top-1/2 -translate-y-1/2 -left-16 w-[180px] h-[180px] opacity-[0.05]"
           viewBox="0 0 200 200" fill="none" xmlns="http://www.w3.org/2000/svg">
        <circle cx="100" cy="100" r="85" stroke="#4DB8B8" stroke-width="20"
                stroke-dasharray="350 180" stroke-linecap="round"/>
        <circle cx="100" cy="100" r="55" stroke="#E8845A" stroke-width="16"
                stroke-dasharray="230 140" stroke-linecap="round"
                transform="rotate(60 100 100)"/>
      </svg>

    </div>

    <!-- Navbar masquée sur la home — navigation via le bandeau latéral -->
    <Navbar v-if="!isHome" />
    <Sidebar />
    <SearchModal />
    <Toast />
    <main class="flex-1 relative z-10">
      <RouterView />
    </main>

  </div>
</template>

<script setup>
import { computed, onMounted, onUnmounted } from 'vue'
import { useRoute } from 'vue-router'
import Navbar from './components/Navbar.vue'
import Sidebar from './components/Sidebar.vue'
import SearchModal from './components/SearchModal.vue'
import Toast from './components/Toast.vue'
import { useAuth } from './composables/useAuth'
import { useSearchModal } from './composables/useSearchModal'

const route = useRoute()
const isHome = computed(() => route.path === '/')

const { checkAuth } = useAuth()
onMounted(() => checkAuth())

// Raccourci global Ctrl/Cmd+K : ouvre/ferme la recherche rapide
const { open, close, isOpen } = useSearchModal()
function onKeydown(e) {
  if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
    e.preventDefault()
    isOpen.value ? close() : open()
  } else if (e.key === 'Escape' && isOpen.value) {
    close()
  }
}
onMounted(() => window.addEventListener('keydown', onKeydown))
onUnmounted(() => window.removeEventListener('keydown', onKeydown))
</script>
