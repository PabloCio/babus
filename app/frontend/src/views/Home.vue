<template>
  <div class="min-h-screen flex flex-col items-center justify-center px-6 text-center"
       style="background: radial-gradient(ellipse at bottom right, rgb(var(--c-cta) / .1) 0%, rgb(var(--c-bg)) 50%, rgb(var(--c-accent) / .1) 100%);">

    <!-- Logo : icône SVG vectorielle (~19 Ko) + wordmark en vrai texte HTML
         (Montserrat) — net partout, contrairement au texte embarqué dans le SVG
         qui n'a pas accès aux webfonts quand il est chargé via <img>. -->
    <img
      src="../assets/logo.svg"
      alt="BABUS"
      class="w-auto drop-shadow-lg"
      style="height: 300px; margin-bottom: 16px;"
    />
    <h1 class="logo-wordmark">BABUS</h1>
    <p class="logo-baseline">Deep Dive Data</p>

    <!-- Accroche -->
    <p class="max-w-md mx-auto leading-relaxed"
       style="font-size: 20px; font-weight: 500; color: rgb(var(--c-heading)); margin-bottom: 32px;">
      La base de connaissances construite par et pour sa communauté.
    </p>

    <!-- CTAs hero — py-4 px-8, 17px -->
    <div class="flex items-center justify-center gap-4 flex-wrap">
      <RouterLink to="/recherche" class="btn-hero-primary">
        <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M21 21l-4.35-4.35M17 11A6 6 0 1 1 5 11a6 6 0 0 1 12 0z"/>
        </svg>
        Rechercher des cours
      </RouterLink>

      <RouterLink v-if="isAuthenticated" to="/upload" class="btn-hero-upload">
        <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" d="M4 16v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2M12 12V4m0 0L8 8m4-4 4 4"/>
        </svg>
        Uploader un cours
      </RouterLink>
    </div>

  </div>
</template>

<script setup>
import { useAuth } from '../composables/useAuth'

const { isAuthenticated } = useAuth()
</script>

<style scoped>
.logo-wordmark {
  font-family: 'Montserrat', system-ui, sans-serif;
  font-weight: 800;
  font-size: 88px;
  line-height: 1;
  letter-spacing: 0.01em;
  color: rgb(var(--c-heading));
}
.logo-baseline {
  font-family: 'Montserrat', system-ui, sans-serif;
  font-weight: 500;
  font-size: 28px;
  letter-spacing: 0.12em;
  color: rgb(var(--c-heading));
  margin-top: 6px;
  margin-bottom: 40px;
}

.btn-hero-primary {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  padding: 1rem 2rem;
  border-radius: 0.875rem;
  background: rgb(var(--c-cta));
  color: rgb(var(--c-surface));
  font-size: 17px;
  font-weight: 500;
  text-decoration: none;
  transition: background 200ms ease;
}
.btn-hero-primary:hover { background: rgb(var(--c-cta-hover)); }

.btn-hero-upload {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  padding: 1rem 2rem;
  border-radius: 0.875rem;
  border: 2px solid rgb(var(--c-cta));
  color: rgb(var(--c-cta));
  background: transparent;
  font-size: 17px;
  font-weight: 500;
  text-decoration: none;
  transition: background 200ms ease, color 200ms ease;
}
.btn-hero-upload:hover { background: rgb(var(--c-cta)); color: rgb(var(--c-surface)); }
</style>
