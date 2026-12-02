const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1'

export async function apiFetch(path, options = {}) {
  const headers = { ...options.headers }
  const token = sessionStorage.getItem('token')
  if (token) headers.Authorization = `Bearer ${token}`
  if (options.body) headers['Content-Type'] = 'application/json'
  const res = await fetch(API_URL + path, { ...options, headers })
  if (!res.ok) throw new Error(`Error ${res.status} en ${path}`)
  return res.json()
}
