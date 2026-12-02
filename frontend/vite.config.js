import react from '@vitejs/plugin-react'
import { defineConfig } from 'vitest/config'

export default defineConfig({
  plugins: [react()],
  envDir: '..', // .env único en la raíz del repo (SPEC §9); Vite solo expone VITE_*

  test: { environment: 'jsdom' },
})
