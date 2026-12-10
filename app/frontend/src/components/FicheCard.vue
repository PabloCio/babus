<template>
  <RouterLink :to="`/fiche/${fiche.id}`" class="card block group">
    <!-- Header : type badge -->
    <div class="flex items-start justify-between mb-3">
      <div class="flex items-center gap-2 flex-wrap">
        <span :class="tagColor(fiche.filetype)" class="tag-pill text-xs font-semibold uppercase tracking-wide">
          {{ fiche.filetype }}
        </span>
        <span v-if="fiche.domaine" class="domaine-badge">{{ fiche.domaine }}</span>
        <span v-if="isNew" class="new-badge">Nouveau</span>
      </div>
      <span class="text-text-muted text-xs">{{ formatDate(fiche.created_at) }}</span>
    </div>

    <!-- Titre -->
    <h3 class="font-semibold text-text-primary group-hover:text-accent-light transition-colors duration-150 mb-2 line-clamp-2" style="font-size: 18px;">
      {{ fiche.titre }}
    </h3>

    <!-- Description -->
    <p class="text-text-secondary line-clamp-2 mb-3" style="font-size: 15px;">{{ fiche.description }}</p>

    <!-- Vues -->
    <div class="flex items-center gap-1 mb-3 text-xs" style="color: rgb(var(--c-muted));">
      <svg class="w-3 h-3" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/>
        <path stroke-linecap="round" stroke-linejoin="round" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"/>
      </svg>
      {{ fiche.views ?? 0 }}
    </div>

    <!-- Tags cliquables -->
    <div class="flex flex-wrap gap-1.5">
      <RouterLink
        v-for="tag in fiche.tags"
        :key="tag"
        :to="`/recherche?tag=${encodeURIComponent(tag)}`"
        @click.stop
        class="tag-pill bg-surface-tertiary text-text-secondary text-xs hover:bg-accent/10 hover:text-accent transition-colors"
      >
        {{ tag }}
      </RouterLink>
    </div>
  </RouterLink>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  fiche: { type: Object, required: true },
})

const isNew = computed(() => {
  const diff = Date.now() - new Date(props.fiche.created_at).getTime()
  return diff < 7 * 24 * 60 * 60 * 1000
})

function formatDate(iso) {
  return new Date(iso).toLocaleDateString('fr-FR', { day: 'numeric', month: 'short', year: 'numeric' })
}

function tagColor(type) {
  return {
    pdf: 'bg-red-500/15 text-red-400',
    md: 'bg-blue-500/15 text-blue-400',
    txt: 'bg-green-500/15 text-green-400',
  }[type] ?? 'bg-surface-tertiary text-text-secondary'
}
</script>

<style scoped>
.new-badge {
  display: inline-flex;
  align-items: center;
  padding: 0.1rem 0.5rem;
  border-radius: 9999px;
  background: rgb(var(--c-success) / 0.12);
  color: rgb(var(--c-success));
  font-size: 11px;
  font-weight: 600;
  font-family: 'Montserrat', system-ui, sans-serif;
}

.domaine-badge {
  display: inline-flex;
  align-items: center;
  padding: 0.1rem 0.55rem;
  border-radius: 9999px;
  background: rgb(var(--c-cta) / 0.12);
  color: rgb(var(--c-cta));
  font-size: 11px;
  font-weight: 600;
  font-family: 'Montserrat', system-ui, sans-serif;
}
</style>
