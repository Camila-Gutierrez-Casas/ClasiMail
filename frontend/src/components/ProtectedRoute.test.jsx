import { afterEach, expect, test } from 'vitest'
import { cleanup, fireEvent, render, screen } from '@testing-library/react'
import { MemoryRouter, Route, Routes } from 'react-router-dom'
import ProtectedRoute from './ProtectedRoute.jsx'
import AdminDashboard from '../pages/AdminDashboard.jsx'
import UserDashboard from '../pages/UserDashboard.jsx'

afterEach(() => {
  cleanup()
  sessionStorage.clear()
})

const setup = (path) =>
  render(
    <MemoryRouter initialEntries={[path]}>
      <Routes>
        <Route path="/login" element={<p>pagina login</p>} />
        <Route path="/usuario" element={<ProtectedRoute role="usuario"><UserDashboard /></ProtectedRoute>} />
        <Route path="/admin" element={<ProtectedRoute role="admin"><AdminDashboard /></ProtectedRoute>} />
      </Routes>
    </MemoryRouter>,
  )

test('sin token va a login', () => {
  setup('/admin')
  expect(screen.getByText('pagina login')).toBeTruthy()
})

test('rol ajeno va a su propio panel', () => {
  sessionStorage.setItem('token', 't')
  sessionStorage.setItem('role', 'usuario')
  setup('/admin')
  expect(screen.getByText('Panel de usuario')).toBeTruthy()
})

test('rol correcto muestra la página', () => {
  sessionStorage.setItem('token', 't')
  sessionStorage.setItem('role', 'admin')
  setup('/admin')
  expect(screen.getByText('Panel de administración')).toBeTruthy()
})

test('cerrar sesión borra el token y vuelve a login', () => {
  sessionStorage.setItem('token', 't')
  sessionStorage.setItem('role', 'usuario')
  setup('/usuario')
  fireEvent.click(screen.getByRole('button', { name: 'Cerrar sesión' }))
  expect(screen.getByText('pagina login')).toBeTruthy()
  expect(sessionStorage.getItem('token')).toBeNull()
  expect(sessionStorage.getItem('role')).toBeNull()
})
