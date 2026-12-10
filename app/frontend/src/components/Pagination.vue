<template>
  <div v-if="totalPages > 1" class="flex items-center justify-center gap-1 mt-8">
    <!-- Précédent -->
    <button
      @click="$emit('change', page - 1)"
      :disabled="page <= 1"
      class="page-btn"
      :class="page <= 1 ? 'opacity-30 cursor-not-allowed' : 'hover:border-accent/50 hover:text-accent'"
    >
      <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" d="M15 19l-7-7 7-7"/>
      </svg>
    </button>

    <!-- Pages -->
    <template v-for="p in visiblePages" :key="p">
      <span v-if="p === '...'" class="px-2 text-text-muted text-sm select-none">…</span>
      <button
        v-else
        @click="$emit('change', p)"
        class="page-btn"
        :class="p === page ? 'page-btn--active' : 'hover:border-accent/50 hover:text-accent'"
      >{{ p }}</button>
    </template>

    <!-- Suivant -->
    <button
      @click="$emit('change', page + 1)"
      :disabled="page >= totalPages"
      class="page-btn"
      :class="page >= totalPages ? 'opacity-30 cursor-not-allowed' : 'hover:border-accent/50 hover:text-accent'"
    >
      <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" d="M9 5l7 7-7 7"/>
      </svg>
    </button>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  page: { type: Number, required: true },
  total: { type: Number, required: true },
  limit: { type: Number, default: 20 },
})

defineEmits(['change'])

const totalPages = computed(() => Math.ceil(props.total / props.limit))

const visiblePages = computed(() => {
  const total = totalPages.value
  const cur = props.page
  if (total <= 7) return Array.from({ length: total }, (_, i) => i + 1)
  const pages = []
  pages.push(1)
  if (cur > 3) pages.push('...')
  for (let i = Math.max(2, cur - 1); i <= Math.min(total - 1, cur + 1); i++) pages.push(i)
  if (cur < total - 2) pages.push('...')
  pages.push(total)
  return pages
})
</script>

<style scoped>
.page-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 2rem;
  height: 2rem;
  padding: 0 0.5rem;
  border-radius: 8px;
  border: 1px solid rgb(var(--c-ink) / 0.1);
  background: rgb(var(--c-surface) / 0.9);
  color: rgb(var(--c-text-2));
  font-size: 13px;
  font-family: 'Montserrat', system-ui, sans-serif;
  cursor: pointer;
  transition: all 150ms ease;
}
.page-btn--active {
  background: rgb(var(--c-cta));
  border-color: rgb(var(--c-cta));
  color: rgb(var(--c-surface));
  font-weight: 600;
}
</style>
