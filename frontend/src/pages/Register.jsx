import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { apiFetch } from '../api/client.js'

const ERRORS = {
  409: 'Ya existe una cuenta con ese correo.',
  422: 'Revisa los datos: la contraseña debe tener al menos 8 caracteres y el correo debe ser válido.',
}

export default function Register() {
  const navigate = useNavigate()
  const [fullName, setFullName] = useState('')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')

  const submit = async (e) => {
    e.preventDefault()
    setError('')
    try {
      await apiFetch('/auth/register', {
        method: 'POST',
        body: JSON.stringify({ full_name: fullName, email, password }),
      })
      navigate('/login', { state: { notice: 'Cuenta creada. Ya puedes iniciar sesión.' } })
    } catch (err) {
      setError(ERRORS[err.status] || 'No se pudo conectar con la API.')
    }
  }

  return (
    <main className="card">
      <h1>Crear cuenta</h1>
      <form onSubmit={submit}>
        <label>
          Nombre completo
          <input autoComplete="name" value={fullName} onChange={(e) => setFullName(e.target.value)} required />
        </label>
        <label>
          Correo electrónico
          <input type="email" autoComplete="email" value={email} onChange={(e) => setEmail(e.target.value)} required />
        </label>
        <label>
          Contraseña
          <input
            type="password"
            autoComplete="new-password"
            minLength={8}
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
          />
        </label>
        {error && <p role="alert">{error}</p>}
        <button type="submit">Registrarme</button>
      </form>
      <p>
        ¿Ya tienes cuenta? <Link to="/login">Inicia sesión</Link>
      </p>
    </main>
  )
}
