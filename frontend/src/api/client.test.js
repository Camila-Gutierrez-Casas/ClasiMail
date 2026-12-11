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

test('no añade Authorization sin token', async () => {
  const fn = mockFetch()
  await apiFetch('/health')
  expect(fn.mock.calls[0][1].headers.Authorization).toBeUndefined()
})
