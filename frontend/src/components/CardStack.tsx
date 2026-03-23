import type { Suggestion } from '../types'
import ReviewCard from './ReviewCard'

interface CardStackProps {
  currentCard: Suggestion
  nextCard: Suggestion | null
  isEditing: boolean
  editText: string
  onEditTextChange: (text: string) => void
}

export default function CardStack({
  currentCard,
  nextCard,
  isEditing,
  editText,
  onEditTextChange,
}: CardStackProps) {
  return (
    <div className="relative flex flex-col items-center">
      {/* Stack shadow layers */}
      <div className="relative w-full max-w-[600px]">
        {/* Back shadow 2 */}
        {nextCard && (
          <div
            className="absolute left-4 right-4 -bottom-3.5 h-2 rounded-b-xl opacity-30"
            style={{ background: 'var(--color-surface)', border: '1px solid var(--color-border)' }}
          />
        )}
        {/* Back shadow 1 */}
        {nextCard && (
          <div
            className="absolute left-2 right-2 -bottom-2 h-2 rounded-b-xl opacity-50"
            style={{ background: 'var(--color-surface)', border: '1px solid var(--color-border)' }}
          />
        )}

        {/* Current card */}
        <ReviewCard
          suggestion={currentCard}
          isEditing={isEditing}
          editText={editText}
          onEditTextChange={onEditTextChange}
        />
      </div>

      {/* Next card preview */}
      {nextCard && (
        <div className="mt-4 w-full max-w-[570px] opacity-50 scale-[0.95] pointer-events-none">
          <ReviewCard
            suggestion={nextCard}
            isEditing={false}
            editText=""
            onEditTextChange={() => {}}
          />
        </div>
      )}
    </div>
  )
}
