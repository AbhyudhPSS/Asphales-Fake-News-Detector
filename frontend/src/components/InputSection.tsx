import { useState } from 'react'
import { Send } from 'lucide-react'
import { InputType } from '../types'

interface InputSectionProps {
  inputType: InputType
  onInputTypeChange: (type: InputType) => void
  onVerify: (text: string) => void
  loading: boolean
}

const InputSection = ({
  inputType,
  onInputTypeChange,
  onVerify,
  loading,
}: InputSectionProps) => {
  const [text, setText] = useState('')
  const maxChars = inputType === 'Headline' ? 300 : 2000

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    onVerify(text)
  }

  return (
    <div className="bg-dark-card border border-dark-border rounded-2xl p-8 mb-8">
      <h2 className="text-2xl font-bold text-white mb-2">Validate News Content</h2>
      <p className="text-dark-text mb-6">
        Paste any news headline below for instant AI validation
      </p>

      {/* Input Type Toggle */}
      <div className="grid grid-cols-2 gap-4 mb-6">
        <button
          onClick={() => onInputTypeChange('Headline')}
          className={`py-3 px-4 rounded-lg font-medium transition-all ${
            inputType === 'Headline'
              ? 'bg-gradient-button text-white'
              : 'bg-dark-card border-2 border-dark-border text-dark-text hover:border-primary'
          }`}
        >
          📰 Headline
        </button>
        <button
          onClick={() => onInputTypeChange('Full Article')}
          className={`py-3 px-4 rounded-lg font-medium transition-all ${
            inputType === 'Full Article'
              ? 'bg-gradient-button text-white'
              : 'bg-dark-card border-2 border-dark-border text-dark-text hover:border-primary'
          }`}
        >
          📄 Full Article
        </button>
      </div>

      {/* Text Input */}
      <form onSubmit={handleSubmit}>
        <textarea
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder={
            inputType === 'Headline'
              ? 'Enter a news headline to verify its authenticity...'
              : 'Enter a full news article to verify its authenticity...'
          }
          maxLength={maxChars}
          className="w-full h-40 bg-dark-card border border-dark-border rounded-xl p-4 text-white placeholder-dark-text resize-none focus:outline-none focus:border-primary transition-colors"
        />
        <div className="flex items-center justify-between mt-4">
          <div className="flex items-center gap-2 text-dark-text text-sm">
            <span className="text-green-500">●</span>
            <span>Your data is processed securely and never stored</span>
          </div>
          <div className="text-dark-text text-sm">
            {text.length}/{maxChars}
          </div>
        </div>

        {/* Submit Button */}
        <button
          type="submit"
          disabled={loading || !text.trim()}
          className="w-full mt-6 bg-gradient-button text-white py-4 rounded-xl font-semibold text-lg hover:opacity-90 transition-opacity disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center gap-2"
        >
          {loading ? (
            <>
              <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white"></div>
              <span>Analyzing...</span>
            </>
          ) : (
            <>
              <Send size={20} />
              <span>Validate {inputType}</span>
            </>
          )}
        </button>
      </form>
    </div>
  )
}

export default InputSection
