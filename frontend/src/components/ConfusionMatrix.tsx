const ConfusionMatrix = () => {
  const matrixData = [
    {
      value: 1847,
      label: 'True Positives',
      desc: 'Correctly identified as authentic',
      color: 'bg-green-500',
    },
    {
      value: 123,
      label: 'False Positives',
      desc: 'Incorrectly marked as authentic',
      color: 'bg-red-500',
    },
    {
      value: 1923,
      label: 'True Negatives',
      desc: 'Correctly identified as false',
      color: 'bg-green-500',
    },
    {
      value: 107,
      label: 'False Negatives',
      desc: 'Incorrectly marked as false',
      color: 'bg-red-500',
    },
  ]

  return (
    <div className="mb-8">
      <h2 className="text-2xl font-bold text-white mb-2">Confusion Matrix</h2>
      <p className="text-dark-text mb-6">Model classification breakdown</p>
      <div className="grid grid-cols-2 gap-4">
        {matrixData.map((item, index) => (
          <div
            key={index}
            className={`${item.color} rounded-xl p-8 text-center text-white`}
          >
            <div className="text-5xl font-bold mb-2">{item.value}</div>
            <div className="text-xl font-semibold mb-2">{item.label}</div>
            <div className="text-sm opacity-90">{item.desc}</div>
          </div>
        ))}
      </div>
    </div>
  )
}

export default ConfusionMatrix
