import { useState } from 'react'
import { Link, useLocation, useNavigate } from 'react-router-dom'
import { apiFetch } from '../api/client.js'
import { homePath, saveSession } from '../auth.js'

export default function Login() {
  const navigate = useNavigate()
  const notice = useLocation().state?.notice
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')

  const submit = async (e) => {
    e.preventDefault()
    setError('')
    try {
      const data = await apiFetch('/auth/login', {
        method: 'POST',
        body: JSON.stringify({ email, password }),
      })
      saveSession(data.access_token, data.role)
      navigate(homePath(data.role), { replace: true })
    } catch (err) {
      // 422: correo con formato que el backend no acepta; para la usuaria es lo mismo que un 401.
      setError(
        err.status === 401 || err.status === 422
          ? 'Correo o contraseña incorrectos.'
          : 'No se pudo conectar con la API.',
      )
    }
  }

  return (
    <main className="card">
      <h1>Iniciar sesión</h1>
      {notice && <p role="status">{notice}</p>}
      <form onSubmit={submit}>
        <label>
          Correo electrónico
          <input type="email" autoComplete="email" value={email} onChange={(e) => setEmail(e.target.value)} required />
        </label>
        <label>
          Contraseña
          <input type="password" autoComplete="current-password" value={password} onChange={(e) => setPassword(e.target.value)} required />
        </label>
        {error && <p role="alert">{error}</p>}
        <button type="submit">Entrar</button>
      </form>
      <p>
        ¿No tienes cuenta? <Link to="/registro">Regístrate</Link>
      </p>
    </main>
  )
}
