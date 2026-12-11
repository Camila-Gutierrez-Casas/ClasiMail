import { useNavigate } from 'react-router-dom'
import { clearSession } from '../auth.js'

export default function LogoutButton() {
  const navigate = useNavigate()
  const logout = () => {
    clearSession()
    navigate('/login', { replace: true })
  }
  return <button onClick={logout}>Cerrar sesión</button>
}
