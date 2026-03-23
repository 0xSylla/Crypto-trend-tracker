import { useRef, useEffect } from 'react'
import type { Suggestion, ContentType } from '../types'

const BADGE_COLORS: Record<ContentType, { bg: string; text: string; label: string }> = {
  comment: { bg: 'rgba(34,197,94,0.15)', text: 'var(--color-success)', label: 'Comment' },
  qt: { bg: 'rgba(139,92,246,0.15)', text: 'var(--color-accent)', label: 'QT' },
  original: { bg: 'rgba(245,158,11,0.15)', text: 'var(--color-warning)', label: 'Original' },
}

interface ReviewCardProps {
  suggestion: Suggestion
  isEditing: boolean
  editText: string
  onEditTextChange: (text: string) => void
}

export default function ReviewCard({ suggestion, isEditing, editText, onEditTextChange }: ReviewCardProps) {
  const textareaRef = useRef<HTMLTextAreaElement>(null)
  const badge = BADGE_COLORS[suggestion.type]

  useEffect(() => {
    if (isEditing && textareaRef.current) {
      textareaRef.current.focus()
      textareaRef.current.selectionStart = textareaRef.current.value.length
    }
  }, [isEditing])

  return (
    <div
      className="w-full max-w-[600px] rounded-xl border p-6 transition-all"
      style={{
        background: 'var(--color-surface)',
        borderColor: isEditing ? 'var(--color-edit)' : 'var(--color-border)',
        boxShadow: '0 0 30px rgba(139, 92, 246, 0.08)',
      }}
    >
      {/* Header: Badge + Handle */}
      <div className="flex items-center gap-3 mb-4">
        <span
          className="px-2.5 py-1 rounded-md text-xs font-semibold uppercase tracking-wide"
          style={{ background: badge.bg, color: badge.text }}
        >
          {badge.label}
        </span>
        <div
          className="w-8 h-8 rounded-full flex items-center justify-center text-sm font-semibold"
          style={{ background: 'var(--color-surface-elevated)', color: 'var(--color-accent)' }}
        >
          {(suggestion.contextSummary?.[0] || '?').toUpperCase()}
        </div>
        <span className="text-sm" style={{ color: 'var(--color-text-secondary)' }}>
          {suggestion.contextSummary?.match(/@\w+/)?.[0] || 'CT'}
        </span>
      </div>

      {/* Context Summary */}
      {suggestion.contextSummary && (
        <div
          className="text-sm p-3 rounded-lg mb-4"
          style={{
            background: 'rgba(30, 30, 48, 0.5)',
            borderLeft: '3px solid var(--color-border)',
            color: 'var(--color-text-secondary)',
            fontFamily: "'JetBrains Mono', monospace",
          }}
        >
          {suggestion.contextSummary}
        </div>
      )}

      {/* Suggestion Text or Edit Area */}
      {isEditing ? (
        <textarea
          ref={textareaRef}
          value={editText}
          onChange={(e) => onEditTextChange(e.target.value)}
          className="w-full bg-transparent border rounded-lg p-3 mb-4 resize-none outline-none"
          style={{
            borderColor: 'var(--color-edit)',
            color: 'var(--color-text-primary)',
            fontFamily: "'JetBrains Mono', monospace",
            fontSize: '16px',
            lineHeight: '1.6',
            minHeight: '100px',
          }}
        />
      ) : (
        <p
          className="mb-6"
          style={{
            fontFamily: "'JetBrains Mono', monospace",
            fontSize: '16px',
            lineHeight: '1.6',
            color: 'var(--color-text-primary)',
          }}
        >
          {suggestion.content}
        </p>
      )}

      {/* Keyboard Hints */}
      <div
        className="flex justify-center gap-8 pt-4"
        style={{ borderTop: '1px solid var(--color-border)' }}
      >
        {isEditing ? (
          <>
            <KeyHint label="Confirm" keys="Enter" color="var(--color-success)" />
            <KeyHint label="Cancel" keys="Esc" color="var(--color-text-muted)" />
          </>
        ) : (
          <>
            <KeyHint label="Skip" keys="←" color="var(--color-skip)" />
            <KeyHint label="Edit" keys="E" color="var(--color-edit)" />
            <KeyHint label="Approve" keys="→" color="var(--color-success)" />
          </>
        )}
      </div>
    </div>
  )
}

function KeyHint({ label, keys, color }: { label: string; keys: string; color: string }) {
  return (
    <div className="flex items-center gap-2 text-xs" style={{ color: 'var(--color-text-muted)' }}>
      <span
        className="px-2 py-1 rounded text-xs"
        style={{
          background: 'var(--color-surface-elevated)',
          border: '1px solid var(--color-border)',
          fontFamily: "'JetBrains Mono', monospace",
          color,
        }}
      >
        {keys}
      </span>
      {label}
    </div>
  )
}
