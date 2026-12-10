<template>
  <div class="min-h-[calc(100vh-56px)] flex items-center justify-center px-6">
    <div class="w-full max-w-md">
      <div class="bg-surface rounded-2xl shadow-sm border border-surface-border p-8">

        <h1 class="mb-1">Créer un compte</h1>
        <p class="text-text-secondary mb-8" style="font-size: 15px;">
          Déjà inscrit ?
          <RouterLink to="/login" class="text-accent hover:underline">Se connecter</RouterLink>
        </p>

        <div v-if="error" class="mb-5 bg-red-500/10 border border-red-500/20 text-red-500 rounded-xl px-4 py-3 text-sm">
          {{ error }}
        </div>

        <form @submit.prevent="submit" class="space-y-4">
          <div>
            <label class="label">Nom d'utilisateur</label>
            <input v-model="form.username" type="text" required minlength="3" placeholder="johndoe" class="input-field" />
          </div>
          <div>
            <label class="label">Email</label>
            <input v-model="form.email" type="email" required placeholder="you@example.com" class="input-field" />
          </div>
          <div>
            <label class="label">Mot de passe</label>
            <input v-model="form.password" type="password" required minlength="8" placeholder="••••••••" class="input-field" />
            <p class="text-text-secondary mt-1" style="font-size: 12px;">8 caractères minimum, au moins une lettre et un chiffre.</p>
          </div>

          <div>
            <label class="label">Vérification anti-robot</label>
            <div class="flex items-center gap-2">
              <span class="flex-1 px-4 py-2.5 rounded-xl bg-surface-hover border border-surface-border text-sm select-none">
                {{ captcha.question || 'Chargement…' }}
              </span>
              <button type="button" @click="loadCaptcha" title="Nouvelle question"
                      class="px-3 py-2.5 rounded-xl border border-surface-border hover:bg-surface-hover text-sm">↻</button>
            </div>
            <input v-model="form.captcha_answer" type="text" inputmode="numeric" required
                   placeholder="Ta réponse" class="input-field mt-2" />
          </div>

          <!-- Honeypot : caché aux humains, rempli par les bots -->
          <input v-model="form.website" type="text" name="website" tabindex="-1" autocomplete="off"
                 class="hidden" aria-hidden="true" />

          <button type="submit" :disabled="loading" class="btn-primary w-full justify-center mt-2 disabled:opacity-50">
            <svg v-if="loading" class="w-4 h-4 animate-spin" fill="none" viewBox="0 0 24 24">
              <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"/>
              <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 0 1 8-8v8z"/>
            </svg>
            {{ loading ? 'Inscription…' : "S'inscrire" }}
          </button>
        </form>

      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuth } from '../composables/useAuth'
import { useToast } from '../composables/useToast'

const { register } = useAuth()
const toast = useToast()
const router = useRouter()

const form = reactive({ username: '', email: '', password: '', captcha_answer: '', website: '' })
const captcha = reactive({ question: '', token: '' })
const loading = ref(false)
const error = ref('')

async function loadCaptcha() {
  form.captcha_answer = ''
  try {
    const res = await fetch('/auth/captcha')
    const data = await res.json()
    captcha.question = data.question
    captcha.token = data.token
  } catch {
    captcha.question = 'Erreur de chargement'
  }
}

onMounted(loadCaptcha)

async function submit() {
  loading.value = true
  error.value = ''
  try {
    await register({
      username: form.username,
      email: form.email,
      password: form.password,
      captcha_token: captcha.token,
      captcha_answer: form.captcha_answer,
      website: form.website,
    })
    router.push('/')
  } catch (e) {
    error.value = e.message
    toast.error(e.message)
    await loadCaptcha()
  } finally {
    loading.value = false
  }
}
</script>
