import { afterEach, expect, test, vi } from 'vitest'
import { cleanup, fireEvent, render, screen } from '@testing-library/react'
import { MemoryRouter, Route, Routes } from 'react-router-dom'
import Login from './Login.jsx'
import Register from './Register.jsx'

afterEach(() => {
  cleanup()
  vi.unstubAllGlobals()
})

const setup = (response) => {
  const fn = vi.fn().mockResolvedValue(response)
  vi.stubGlobal('fetch', fn)
  render(
    <MemoryRouter initialEntries={['/registro']}>
      <Routes>
        <Route path="/registro" element={<Register />} />
        <Route path="/login" element={<Login />} />
      </Routes>
    </MemoryRouter>,
  )
  fireEvent.change(screen.getByLabelText('Nombre completo'), { target: { value: 'Ana Pérez' } })
  fireEvent.change(screen.getByLabelText('Correo electrónico'), { target: { value: 'ana@b.co' } })
  fireEvent.change(screen.getByLabelText('Contraseña'), { target: { value: 'clave1234' } })
  fireEvent.submit(screen.getByRole('button', { name: 'Registrarme' }).closest('form'))
  return fn
}

test('201 envía los datos y lleva a login con aviso', async () => {
  const fn = setup({ ok: true, status: 201, json: async () => ({ id: 1 }) })
  expect(await screen.findByText('Cuenta creada. Ya puedes iniciar sesión.')).toBeTruthy()
  expect(fn.mock.calls[0][0]).toMatch(/\/auth\/register$/)
  expect(JSON.parse(fn.mock.calls[0][1].body)).toEqual({ full_name: 'Ana Pérez', email: 'ana@b.co', password: 'clave1234' })
})

test('409 muestra correo duplicado', async () => {
  setup({ ok: false, status: 409, json: async () => ({ detail: 'x' }) })
  expect(await screen.findByText('Ya existe una cuenta con ese correo.')).toBeTruthy()
})

test('422 muestra revisa los datos', async () => {
  setup({ ok: false, status: 422, json: async () => ({ detail: [] }) })
  expect(await screen.findByText(/Revisa los datos/)).toBeTruthy()
})

test('otro error muestra fallo de conexión', async () => {
  setup({ ok: false, status: 500, json: async () => ({}) })
  expect(await screen.findByText('No se pudo conectar con la API.')).toBeTruthy()
})
