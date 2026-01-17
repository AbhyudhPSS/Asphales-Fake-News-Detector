import { useState } from 'react'
import Header from './components/Header'
import InputSection from './components/InputSection'
import ResultSection from './components/ResultSection'
import MetricsSection from './components/MetricsSection'
import ConfusionMatrix from './components/ConfusionMatrix'
import { VerificationResult } from './types'

function App() {
  const [result, setResult] = useState<VerificationResult | null>(null)
  const [loading, setLoading] = useState(false)
  const [inputType, setInputType] = useState<'Headline' | 'Full Article'>('Headline')

  const handleVerify = async (text: string) => {
    if (!text.trim()) {
      alert('Please enter a headline or article to validate.')
      return
    }

    setLoading(true)
    try {
      const response = await fetch('/api/verify', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ headline: text }),
      })

      if (!response.ok) {
        throw new Error('Verification failed')
      }

      const data = await response.json()
      setResult(data)
    } catch (error) {
      console.error('Error verifying:', error)
      alert('An error occurred during verification. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-dark">
      <div className="container mx-auto px-4 py-8 max-w-7xl">
        <Header />
        <InputSection
          inputType={inputType}
          onInputTypeChange={setInputType}
          onVerify={handleVerify}
          loading={loading}
        />
        <ResultSection result={result} />
        <MetricsSection />
        <ConfusionMatrix />
      </div>
    </div>
  )
}

export default App
