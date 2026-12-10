import { createApp } from 'vue'
import { createRouter, createWebHistory } from 'vue-router'
import App from './App.vue'
import './style.css'
import { useAuth } from './composables/useAuth'

const router = createRouter({
    history: createWebHistory(),
    routes: [
        { path: '/',          component: () => import('./views/Home.vue') },
        { path: '/recherche', component: () => import('./views/Search.vue') },
        { path: '/upload',    component: () => import('./views/Upload.vue'), meta: { requiresContributor: true } },
        { path: '/creer',     component: () => import('./views/CreateFiche.vue'), meta: { requiresContributor: true } },
        { path: '/mes-fiches', component: () => import('./views/MesFiches.vue'), meta: { requiresAuth: true } },
        { path: '/moderation', component: () => import('./views/Moderation.vue'), meta: { requiresModerator: true } },
        { path: '/tags',      component: () => import('./views/Tags.vue') },
        { path: '/fiche/:id', component: () => import('./views/Fiche.vue') },
        { path: '/favoris',                component: () => import('./views/Favoris.vue') },
        { path: '/favoris/public/:token',  component: () => import('./views/FavorisPublic.vue') },
        { path: '/admin',     component: () => import('./views/Admin.vue') },
        { path: '/profil',    component: () => import('./views/Profile.vue') },
        { path: '/login',     component: () => import('./views/Login.vue') },
        { path: '/register',  component: () => import('./views/Register.vue') },
        { path: '/:pathMatch(.*)*', name: 'NotFound', component: () => import('./views/NotFound.vue') },
    ],
})

// Pages réservées : un visiteur va à la connexion, un lecteur revient à l'accueil
const { isAuthenticated, canContribute, canModerate, user, checkAuth } = useAuth()
router.beforeEach(async (to) => {
    const { requiresAuth, requiresContributor, requiresModerator } = to.meta
    if (!requiresAuth && !requiresContributor && !requiresModerator) return
    // Au chargement direct d'une page, le rôle n'est pas encore connu
    if (isAuthenticated.value && !user.value) await checkAuth()
    if (!isAuthenticated.value) return { path: '/login', query: { redirect: to.fullPath } }
    if (requiresContributor && !canContribute.value) return '/'
    if (requiresModerator && !canModerate.value) return '/'
})

createApp(App).use(router).mount('#app')
