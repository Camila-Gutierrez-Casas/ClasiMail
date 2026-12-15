import { useCallback, useEffect, useState } from 'react'
import { useSearchParams } from 'react-router-dom'
import { apiFetch } from '../api/client.js'

const MAX_ACCOUNTS = 3

export default function AccountsPanel() {
  const linked = useSearchParams()[0].get('linked')
  const [accounts, setAccounts] = useState([])
  const [error, setError] = useState('')

  const fail = (err) => setError(err.detail || 'No se pudo conectar con la API.')

  const load = useCallback(
    () =>
      apiFetch('/accounts').then((data) => {
        setAccounts(data)
        setError('')
      }),
    [],
  )

  useEffect(() => {
    load().catch((err) => setError(err.detail || 'No se pudo conectar con la API.'))
  }, [load])

  const connect = async () => {
    try {
      const { authorization_url } = await apiFetch('/microsoft/connect')
      window.location.assign(authorization_url)
    } catch (err) {
      fail(err)
    }
  }

  const unlink = async (account) => {
    if (!window.confirm(`¿Desvincular la cuenta ${account.account_email}? Se borrará el acceso de ClasiMail a sus correos.`)) return
    try {
      await apiFetch(`/accounts/${account.id}`, { method: 'DELETE' })
      await load()
    } catch (err) {
      fail(err)
    }
  }

  const activeCount = accounts.filter((a) => a.is_active).length

  return (
    <section>
      <h2>Cuentas Microsoft vinculadas</h2>
      {linked === 'ok' && <p role="status">Cuenta vinculada correctamente.</p>}
      {linked === 'error' && <p role="alert">No se pudo vincular la cuenta. Inténtalo de nuevo.</p>}
      {error && <p role="alert">{error}</p>}
      <p>{activeCount} de {MAX_ACCOUNTS} cuentas activas.</p>
      <ul>
        {accounts.map((a) => (
          <li key={a.id}>
            {a.account_email} — {a.is_active ? 'Activa' : 'Inactiva: vuelve a conectarla'}{' '}
            {a.is_active && (
              <button type="button" onClick={() => unlink(a)}>
                Desvincular
              </button>
            )}
          </li>
        ))}
      </ul>
      <button type="button" onClick={connect}>Conectar cuenta Microsoft</button>
      <p>
        Desvincular solo borra el acceso de ClasiMail. Para revocar el consentimiento, hazlo en tu cuenta Microsoft:{' '}
        <a href="https://account.live.com/consent/Manage" target="_blank" rel="noreferrer">cuentas personales</a> o{' '}
        <a href="https://myapps.microsoft.com" target="_blank" rel="noreferrer">cuentas de trabajo o estudiante</a>.
      </p>
    </section>
  )
}
