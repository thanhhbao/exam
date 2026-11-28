import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  // No Node typings needed: resolve `src` relative to this file via import.meta.url.
  resolve: { alias: { '@': new URL('./src', import.meta.url).pathname } },
})
