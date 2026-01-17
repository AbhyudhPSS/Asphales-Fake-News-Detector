export interface VerificationResult {
  label: 'True' | 'Likely True' | 'Likely False' | 'False'
  score: number
  explanation: string
  article_links: string[]
  breakdown?: {
    semantic_similarity: number
    source_credibility: number
    clickbait: number
    clickbait_inverted: number
  }
}

export type InputType = 'Headline' | 'Full Article'
