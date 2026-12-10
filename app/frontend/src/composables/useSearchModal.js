import { ref } from 'vue'

// Singleton — état partagé entre App.vue et SearchModal.vue
const isOpen = ref(false)

export function useSearchModal() {
  function open() { isOpen.value = true }
  function close() { isOpen.value = false }
  return { isOpen, open, close }
}
