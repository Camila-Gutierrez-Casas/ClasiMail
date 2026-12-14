import { afterEach, expect, test, vi } from 'vitest'
import { cleanup, fireEvent, render, screen, waitFor } from '@testing-library/react'
import { MemoryRouter, Route, Routes } from 'react-router-dom'
import Login from './Login.jsx'

afterEach(() => {
  cleanup()
  sessionStorage.clear()
  vi.unstubAllGlobals()
})

const setup = () => {
  render(
    <MemoryRouter initialEntries={['/login']}>
      <Routes>
        <Route path="/login" element={<Login />} />
        <Route path="/usuario" element={<p>pagina usuario</p>} />
        <Route path="/secretaria" element={<p>pagina secretaria</p>} />
        <Route path="/admin" element={<p>pagina admin</p>} />
      </Routes>
    </MemoryRouter>,
  )
  fireEvent.change(screen.getByLabelText('Correo electrónico'), { target: { value: 'a@b.co' } })
  fireEvent.change(screen.getByLabelText('Contraseña'), { target: { value: 'clave1234' } })
  fireEvent.submit(screen.getByRole('button', { name: 'Entrar' }).closest('form'))
}

test.each(['usuario', 'secretaria', 'admin'])('redirige al panel del rol %s y guarda la sesión', async (role) => {
  const fn = vi.fn().mockResolvedValue({ ok: true, status: 200, json: async () => ({ access_token: 'tok', token_type: 'bearer', role }) })
  vi.stubGlobal('fetch', fn)
  setup()
  expect(await screen.findByText(`pagina ${role}`)).toBeTruthy()
  expect(sessionStorage.getItem('token')).toBe('tok')
  expect(sessionStorage.getItem('role')).toBe(role)
  expect(JSON.parse(fn.mock.calls[0][1].body)).toEqual({ email: 'a@b.co', password: 'clave1234' })
})

test.each([401, 422])('%i muestra el error y no guarda token', async (status) => {
  vi.stubGlobal(
    'fetch',
    vi.fn().mockResolvedValue({ ok: false, status, json: async () => ({ detail: 'x' }) }),
  )
  setup()
  expect(await screen.findByText('Correo o contraseña incorrectos.')).toBeTruthy()
  await waitFor(() => expect(sessionStorage.getItem('token')).toBeNull())
})
