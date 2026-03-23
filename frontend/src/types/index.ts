export type ContentType = 'comment' | 'qt' | 'original'
export type BatchPeriod = 'morning' | 'afternoon'
export type ReviewAction = 'approved' | 'edited' | 'skipped'

export interface Kol {
  id: number
  handle: string
  name: string | null
  isPinned: boolean
  category: string | null
  addedAt: string
}

export interface ScrapedPost {
  id: number
  authorHandle: string
  content: string
  engagementMetrics: Record<string, unknown> | null
  trendTopic: string | null
  scrapedAt: string
  sourceMethod: string | null
}

export interface Suggestion {
  id: number
  batchId: number
  type: ContentType
  content: string
  contextSummary: string | null
  scrapedPostId: number | null
  tone: string | null
  createdAt: string
}

export interface Batch {
  id: number
  period: BatchPeriod
  status: string
  createdAt: string
  suggestionCount: number
}

export interface Review {
  id: number
  suggestionId: number
  action: ReviewAction
  editedContent: string | null
  reviewedAt: string
}

export interface StatusResponse {
  data: {
    status: string
    database: boolean
  }
}

export interface ApiError {
  error: boolean
  code: string
  message: string
  detail: string
}
