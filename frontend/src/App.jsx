import { Navigate, Route, Routes } from 'react-router-dom'
import ProtectedRoute from './components/ProtectedRoute.jsx'
import { getRole, getToken, homePath } from './auth.js'
import AdminDashboard from './pages/AdminDashboard.jsx'
import Health from './pages/Health.jsx'
import Login from './pages/Login.jsx'
import Register from './pages/Register.jsx'
import SecretariaDashboard from './pages/SecretariaDashboard.jsx'
import UserDashboard from './pages/UserDashboard.jsx'

const guard = (role, page) => <ProtectedRoute role={role}>{page}</ProtectedRoute>

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<Login />} />
      <Route path="/registro" element={<Register />} />
      <Route path="/usuario" element={guard('usuario', <UserDashboard />)} />
      <Route path="/secretaria" element={guard('secretaria', <SecretariaDashboard />)} />
      <Route path="/admin" element={guard('admin', <AdminDashboard />)} />
      <Route path="/estado" element={<Health />} />
      <Route path="*" element={<Navigate to={getToken() ? homePath(getRole()) : '/login'} replace />} />
    </Routes>
  )
}
