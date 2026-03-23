import { BrowserRouter, Routes, Route } from 'react-router'
import Dashboard from './pages/Dashboard'
import Review from './pages/Review'
import Approved from './pages/Approved'
import KOLs from './pages/KOLs'

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Dashboard />} />
        <Route path="/review" element={<Review />} />
        <Route path="/approved" element={<Approved />} />
        <Route path="/kols" element={<KOLs />} />
      </Routes>
    </BrowserRouter>
  )
}
