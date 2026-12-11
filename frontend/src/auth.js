const HOME = { usuario: '/usuario', secretaria: '/secretaria', admin: '/admin' }

export const saveSession = (token, role) => {
  sessionStorage.setItem('token', token)
  sessionStorage.setItem('role', role)
}
export const clearSession = () => {
  sessionStorage.removeItem('token')
  sessionStorage.removeItem('role')
}
export const getToken = () => sessionStorage.getItem('token')
export const getRole = () => sessionStorage.getItem('role')
export const homePath = (role) => HOME[role] || '/login'
