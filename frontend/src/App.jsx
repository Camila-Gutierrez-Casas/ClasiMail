import { Route, Routes } from 'react-router-dom'
import Health from './pages/Health.jsx'

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<Health />} />
    </Routes>
  )
}
