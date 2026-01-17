const Header = () => {
  return (
    <div className="text-center py-8 px-6 mb-8 bg-gradient-header rounded-2xl">
      <div className="text-6xl mb-4 text-primary">🛡️</div>
      <h1 className="text-6xl font-extrabold mb-2 tracking-wide">
        <span className="text-white">SATYA</span>{' '}
        <span className="text-primary">AI</span>
      </h1>
      <p className="text-xl text-white font-light mb-4">
        Fake News Validation Engine
      </p>
      <p className="text-dark-text text-base max-w-3xl mx-auto leading-relaxed">
        Leverage advanced machine learning to instantly verify news authenticity.
        <br />
        Protect yourself from misinformation with AI-powered truth detection.
      </p>
    </div>
  )
}

export default Header
