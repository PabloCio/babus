<template>
  <details class="mb-8 rounded-2xl border border-surface-border bg-surface p-4">
    <summary class="cursor-pointer font-semibold text-heading">Utilisateurs et rôles ({{ users.length }})</summary>
    <ul class="mt-3 divide-y divide-surface-border">
      <li v-for="u in users" :key="u.id" class="flex flex-wrap items-center justify-between gap-2 py-2 text-sm">
        <span>
          <span class="font-medium text-heading">{{ u.username }}</span>
          <span class="ml-2 text-text-muted">{{ u.email }}</span>
        </span>
        <select
          :value="u.role"
          :disabled="u.id === user.id"
          :aria-label="`Rôle de ${u.username}`"
          class="rounded-lg border border-surface-border bg-surface px-2 py-1 disabled:opacity-50"
          @change="setRole(u, $event)"
        >
          <option v-for="(label, role) in ROLE_LABELS" :key="role" :value="role">{{ label }}</option>
        </select>
      </li>
    </ul>
  </details>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useAuth, ROLE_LABELS } from '../composables/useAuth'
import { useToast } from '../composables/useToast'

const { user, authHeaders } = useAuth()
const toast = useToast()
const users = ref([])

onMounted(async () => {
  try {
    const res = await fetch('/admin/users', { headers: authHeaders() })
    if (res.ok) users.value = await res.json()
  } catch {}
})

async function setRole(target, event) {
  const res = await fetch(`/admin/users/${target.id}/role`, {
    method: 'PATCH',
    headers: { 'Content-Type': 'application/json', ...authHeaders() },
    body: JSON.stringify({ role: event.target.value }),
  })
  if (res.ok) {
    target.role = (await res.json()).role
    toast.success('Rôle mis à jour')
  } else {
    event.target.value = target.role
    toast.error('Impossible de changer le rôle')
  }
}
</script>
