import { useNavigate } from 'react-router'
import { useCurrentBatch } from '../hooks/useApi'

export default function Dashboard() {
  const navigate = useNavigate()
  const { data, isLoading, error } = useCurrentBatch()

  const batch = data?.data

  return (
    <div className="flex flex-col items-center justify-center min-h-screen px-4">
      <h1
        className="text-2xl font-bold mb-2"
        style={{ color: 'var(--color-accent)' }}
      >
        CT Bot
      </h1>

      {isLoading && (
        <p style={{ color: 'var(--color-text-secondary)' }}>Loading batch...</p>
      )}

      {error && !batch && (
        <div className="text-center mt-8">
          <p style={{ color: 'var(--color-text-secondary)' }}>
            No batch ready yet. Trigger a scrape + generate cycle first.
          </p>
          <p className="text-sm mt-2" style={{ color: 'var(--color-text-muted)' }}>
            Use POST /api/scrape/trigger via the API docs at localhost:8000/docs
          </p>
        </div>
      )}

      {batch && (
        <div className="w-full max-w-[500px] mt-8">
          <p className="text-lg mb-6" style={{ color: 'var(--color-text-secondary)' }}>
            {batch.period === 'morning' ? 'Good morning' : 'Good afternoon'}! Your batch is ready.
          </p>

          {/* Metrics */}
          <div className="grid grid-cols-4 gap-3 mb-8">
            <MetricCard value={batch.counts?.comment || 0} label="Comments" color="var(--color-success)" />
            <MetricCard value={batch.counts?.qt || 0} label="QTs" color="var(--color-accent)" />
            <MetricCard value={batch.counts?.original || 0} label="Originals" color="var(--color-warning)" />
            <MetricCard value={batch.suggestionCount} label="Total" color="var(--color-text-primary)" />
          </div>

          {/* Start Review Button */}
          <button
            onClick={() => navigate('/review')}
            className="w-full py-4 rounded-xl text-white font-semibold text-lg transition-all cursor-pointer"
            style={{
              background: 'var(--color-accent)',
              boxShadow: '0 0 20px rgba(139, 92, 246, 0.3)',
            }}
            onMouseEnter={(e) => {
              e.currentTarget.style.boxShadow = '0 0 30px rgba(139, 92, 246, 0.4)'
            }}
            onMouseLeave={(e) => {
              e.currentTarget.style.boxShadow = '0 0 20px rgba(139, 92, 246, 0.3)'
            }}
          >
            Start Review →
          </button>
        </div>
      )}

      {/* Navigation */}
      <nav className="fixed bottom-0 left-0 right-0 flex justify-center gap-8 py-4" style={{ borderTop: '1px solid var(--color-border)', background: 'var(--color-bg)' }}>
        <NavLink href="/" active>Dashboard</NavLink>
        <NavLink href="/review">Review</NavLink>
        <NavLink href="/approved">Approved</NavLink>
        <NavLink href="/kols">KOLs</NavLink>
      </nav>
    </div>
  )
}

function MetricCard({ value, label, color }: { value: number; label: string; color: string }) {
  return (
    <div
      className="rounded-lg p-4 text-center"
      style={{ background: 'var(--color-surface)', border: '1px solid var(--color-border)' }}
    >
      <div className="text-2xl font-bold" style={{ color }}>{value}</div>
      <div className="text-xs uppercase tracking-wider mt-1" style={{ color: 'var(--color-text-muted)' }}>
        {label}
      </div>
    </div>
  )
}

function NavLink({ href, active, children }: { href: string; active?: boolean; children: React.ReactNode }) {
  return (
    <a
      href={href}
      className="text-sm font-medium"
      style={{ color: active ? 'var(--color-accent)' : 'var(--color-text-muted)' }}
    >
      {children}
    </a>
  )
}
