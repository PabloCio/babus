import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
    plugins: [vue()],
    server: {
        host: '0.0.0.0',
        port: 5173,
        proxy: {
            '/fiches':  { target: 'http://backend:8000', changeOrigin: true },
            '/search':  { target: 'http://backend:8000', changeOrigin: true },
            '/uploads': { target: 'http://backend:8000', changeOrigin: true },
            '/auth':    { target: 'http://backend:8000', changeOrigin: true },
            '/favoris': { target: 'http://backend:8000', changeOrigin: true },
            '/reports': { target: 'http://backend:8000', changeOrigin: true },
            '/admin':   { target: 'http://backend:8000', changeOrigin: true },
        },
    },
})
