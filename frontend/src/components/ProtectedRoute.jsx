import { Navigate } from 'react-router-dom'
import { getRole, getToken, homePath } from '../auth.js'

export default function ProtectedRoute({ role, children }) {
  if (!getToken()) return <Navigate to="/login" replace />
  const own = getRole()
  if (own !== role) return <Navigate to={homePath(own)} replace />
  return children
}
