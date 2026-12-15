import { afterEach, expect, test, vi } from 'vitest'
import { cleanup, fireEvent, render, screen, waitFor } from '@testing-library/react'
import { MemoryRouter } from 'react-router-dom'
import AccountsPanel from './AccountsPanel.jsx'

afterEach(() => {
  cleanup()
  vi.unstubAllGlobals()
})

const ACCOUNTS = [
  { id: 1, account_email: 'a@outlook.com', is_active: true, created_at: '2026-12-14T10:00:00Z' },
  { id: 2, account_email: 'b@outlook.com', is_active: false, created_at: '2026-12-14T10:00:00Z' },
]

const reply = (status, body) => ({ ok: status < 400, status, json: async () => body })

// Simula la API: devuelve la lista de cuentas y registra las llamadas.
const setup = (url = '/usuario') => {
  const fn = vi.fn(async (u, opts = {}) => {
    const path = u.replace(/^.*\/api\/v1/, '')
    if (opts.method === 'DELETE') return reply(204)
    if (path === '/accounts') return reply(200, ACCOUNTS)
    if (path === '/microsoft/connect') return reply(200, { authorization_url: 'https://login.microsoftonline.com/x' })
    return reply(404, { detail: 'no' })
  })
  vi.stubGlobal('fetch', fn)
  render(
    <MemoryRouter initialEntries={[url]}>
      <AccountsPanel />
    </MemoryRouter>,
  )
  return fn
}

test('lista las cuentas con su estado y la nota sobre Microsoft', async () => {
  setup()
  expect(await screen.findByText(/a@outlook.com — Activa/)).toBeTruthy()
  expect(screen.getByText(/b@outlook.com — Inactiva: vuelve a conectarla/)).toBeTruthy()
  expect(screen.getAllByRole('button', { name: 'Desvincular' })).toHaveLength(1)
  expect(screen.getByText(/revocar el consentimiento/)).toBeTruthy()
  expect(screen.getByRole('link', { name: 'cuentas personales' }).href).toBe('https://account.live.com/consent/Manage')
})

test('conectar redirige a la URL de autorización', async () => {
  const assign = vi.fn()
  vi.stubGlobal('location', { ...window.location, assign })
  setup()
  fireEvent.click(await screen.findByRole('button', { name: 'Conectar cuenta Microsoft' }))
  await waitFor(() => expect(assign).toHaveBeenCalledWith('https://login.microsoftonline.com/x'))
})

test('linked=ok y linked=error muestran su mensaje', async () => {
  setup('/usuario?linked=ok')
  expect(await screen.findByText('Cuenta vinculada correctamente.')).toBeTruthy()
  cleanup()
  setup('/usuario?linked=error')
  expect(await screen.findByText('No se pudo vincular la cuenta. Inténtalo de nuevo.')).toBeTruthy()
})

test('desvincular sin confirmar no llama a DELETE', async () => {
  vi.stubGlobal('confirm', vi.fn(() => false))
  const fn = setup()
  fireEvent.click(await screen.findByRole('button', { name: 'Desvincular' }))
  expect(fn.mock.calls.some(([, o]) => o?.method === 'DELETE')).toBe(false)
})

test('desvincular confirmado llama a DELETE y recarga la lista', async () => {
  vi.stubGlobal('confirm', vi.fn(() => true))
  const fn = setup()
  fireEvent.click(await screen.findByRole('button', { name: 'Desvincular' }))
  await waitFor(() => expect(fn.mock.calls.filter(([u]) => u.endsWith('/accounts') ).length).toBe(2))
  const del = fn.mock.calls.find(([, o]) => o?.method === 'DELETE')
  expect(del[0]).toMatch(/\/accounts\/1$/)
})
