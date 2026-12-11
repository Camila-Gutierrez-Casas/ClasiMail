import { afterEach, expect, test, vi } from 'vitest'
import { apiFetch } from './client.js'

const mockFetch = () => {
  const fn = vi.fn().mockResolvedValue({ ok: true, json: async () => ({}) })
  vi.stubGlobal('fetch', fn)
  return fn
}

afterEach(() => {
  sessionStorage.clear()
  vi.unstubAllGlobals()
})

test('añade Authorization si hay token', async () => {
  sessionStorage.setItem('token', 'x')
  const fn = mockFetch()
  await apiFetch('/health')
  expect(fn.mock.calls[0][0]).toBe('http://localhost:8000/api/v1/health')
  expect(fn.mock.calls[0][1].headers.Authorization).toBe('Bearer x')
})

test('lanza error con status y detail', async () => {
  vi.stubGlobal('fetch', vi.fn().mockResolvedValue({ ok: false, status: 409, json: async () => ({ detail: 'dup' }) }))
  await expect(apiFetch('/x')).rejects.toMatchObject({ status: 409, detail: 'dup' })
})

test('el error no falla si el cuerpo no es JSON', async () => {
  vi.stubGlobal('fetch', vi.fn().mockResolvedValue({ ok: false, status: 500, json: async () => { throw new Error('x') } }))
  await expect(apiFetch('/x')).rejects.toMatchObject({ status: 500, detail: undefined })
})

test('devuelve null en 204', async () => {
  vi.stubGlobal('fetch', vi.fn().mockResolvedValue({ ok: true, status: 204 }))
  expect(await apiFetch('/x')).toBeNull()
})

test('Content-Type JSON solo si el body es string', async () => {
  const fn = mockFetch()
  await apiFetch('/x', { method: 'POST', body: '{}' })
  await apiFetch('/x', { method: 'POST', body: new FormData() })
  expect(fn.mock.calls[0][1].headers['Content-Type']).toBe('application/json')
  expect(fn.mock.calls[1][1].headers['Content-Type']).toBeUndefined()
})

test('no añade Authorization sin token', async () => {
  const fn = mockFetch()
  await apiFetch('/health')
  expect(fn.mock.calls[0][1].headers.Authorization).toBeUndefined()
})
