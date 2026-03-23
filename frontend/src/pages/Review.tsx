import { useEffect, useState } from 'react'
import { useNavigate } from 'react-router'
import { useCurrentBatch, useBatchSuggestions, useReviewMutation, useUndoMutation } from '../hooks/useApi'
import { useReviewSession } from '../hooks/useReviewSession'
import { useKeyboard } from '../hooks/useKeyboard'
import CardStack from '../components/CardStack'

export default function Review() {
  const navigate = useNavigate()
  const { data: batchData } = useCurrentBatch()
  const batchId = batchData?.data?.id
  const { data: suggestionsData } = useBatchSuggestions(batchId)
  const reviewMutation = useReviewMutation()
  const undoMutation = useUndoMutation()

  const session = useReviewSession()
  const [editText, setEditText] = useState('')

  // Init session when suggestions load
  useEffect(() => {
    if (suggestionsData?.data && suggestionsData.data.length > 0) {
      session.init(suggestionsData.data)
    }
  }, [suggestionsData])

  // Sync edit text
  useEffect(() => {
    if (session.isEditing && session.currentCard) {
      setEditText(session.currentCard.content)
    }
  }, [session.isEditing])

  const handleApprove = () => {
    if (!session.currentCard) return
    reviewMutation.mutate({
      suggestionId: session.currentCard.id,
      action: 'approved',
    })
    session.approve(session.currentCard.id)
  }

  const handleSkip = () => {
    if (!session.currentCard) return
    reviewMutation.mutate({
      suggestionId: session.currentCard.id,
      action: 'skipped',
    })
    session.skip(session.currentCard.id)
  }

  const handleEdit = () => {
    session.edit()
  }

  const handleConfirmEdit = () => {
    if (!session.currentCard) return
    reviewMutation.mutate({
      suggestionId: session.currentCard.id,
      action: 'edited',
      editedContent: editText,
    })
    session.confirmEdit(session.currentCard.id, editText)
  }

  const handleCancelEdit = () => {
    session.cancelEdit()
  }

  const handleUndo = () => {
    const lastApproved = session.approved[session.approved.length - 1]
    const lastSkipped = session.skipped[session.skipped.length - 1]
    const lastId = lastApproved || lastSkipped
    if (lastId) {
      undoMutation.mutate(lastId)
    }
    session.undo()
  }

  useKeyboard({
    onApprove: handleApprove,
    onSkip: handleSkip,
    onEdit: handleEdit,
    onConfirmEdit: handleConfirmEdit,
    onCancelEdit: handleCancelEdit,
    onUndo: handleUndo,
    isEditing: session.isEditing,
    enabled: !session.isComplete && !!session.currentCard,
  })

  // Completion screen
  if (session.isComplete) {
    return (
      <div className="flex flex-col items-center justify-center min-h-screen">
        <div
          className="text-5xl font-bold mb-4"
          style={{ color: 'var(--color-success)' }}
        >
          {session.approved.length}
        </div>
        <p className="text-lg mb-2" style={{ color: 'var(--color-text-primary)' }}>
          Done! {session.approved.length}/{session.cards.length} approved
        </p>
        <button
          onClick={() => navigate('/approved')}
          className="mt-6 px-8 py-3 rounded-xl font-semibold cursor-pointer"
          style={{
            background: 'var(--color-accent)',
            color: 'white',
          }}
        >
          View Approved Items
        </button>
        <button
          onClick={() => navigate('/')}
          className="mt-3 px-8 py-3 rounded-xl font-medium cursor-pointer"
          style={{
            background: 'transparent',
            color: 'var(--color-text-secondary)',
            border: '1px solid var(--color-border)',
          }}
        >
          Back to Dashboard
        </button>
      </div>
    )
  }

  // Loading
  if (!session.currentCard) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <p style={{ color: 'var(--color-text-secondary)' }}>Loading suggestions...</p>
      </div>
    )
  }

  // Review mode
  return (
    <div className="flex flex-col items-center min-h-screen pt-4 pb-8">
      {/* Progress bar */}
      <div className="w-full max-w-[600px] mb-8 px-4">
        <div className="flex justify-between text-sm mb-2" style={{ color: 'var(--color-text-secondary)' }}>
          <span>{session.totalReviewed}/{session.cards.length} reviewed</span>
          <span style={{ color: 'var(--color-success)' }}>{session.approved.length} approved</span>
        </div>
        <div className="w-full h-1 rounded-full" style={{ background: 'var(--color-border)' }}>
          <div
            className="h-full rounded-full transition-all duration-300"
            style={{
              width: `${(session.totalReviewed / session.cards.length) * 100}%`,
              background: 'var(--color-accent)',
            }}
          />
        </div>
      </div>

      {/* Card Stack */}
      <CardStack
        currentCard={session.currentCard}
        nextCard={session.nextCard}
        isEditing={session.isEditing}
        editText={editText}
        onEditTextChange={setEditText}
      />
    </div>
  )
}
