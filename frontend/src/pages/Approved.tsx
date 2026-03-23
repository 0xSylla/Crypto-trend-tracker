import { useState } from 'react'
import { useNavigate } from 'react-router'
import { useCurrentBatch, useApprovedItems } from '../hooks/useApi'

export default function Approved() {
  const navigate = useNavigate()
  const { data: batchData } = useCurrentBatch()
  const batchId = batchData?.data?.id
  const { data, isLoading } = useApprovedItems(batchId)
  const items = (data?.data || []) as Array<{
    suggestionId: number
    type: string
    content: string
    editedContent: string | null
    contextSummary: string | null
    tone: string | null
    reviewedAt: string
  }>

  return (
    <div className="flex flex-col items-center min-h-screen py-8 px-4">
      <div className="w-full max-w-[600px]">
        {/* Header */}
        <div className="text-center mb-8">
          <div className="text-5xl font-bold" style={{ color: 'var(--color-success)' }}>
            {items.length}
          </div>
          <p className="text-sm mt-1" style={{ color: 'var(--color-text-secondary)' }}>
            items approved — ready to post
          </p>
        </div>

        {isLoading && (
          <p className="text-center" style={{ color: 'var(--color-text-muted)' }}>Loading...</p>
        )}

        {/* Items */}
        {items.map((item) => (
          <ApprovedItem key={item.suggestionId} item={item} />
        ))}

        {items.length === 0 && !isLoading && (
          <p className="text-center" style={{ color: 'var(--color-text-muted)' }}>
            No approved items yet. Complete a review session first.
          </p>
        )}

        <button
          onClick={() => navigate('/')}
          className="w-full mt-6 py-3 rounded-xl font-medium cursor-pointer"
          style={{
            background: 'transparent',
            color: 'var(--color-text-secondary)',
            border: '1px solid var(--color-border)',
          }}
        >
          Back to Dashboard
        </button>
      </div>
    </div>
  )
}

const TYPE_COLORS: Record<string, string> = {
  comment: 'var(--color-success)',
  qt: 'var(--color-accent)',
  original: 'var(--color-warning)',
}

function ApprovedItem({ item }: { item: { suggestionId: number; type: string; content: string; contextSummary: string | null } }) {
  const [copied, setCopied] = useState(false)

  const handleCopy = async () => {
    await navigator.clipboard.writeText(item.content)
    setCopied(true)
    setTimeout(() => setCopied(false), 2000)
  }

  return (
    <div
      className="flex items-start gap-3 p-4 rounded-lg mb-3"
      style={{ background: 'var(--color-surface)', border: '1px solid var(--color-border)' }}
    >
      <div className="flex-1">
        <div className="flex items-center gap-2 mb-2">
          <div
            className="w-2 h-2 rounded-full"
            style={{ background: TYPE_COLORS[item.type] || 'var(--color-text-muted)' }}
          />
          <span className="text-xs" style={{ color: 'var(--color-text-muted)' }}>
            {item.type === 'comment' ? 'Comment' : item.type === 'qt' ? 'Quote Tweet' : 'Original'}
            {item.contextSummary && ` · ${item.contextSummary.slice(0, 50)}`}
          </span>
        </div>
        <p
          className="text-sm leading-relaxed"
          style={{ fontFamily: "'JetBrains Mono', monospace", color: 'var(--color-text-primary)' }}
        >
          {item.content}
        </p>
      </div>
      <button
        onClick={handleCopy}
        className="px-4 py-2 rounded-md text-xs font-medium whitespace-nowrap cursor-pointer transition-all"
        style={{
          background: 'var(--color-surface-elevated)',
          border: '1px solid var(--color-border)',
          color: copied ? 'var(--color-success)' : 'var(--color-text-secondary)',
        }}
      >
        {copied ? 'Copied!' : 'Copy'}
      </button>
    </div>
  )
}
