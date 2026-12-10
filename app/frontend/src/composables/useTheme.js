import { ref } from 'vue'

export const THEMES = [
  { id: 'light', nom: 'Clair', fond: '#F0F6FA', accent: '#E8845A' },
  { id: 'dark', nom: 'Sombre', fond: '#0F172A', accent: '#4DB8B8' },
  { id: 'monokai', nom: 'Monokai', fond: '#272822', accent: '#F92672' },
  { id: 'dracula', nom: 'Dracula', fond: '#282A36', accent: '#BD93F9' },
]

function initialTheme() {
  const saved = localStorage.getItem('babus_theme')
  if (THEMES.some(t => t.id === saved)) return saved
  // Reprend l'ancien réglage « mode sombre »
  return localStorage.getItem('babus_dark') === '1' ? 'dark' : 'light'
}

const theme = ref(initialTheme())
document.documentElement.dataset.theme = theme.value

export function useTheme() {
  function setTheme(id) {
    theme.value = id
    document.documentElement.dataset.theme = id
    localStorage.setItem('babus_theme', id)
  }
  return { theme, setTheme }
}
