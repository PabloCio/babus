<template>
  <div class="max-w-2xl mx-auto px-6 py-10">

    <h1 class="font-display font-bold text-2xl mb-8" style="color: rgb(var(--c-heading));">Mon profil</h1>

    <!-- Infos compte -->
    <div class="card mb-6">
      <h2 class="font-semibold text-base mb-4" style="color: rgb(var(--c-heading));">Informations</h2>
      <div class="space-y-3 text-sm">
        <div class="flex justify-between items-center">
          <span style="color: rgb(var(--c-muted));">Email</span>
          <span class="font-medium" style="color: rgb(var(--c-text));">{{ user?.email }}</span>
        </div>
        <div class="flex justify-between items-center">
          <span style="color: rgb(var(--c-muted));">Rôle</span>
          <span
            class="text-xs px-2 py-0.5 rounded-full font-medium"
            :style="user?.role === 'admin' ? 'background:rgb(var(--c-warning) / .16);color:rgb(var(--c-warning));' : 'background:rgb(var(--c-info) / .12);color:rgb(var(--c-info));'"
          >{{ ROLE_LABELS[user?.role] }}</span>
        </div>
      </div>
    </div>

    <!-- Changer le nom d'utilisateur -->
    <div class="card mb-6">
      <h2 class="font-semibold text-base mb-4" style="color: rgb(var(--c-heading));">Nom d'utilisateur</h2>
      <div class="flex gap-3">
        <input
          v-model="newUsername"
          type="text"
          class="input-field flex-1"
          :placeholder="user?.username"
        />
        <button
          @click="saveUsername"
          :disabled="!newUsername.trim() || savingUsername"
          class="btn-primary px-5 disabled:opacity-40"
        >{{ savingUsername ? '…' : 'Enregistrer' }}</button>
      </div>
    </div>

    <!-- Changer le mot de passe -->
    <div class="card">
      <h2 class="font-semibold text-base mb-4" style="color: rgb(var(--c-heading));">Changer le mot de passe</h2>
      <div class="space-y-3">
        <div>
          <label class="label">Mot de passe actuel</label>
          <input v-model="pwForm.current" type="password" class="input-field" />
        </div>
        <div>
          <label class="label">Nouveau mot de passe</label>
          <input v-model="pwForm.next" type="password" class="input-field" />
        </div>
        <div>
          <label class="label">Confirmer</label>
          <input v-model="pwForm.confirm" type="password" class="input-field" />
        </div>
        <div class="flex justify-end pt-1">
          <button
            @click="savePassword"
            :disabled="!canSavePassword || savingPassword"
            class="btn-primary px-6 disabled:opacity-40"
          >{{ savingPassword ? '…' : 'Mettre à jour' }}</button>
        </div>
      </div>
    </div>

  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useAuth, ROLE_LABELS } from '../composables/useAuth'
import { useToast } from '../composables/useToast'

const { user, authHeaders } = useAuth()
const toast = useToast()

// ── Username ──────────────────────────────────────────────────────────────────
const newUsername = ref('')
const savingUsername = ref(false)

async function saveUsername() {
  if (!newUsername.value.trim()) return
  savingUsername.value = true
  try {
    const res = await fetch('/auth/me', {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json', ...authHeaders() },
      body: JSON.stringify({ username: newUsername.value.trim() }),
    })
    if (res.ok) {
      const updated = await res.json()
      user.value = updated
      newUsername.value = ''
      toast.success('Nom d\'utilisateur mis à jour')
    } else {
      const err = await res.json()
      toast.error(err.detail ?? 'Erreur')
    }
  } finally {
    savingUsername.value = false
  }
}

// ── Password ──────────────────────────────────────────────────────────────────
const pwForm = ref({ current: '', next: '', confirm: '' })
const savingPassword = ref(false)

const canSavePassword = computed(() =>
  pwForm.value.current && pwForm.value.next && pwForm.value.next === pwForm.value.confirm
)

async function savePassword() {
  if (!canSavePassword.value) return
  if (pwForm.value.next.length < 6) {
    toast.error('Le mot de passe doit faire au moins 6 caractères')
    return
  }
  savingPassword.value = true
  try {
    const res = await fetch('/auth/me', {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json', ...authHeaders() },
      body: JSON.stringify({ current_password: pwForm.value.current, new_password: pwForm.value.next }),
    })
    if (res.ok) {
      pwForm.value = { current: '', next: '', confirm: '' }
      toast.success('Mot de passe mis à jour')
    } else {
      const err = await res.json()
      toast.error(err.detail ?? 'Erreur')
    }
  } finally {
    savingPassword.value = false
  }
}
</script>

<style scoped>
.card {
  background: rgb(var(--c-surface) / 0.88);
  border: 1px solid rgb(var(--c-ink) / 0.08);
  border-radius: 14px;
  padding: 1.5rem;
  box-shadow: 0 2px 12px rgb(var(--c-shadow) / 0.06);
}
</style>
