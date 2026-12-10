<template>
  <div class="min-h-[calc(100vh-56px)] flex items-center justify-center px-6">
    <div class="w-full max-w-md">
      <div class="bg-surface rounded-2xl shadow-sm border border-surface-border p-8">

        <h1 class="mb-1">Connexion</h1>
        <p class="text-text-secondary mb-8" style="font-size: 15px;">
          Pas encore de compte ?
          <RouterLink to="/register" class="text-accent hover:underline">S'inscrire</RouterLink>
        </p>

        <div v-if="error" class="mb-5 bg-red-500/10 border border-red-500/20 text-red-500 rounded-xl px-4 py-3 text-sm">
          {{ error }}
        </div>

        <form @submit.prevent="submit" class="space-y-4">
          <div>
            <label class="label">Email</label>
            <input v-model="form.email" type="email" required placeholder="you@example.com" class="input-field" />
          </div>
          <div>
            <label class="label">Mot de passe</label>
            <input v-model="form.password" type="password" required placeholder="••••••••" class="input-field" />
          </div>
          <button type="submit" :disabled="loading" class="btn-primary w-full justify-center mt-2 disabled:opacity-50">
            <svg v-if="loading" class="w-4 h-4 animate-spin" fill="none" viewBox="0 0 24 24">
              <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"/>
              <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 0 1 8-8v8z"/>
            </svg>
            {{ loading ? 'Connexion…' : 'Se connecter' }}
          </button>
        </form>

      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuth } from '../composables/useAuth'
import { useToast } from '../composables/useToast'

const { login } = useAuth()
const toast = useToast()
const router = useRouter()
const route = useRoute()

const form = reactive({ email: '', password: '' })
const loading = ref(false)
const error = ref('')

async function submit() {
  loading.value = true
  error.value = ''
  try {
    await login(form.email, form.password)
    // Retour à la page demandée, uniquement si c'est un chemin interne
    const { redirect } = route.query
    router.push(typeof redirect === 'string' && redirect.startsWith('/') ? redirect : '/')
  } catch (e) {
    error.value = e.message
    toast.error(e.message)
  } finally {
    loading.value = false
  }
}
</script>
