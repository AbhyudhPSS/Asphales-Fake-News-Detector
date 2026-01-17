import { VerificationResult } from '../types'

interface ResultSectionProps {
  result: VerificationResult | null
}

const ResultSection = ({ result }: ResultSectionProps) => {
  const getLabelColor = (label: string) => {
    switch (label) {
      case 'True':
        return 'text-primary'
      case 'Likely True':
        return 'text-cyan-400'
      case 'Likely False':
        return 'text-orange-400'
      case 'False':
        return 'text-red-500'
      default:
        return 'text-white'
    }
  }

  if (!result) {
    return (
      <div className="bg-dark-card border border-dark-border rounded-2xl p-8 mb-8 text-center">
        <div className="text-6xl text-primary mb-4">🛡️ ✓</div>
        <h2 className="text-2xl font-bold text-white mb-4">Ready to Verify</h2>
        <p className="text-dark-text">
          Enter a news headline or article above and click "Validate" to check
          its authenticity using our AI-powered verification engine.
        </p>
      </div>
    )
  }

  return (
    <div className="bg-dark-card border border-dark-border rounded-2xl p-8 mb-8 text-center">
      <div className="text-6xl text-primary mb-4">🛡️</div>
      <h2 className={`text-3xl font-bold mb-4 ${getLabelColor(result.label)}`}>
        {result.label}
      </h2>
      <p className="text-dark-text text-lg mb-4">
        Verification Score:{' '}
        <span className="text-primary font-bold">{result.score.toFixed(2)}</span>
      </p>
      <div className="bg-dark-border rounded-xl p-4 mb-6 text-white">
        {result.explanation}
      </div>

      {/* Score Breakdown */}
      {result.breakdown && (
        <div className="mt-6">
          <h3 className="text-xl font-bold text-white mb-4">Score Breakdown</h3>
          <div className="grid grid-cols-3 gap-4">
            <div className="bg-dark-border rounded-lg p-4">
              <div className="text-sm text-dark-text mb-1">Semantic Similarity</div>
              <div className="text-2xl font-bold text-primary">
                {result.breakdown.semantic_similarity.toFixed(2)}
              </div>
            </div>
            <div className="bg-dark-border rounded-lg p-4">
              <div className="text-sm text-dark-text mb-1">Source Credibility</div>
              <div className="text-2xl font-bold text-primary">
                {result.breakdown.source_credibility.toFixed(2)}
              </div>
            </div>
            <div className="bg-dark-border rounded-lg p-4">
              <div className="text-sm text-dark-text mb-1">Clickbait Score</div>
              <div className="text-2xl font-bold text-primary">
                {result.breakdown.clickbait.toFixed(2)}
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Article Links */}
      {result.article_links && result.article_links.length > 0 && (
        <div className="mt-6">
          <h3 className="text-xl font-bold text-white mb-4">Supporting Articles</h3>
          <div className="space-y-2 text-left">
            {result.article_links.map((link, index) => (
              <a
                key={index}
                href={link}
                target="_blank"
                rel="noopener noreferrer"
                className="block text-primary hover:underline"
              >
                {index + 1}. {link}
              </a>
            ))}
          </div>
        </div>
      )}
    </div>
  )
}

export default ResultSection
