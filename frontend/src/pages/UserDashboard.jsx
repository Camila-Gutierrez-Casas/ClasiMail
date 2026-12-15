import AccountsPanel from '../components/AccountsPanel.jsx'
import LogoutButton from '../components/LogoutButton.jsx'

export default function UserDashboard() {
  return (
    <main>
      <h1>Panel de usuario</h1>
      <AccountsPanel />
      <LogoutButton />
    </main>
  )
}
