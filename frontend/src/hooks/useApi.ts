import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { api } from '../lib/api'
import type { Suggestion } from '../types'

interface BatchCurrentResponse {
  data: {
    id: number
    period: string
    status: string
    createdAt: string
    suggestionCount: number
    counts: { comment: number; qt: number; original: number }
  }
}

interface SuggestionsResponse {
  data: Suggestion[]
}

export function useCurrentBatch() {
  return useQuery({
    queryKey: ['batches', 'current'],
    queryFn: () => api.get<BatchCurrentResponse>('/batches/current'),
  })
}

export function useBatchSuggestions(batchId: number | undefined) {
  return useQuery({
    queryKey: ['suggestions', batchId],
    queryFn: () => api.get<SuggestionsResponse>(`/batches/${batchId}/suggestions`),
    enabled: !!batchId,
  })
}

export function useReviewMutation() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: ({ suggestionId, action, editedContent }: {
      suggestionId: number
      action: string
      editedContent?: string
    }) => api.post(`/suggestions/${suggestionId}/review`, { action, editedContent }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['batches'] })
    },
  })
}

export function useUndoMutation() {
  return useMutation({
    mutationFn: (suggestionId: number) => api.post(`/suggestions/${suggestionId}/undo`),
  })
}

export function useApprovedItems(batchId: number | undefined) {
  return useQuery({
    queryKey: ['approved', batchId],
    queryFn: () => api.get<{ data: unknown[] }>(`/approved?batchId=${batchId}`),
    enabled: !!batchId,
  })
}
