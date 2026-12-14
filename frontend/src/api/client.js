const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1'

export async function apiFetch(path, options = {}) {
  const headers = { ...options.headers }
  const token = sessionStorage.getItem('token')
  if (token) headers.Authorization = `Bearer ${token}`
  if (typeof options.body === 'string') headers['Content-Type'] = 'application/json'
  const res = await fetch(API_URL + path, { ...options, headers })
  if (!res.ok) {
    const err = new Error(`Error ${res.status} en ${path}`)
    err.status = res.status
    err.detail = await res.json().then((b) => b.detail, () => undefined)
    throw err
  }
  return res.status === 204 ? null : res.json()
}
