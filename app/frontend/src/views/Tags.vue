<template>
  <div class="max-w-4xl mx-auto px-6 py-10">
    <h1 class="font-display font-bold text-2xl mb-2" style="color: #1B2A4A;">Tags</h1>
    <p class="text-sm mb-8" style="color: #9CA3AF;">{{ tags.length }} tag{{ tags.length !== 1 ? 's' : '' }} utilisés dans la base</p>

    <div v-if="loading" class="flex justify-center py-20">
      <svg class="animate-spin w-7 h-7" style="color: #4AADCE;" fill="none" viewBox="0 0 24 24">
        <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"/>
        <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8H4z"/>
      </svg>
    </div>

    <div v-else-if="tags.length === 0" class="text-center py-20 text-sm" style="color: #9CA3AF;">
      Aucun tag pour l'instant.
    </div>

    <div v-else class="flex flex-wrap gap-3">
      <RouterLink
        v-for="t in tags"
        :key="t.tag"
        :to="`/recherche?tag=${encodeURIComponent(t.tag)}`"
        class="tag-link"
        :style="{ fontSize: tagSize(t.count) + 'px' }"
      >
        {{ t.tag }}
        <span class="tag-count">{{ t.count }}</span>
      </RouterLink>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const tags = ref([])
const loading = ref(true)

onMounted(async () => {
  try {
    const res = await fetch('/fiches/tags')
    if (res.ok) tags.value = await res.json()
  } finally {
    loading.value = false
  }
})

function tagSize(count) {
  const max = tags.value[0]?.count ?? 1
  return Math.round(12 + (count / max) * 10)
}
</script>

<style scoped>
.tag-link {
  display: inline-flex;
  align-items: center;
  gap: 0.375rem;
  padding: 0.5rem 1rem;
  border-radius: 9999px;
  background: rgba(255, 255, 255, 0.88);
  border: 1px solid rgba(27, 42, 74, 0.1);
  color: #1B2A4A;
  font-weight: 500;
  font-family: 'Montserrat', system-ui, sans-serif;
  transition: all 150ms ease;
  text-decoration: none;
}
.tag-link:hover {
  background: rgba(224, 120, 64, 0.08);
  border-color: rgba(224, 120, 64, 0.4);
  color: #E07840;
}
.tag-count {
  font-size: 11px;
  font-weight: 600;
  color: #9CA3AF;
  background: rgba(27, 42, 74, 0.06);
  padding: 0.1rem 0.4rem;
  border-radius: 9999px;
}
</style>
