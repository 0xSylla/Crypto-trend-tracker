import { useReducer, useCallback } from 'react'
import type { Suggestion } from '../types'

interface ReviewState {
  cards: Suggestion[]
  currentIndex: number
  approved: number[]
  skipped: number[]
  editHistory: { index: number; action: 'approved' | 'skipped' }[]
  isEditing: boolean
  editText: string
}

type ReviewAction =
  | { type: 'INIT'; cards: Suggestion[] }
  | { type: 'APPROVE'; suggestionId: number }
  | { type: 'SKIP'; suggestionId: number }
  | { type: 'EDIT' }
  | { type: 'CONFIRM_EDIT'; suggestionId: number; editedContent: string }
  | { type: 'CANCEL_EDIT' }
  | { type: 'UNDO' }

const initialState: ReviewState = {
  cards: [],
  currentIndex: 0,
  approved: [],
  skipped: [],
  editHistory: [],
  isEditing: false,
  editText: '',
}

function reducer(state: ReviewState, action: ReviewAction): ReviewState {
  switch (action.type) {
    case 'INIT':
      return { ...initialState, cards: action.cards }

    case 'APPROVE':
      return {
        ...state,
        approved: [...state.approved, action.suggestionId],
        editHistory: [...state.editHistory, { index: state.currentIndex, action: 'approved' }],
        currentIndex: state.currentIndex + 1,
        isEditing: false,
        editText: '',
      }

    case 'SKIP':
      return {
        ...state,
        skipped: [...state.skipped, action.suggestionId],
        editHistory: [...state.editHistory, { index: state.currentIndex, action: 'skipped' }],
        currentIndex: state.currentIndex + 1,
        isEditing: false,
        editText: '',
      }

    case 'EDIT':
      return {
        ...state,
        isEditing: true,
        editText: state.cards[state.currentIndex]?.content || '',
      }

    case 'CONFIRM_EDIT':
      return {
        ...state,
        approved: [...state.approved, action.suggestionId],
        editHistory: [...state.editHistory, { index: state.currentIndex, action: 'approved' }],
        currentIndex: state.currentIndex + 1,
        isEditing: false,
        editText: '',
      }

    case 'CANCEL_EDIT':
      return { ...state, isEditing: false, editText: '' }

    case 'UNDO': {
      if (state.editHistory.length === 0) return state
      const lastAction = state.editHistory[state.editHistory.length - 1]
      const newApproved = lastAction.action === 'approved'
        ? state.approved.slice(0, -1)
        : state.approved
      const newSkipped = lastAction.action === 'skipped'
        ? state.skipped.slice(0, -1)
        : state.skipped
      return {
        ...state,
        currentIndex: lastAction.index,
        approved: newApproved,
        skipped: newSkipped,
        editHistory: state.editHistory.slice(0, -1),
        isEditing: false,
        editText: '',
      }
    }

    default:
      return state
  }
}

export function useReviewSession() {
  const [state, dispatch] = useReducer(reducer, initialState)

  const init = useCallback((cards: Suggestion[]) => dispatch({ type: 'INIT', cards }), [])
  const approve = useCallback((id: number) => dispatch({ type: 'APPROVE', suggestionId: id }), [])
  const skip = useCallback((id: number) => dispatch({ type: 'SKIP', suggestionId: id }), [])
  const edit = useCallback(() => dispatch({ type: 'EDIT' }), [])
  const confirmEdit = useCallback((id: number, text: string) =>
    dispatch({ type: 'CONFIRM_EDIT', suggestionId: id, editedContent: text }), [])
  const cancelEdit = useCallback(() => dispatch({ type: 'CANCEL_EDIT' }), [])
  const undo = useCallback(() => dispatch({ type: 'UNDO' }), [])

  const currentCard = state.cards[state.currentIndex] || null
  const nextCard = state.cards[state.currentIndex + 1] || null
  const isComplete = state.currentIndex >= state.cards.length && state.cards.length > 0
  const totalReviewed = state.approved.length + state.skipped.length

  return {
    ...state,
    currentCard,
    nextCard,
    isComplete,
    totalReviewed,
    init,
    approve,
    skip,
    edit,
    confirmEdit,
    cancelEdit,
    undo,
  }
}
