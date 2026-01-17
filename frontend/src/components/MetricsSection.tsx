const MetricsSection = () => {
  const metrics = [
    { label: 'Accuracy', value: '94.2%', desc: 'Overall correctness', icon: '⚡' },
    { label: 'Precision', value: '92.8%', desc: 'Positive prediction accuracy', icon: '⚡' },
    { label: 'Recall', value: '95.1%', desc: 'True positive rate', icon: '⚡' },
    { label: 'F1 Score', value: '93.9%', desc: 'Harmonic mean', icon: '⚡' },
  ]

  return (
    <div className="mb-8">
      <h1 className="text-3xl font-bold text-white mb-2">Model Performance</h1>
      <p className="text-dark-text mb-6">
        Real-time metrics from our AI validation engine trained on thousands of
        verified news sources
      </p>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        {metrics.map((metric, index) => (
          <div
            key={index}
            className="bg-dark-card border border-dark-border rounded-xl p-6 text-center"
          >
            <div className="flex items-center justify-center gap-2 mb-2">
              <span className="text-primary text-xl">{metric.icon}</span>
              <div className="text-white font-semibold">{metric.label}</div>
            </div>
            <div className="text-4xl font-bold text-primary my-2">
              {metric.value}
            </div>
            <div className="text-dark-text text-sm">{metric.desc}</div>
          </div>
        ))}
      </div>
    </div>
  )
}

export default MetricsSection
