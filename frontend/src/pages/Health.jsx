import { useEffect, useState } from 'react'
import { apiFetch } from '../api/client.js'

export default function Health() {
  const [state, setState] = useState({ loading: true })

  useEffect(() => {
    apiFetch('/health')
      .then((data) => setState({ status: data.status }))
      .catch(() => setState({ error: true }))
  }, [])

  if (state.loading) return <p>Comprobando la API…</p>
  if (state.error) return <p>No se pudo conectar con la API.</p>
  return <p>Estado de la API: {state.status}</p>
}
