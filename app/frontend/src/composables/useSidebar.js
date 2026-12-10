import { ref } from 'vue'

// Singleton module-level : l'état persiste entre les pages sans réinstanciation
const isOpen = ref(false)

export function useSidebar() {
  function toggle() { isOpen.value = !isOpen.value }
  return { isOpen, toggle }
}
