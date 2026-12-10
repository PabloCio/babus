import { ref, computed } from 'vue'

// Singleton — état partagé entre tous les composants
const token = ref(localStorage.getItem('babus_token'))
const user = ref(null)

export const ROLE_LABELS = {
  lecteur: 'Lecteur',
  contributeur: 'Contributeur',
  moderateur: 'Modérateur',
  admin: 'Admin',
}

export function useAuth() {
  const isAuthenticated = computed(() => !!token.value)
  // L'API refait ces contrôles : côté écran, on ne fait qu'afficher ou masquer
  const isAdmin = computed(() => user.value?.role === 'admin')
  const canModerate = computed(() => ['moderateur', 'admin'].includes(user.value?.role))
  const canContribute = computed(() => ['contributeur', 'moderateur', 'admin'].includes(user.value?.role))

  function authHeaders() {
    return token.value ? { Authorization: `Bearer ${token.value}` } : {}
  }

  async function checkAuth() {
    if (!token.value) return
    try {
      const res = await fetch('/auth/me', { headers: authHeaders() })
      if (res.ok) {
        user.value = await res.json()
      } else {
        logout()
      }
    } catch {
      logout()
    }
  }

  async function login(email, password) {
    const res = await fetch('/auth/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email, password }),
    })
    if (!res.ok) {
      const err = await res.json()
      throw new Error(err.detail || 'Erreur de connexion')
    }
    const data = await res.json()
    token.value = data.access_token
    localStorage.setItem('babus_token', data.access_token)
    await checkAuth()
  }

  async function register(payload) {
    const res = await fetch('/auth/register', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    })
    if (!res.ok) {
      const err = await res.json()
      const detail = err.detail
      const msg = Array.isArray(detail)
        ? (detail[0]?.msg || "Erreur lors de l'inscription")
        : (detail || "Erreur lors de l'inscription")
      throw new Error(msg)
    }
    const data = await res.json()
    token.value = data.access_token
    localStorage.setItem('babus_token', data.access_token)
    await checkAuth()
  }

  function logout() {
    token.value = null
    user.value = null
    localStorage.removeItem('babus_token')
  }

  return { user, isAuthenticated, isAdmin, canModerate, canContribute, checkAuth, login, register, logout, authHeaders }
}
