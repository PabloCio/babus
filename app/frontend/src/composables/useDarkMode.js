import { ref } from 'vue'

const dark = ref(localStorage.getItem('babus_dark') === '1')
if (dark.value) document.documentElement.classList.add('dark')

export function useDarkMode() {
  function toggle() {
    dark.value = !dark.value
    if (dark.value) {
      document.documentElement.classList.add('dark')
      localStorage.setItem('babus_dark', '1')
    } else {
      document.documentElement.classList.remove('dark')
      localStorage.setItem('babus_dark', '0')
    }
  }
  return { dark, toggle }
}
