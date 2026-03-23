import { useState } from 'react'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { api } from '../lib/api'

interface Kol {
  id: number
  handle: string
  name: string | null
  isPinned: boolean
  category: string | null
  addedAt: string
}

export default function KOLs() {
  const queryClient = useQueryClient()
  const [handle, setHandle] = useState('')
  const [name, setName] = useState('')

  const { data, isLoading } = useQuery({
    queryKey: ['kols'],
    queryFn: () => api.get<{ data: Kol[] }>('/kols'),
  })

  const addMutation = useMutation({
    mutationFn: (body: { handle: string; name?: string }) => api.post('/kols', body),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['kols'] })
      setHandle('')
      setName('')
    },
  })

  const deleteMutation = useMutation({
    mutationFn: (id: number) => api.delete(`/kols/${id}`),
    onSuccess: () => queryClient.invalidateQueries({ queryKey: ['kols'] }),
  })

  const kols = data?.data || []

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    if (!handle.trim()) return
    addMutation.mutate({ handle: handle.trim(), name: name.trim() || undefined })
  }

  return (
    <div className="flex flex-col items-center min-h-screen py-8 px-4">
      <div className="w-full max-w-[700px]">
        <h1 className="text-2xl font-bold mb-6" style={{ color: 'var(--color-text-primary)' }}>
          KOL Management
        </h1>

        {/* Add KOL Form */}
        <form onSubmit={handleSubmit} className="flex gap-3 mb-8">
          <input
            value={handle}
            onChange={(e) => setHandle(e.target.value)}
            placeholder="@handle"
            className="flex-1 px-4 py-3 rounded-lg outline-none transition-colors"
            style={{
              background: 'var(--color-surface)',
              border: '1px solid var(--color-border)',
              color: 'var(--color-text-primary)',
              fontFamily: "'JetBrains Mono', monospace",
            }}
            onFocus={(e) => { e.target.style.borderColor = 'var(--color-accent)' }}
            onBlur={(e) => { e.target.style.borderColor = 'var(--color-border)' }}
          />
          <input
            value={name}
            onChange={(e) => setName(e.target.value)}
            placeholder="Name (optional)"
            className="w-40 px-4 py-3 rounded-lg outline-none transition-colors"
            style={{
              background: 'var(--color-surface)',
              border: '1px solid var(--color-border)',
              color: 'var(--color-text-primary)',
            }}
            onFocus={(e) => { e.target.style.borderColor = 'var(--color-accent)' }}
            onBlur={(e) => { e.target.style.borderColor = 'var(--color-border)' }}
          />
          <button
            type="submit"
            className="px-6 py-3 rounded-lg font-medium cursor-pointer"
            style={{ background: 'var(--color-accent)', color: 'white' }}
          >
            + Add
          </button>
        </form>

        {/* KOL List */}
        <div className="text-xs uppercase tracking-wider mb-3" style={{ color: 'var(--color-text-muted)' }}>
          Pinned Accounts ({kols.length})
        </div>

        {isLoading && <p style={{ color: 'var(--color-text-muted)' }}>Loading...</p>}

        <div className="grid grid-cols-2 gap-3">
          {kols.map((kol) => (
            <div
              key={kol.id}
              className="flex items-center gap-3 p-3 rounded-lg transition-colors"
              style={{ background: 'var(--color-surface)', border: '1px solid var(--color-border)' }}
            >
              <div
                className="w-9 h-9 rounded-full flex items-center justify-center text-sm font-semibold shrink-0"
                style={{ background: 'var(--color-surface-elevated)', color: 'var(--color-accent)' }}
              >
                {kol.handle.replace('@', '').slice(0, 2).toUpperCase()}
              </div>
              <div className="flex-1 min-w-0">
                <div className="text-sm font-medium truncate" style={{ color: 'var(--color-text-primary)' }}>
                  {kol.name || kol.handle}
                </div>
                <div className="text-xs truncate" style={{ color: 'var(--color-text-muted)' }}>
                  {kol.handle}
                </div>
                <div className="text-[10px] mt-0.5" style={{ color: 'var(--color-accent)' }}>
                  Pinned
                </div>
              </div>
              <button
                onClick={() => deleteMutation.mutate(kol.id)}
                className="p-1 rounded text-xs cursor-pointer transition-colors"
                style={{ color: 'var(--color-text-muted)', border: '1px solid transparent' }}
                onMouseEnter={(e) => {
                  e.currentTarget.style.borderColor = 'var(--color-error)'
                  e.currentTarget.style.color = 'var(--color-error)'
                }}
                onMouseLeave={(e) => {
                  e.currentTarget.style.borderColor = 'transparent'
                  e.currentTarget.style.color = 'var(--color-text-muted)'
                }}
              >
                ×
              </button>
            </div>
          ))}
        </div>

        {kols.length === 0 && !isLoading && (
          <p className="text-center py-8" style={{ color: 'var(--color-text-muted)' }}>
            No KOLs tracked yet. Add accounts above to start scraping.
          </p>
        )}

        {/* Nav */}
        <nav className="fixed bottom-0 left-0 right-0 flex justify-center gap-8 py-4" style={{ borderTop: '1px solid var(--color-border)', background: 'var(--color-bg)' }}>
          <a href="/" className="text-sm font-medium" style={{ color: 'var(--color-text-muted)' }}>Dashboard</a>
          <a href="/review" className="text-sm font-medium" style={{ color: 'var(--color-text-muted)' }}>Review</a>
          <a href="/approved" className="text-sm font-medium" style={{ color: 'var(--color-text-muted)' }}>Approved</a>
          <a href="/kols" className="text-sm font-medium" style={{ color: 'var(--color-accent)' }}>KOLs</a>
        </nav>
      </div>
    </div>
  )
}
