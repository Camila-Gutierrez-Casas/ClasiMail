import { afterEach, expect, test, vi } from 'vitest'
import { cleanup, render, screen } from '@testing-library/react'
import Health from './Health.jsx'

afterEach(() => {
  cleanup()
  vi.unstubAllGlobals()
})

test('muestra ok cuando la API responde', async () => {
  vi.stubGlobal('fetch', vi.fn().mockResolvedValue({ ok: true, json: async () => ({ status: 'ok' }) }))
  render(<Health />)
  expect(screen.getByText('Comprobando la API…')).toBeTruthy()
  expect(await screen.findByText('Estado de la API: ok')).toBeTruthy()
})

test('muestra error si fetch rechaza', async () => {
  vi.stubGlobal('fetch', vi.fn().mockRejectedValue(new Error('red')))
  render(<Health />)
  expect(await screen.findByText('No se pudo conectar con la API.')).toBeTruthy()
})

test('muestra error si la API responde no-ok', async () => {
  vi.stubGlobal('fetch', vi.fn().mockResolvedValue({ ok: false, status: 500 }))
  render(<Health />)
  expect(await screen.findByText('No se pudo conectar con la API.')).toBeTruthy()
})
