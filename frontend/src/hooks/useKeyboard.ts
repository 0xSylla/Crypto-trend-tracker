import { useEffect } from 'react'

interface KeyboardActions {
  onApprove?: () => void
  onSkip?: () => void
  onEdit?: () => void
  onConfirmEdit?: () => void
  onCancelEdit?: () => void
  onUndo?: () => void
  isEditing?: boolean
  enabled?: boolean
}

export function useKeyboard({
  onApprove,
  onSkip,
  onEdit,
  onConfirmEdit,
  onCancelEdit,
  onUndo,
  isEditing = false,
  enabled = true,
}: KeyboardActions) {
  useEffect(() => {
    if (!enabled) return

    function handleKeyDown(e: KeyboardEvent) {
      // In edit mode, only handle Enter and Escape
      if (isEditing) {
        if (e.key === 'Enter' && !e.shiftKey) {
          e.preventDefault()
          onConfirmEdit?.()
        } else if (e.key === 'Escape') {
          e.preventDefault()
          onCancelEdit?.()
        }
        return
      }

      // Normal review mode
      switch (e.key) {
        case 'ArrowRight':
        case 'd':
        case 'D':
          e.preventDefault()
          onApprove?.()
          break
        case 'ArrowLeft':
        case 'a':
        case 'A':
          e.preventDefault()
          onSkip?.()
          break
        case 'e':
        case 'E':
          e.preventDefault()
          onEdit?.()
          break
        case 'z':
          if (e.ctrlKey || e.metaKey) {
            e.preventDefault()
            onUndo?.()
          }
          break
      }
    }

    window.addEventListener('keydown', handleKeyDown)
    return () => window.removeEventListener('keydown', handleKeyDown)
  }, [onApprove, onSkip, onEdit, onConfirmEdit, onCancelEdit, onUndo, isEditing, enabled])
}
