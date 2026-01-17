# 🛡️ SATYA AI - Fake News Validation Engine

A comprehensive AI-powered fake news verification system that combines semantic similarity analysis, source credibility checking, and clickbait detection to classify news headlines as **True**, **Likely True**, **Likely False**, or **False**, with explainable reasoning and supporting evidence links.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)
![React](https://img.shields.io/badge/React-18.2-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)

## ✨ Features

- **Multi-Source Verification**: Fetches articles from RSS feeds, NewsAPI, and Google Custom Search
- **Three Verification Signals**:
  - **Semantic Similarity** (45% weight) - Uses Sentence-BERT to measure similarity to trusted sources
  - **Source Credibility** (35% weight) - Checks if headline appears in credible news outlets
  - **Clickbait Detection** (20% weight) - Detects sensational or exaggerated language
- **Dual Frontend Options**:
  - **Streamlit Web App** - Quick and easy Python-based interface
  - **React Frontend** - Modern, responsive UI matching the reference design
- **REST API** - FastAPI backend for integration with other applications
- **Explainable Results** - Provides detailed score breakdowns and explanations

## 🏗️ System Architecture

```
┌─────────────────┐
│   Frontend      │
│  (React/Streamlit)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   FastAPI API    │
│   (api.py)       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Verifier Core  │
│  (verifier.py)   │
└────────┬────────┘
         │
    ┌────┴────┐
    ▼         ▼         ▼
┌────────┐ ┌────────┐ ┌──────────┐
│Semantic│ │Source  │ │Clickbait │
│Similar │ │Credib. │ │Detection │
└────────┘ └────────┘ └──────────┘
```

## 📁 Project Structure

```
fakenews/
├── api.py                      # FastAPI REST API backend
├── app.py                      # Streamlit frontend
├── verifier.py                 # Main verification orchestrator
├── analysis/                   # Verification analysis modules
│   ├── semantic_similarity.py
│   ├── clickbait_detector.py
│   └── source_credibility.py
├── config/                     # Configuration modules
│   └── decision_config.py
├── data_fetching/              # Data source modules
│   ├── rss_fetcher.py
│   ├── newsapi_fetcher.py
│   └── google_search_fetcher.py
├── src/                        # Decision logic modules
│   ├── decision_engine.py
│   ├── decision_logic.py
│   └── result_formatter.py
├── frontend/                   # React frontend
│   ├── src/
│   │   ├── components/        # React components
│   │   ├── App.tsx
│   │   └── types.ts
│   ├── package.json
│   └── vite.config.ts
├── tests/                      # Unit tests
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variables template
└── README.md                   # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Node.js 16+ and npm (for React frontend)
- API Keys:
  - NewsAPI key from [newsapi.org](https://newsapi.org/)
  - Google API key and Custom Search Engine ID from [Google Cloud Console](https://console.cloud.google.com/)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/fakenews.git
   cd fakenews
   ```

2. **Set up Python environment**
   ```bash
   # Create virtual environment
   python -m venv venv
   
   # Activate virtual environment
   # Windows:
   .\venv\Scripts\Activate.ps1
   # Linux/Mac:
   source venv/bin/activate
   
   # Install dependencies
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   ```bash
   # Copy example file
   cp .env.example .env
   
   # Edit .env and add your API keys
   NEWSAPI_KEY=your_key_here
   GOOGLE_API_KEY=your_key_here
   GOOGLE_CSE_ID=your_cse_id_here
   ```

4. **Set up React frontend (optional)**
   ```bash
   cd frontend
   npm install
   cd ..
   ```

## 🎯 Usage

### Option 1: Streamlit Frontend (Easiest)

```bash
# Windows
.\run_app.bat

# Linux/Mac
./run_app.sh

# Or manually
streamlit run app.py
```

Then open your browser to: **http://localhost:8501**

### Option 2: React Frontend (Recommended)

**Terminal 1 - Start Backend API:**
```bash
# Windows
.\run_backend.bat

# Linux/Mac
./run_backend.sh

# Or manually
python api.py
```

Backend runs on: **http://localhost:8000**

**Terminal 2 - Start React Frontend:**
```bash
cd frontend
npm run dev
```

Frontend runs on: **http://localhost:3000**

### Option 3: Python API

```python
from verifier import verify_headline

result = verify_headline("Scientists discover new planet in habitable zone")
print(f"Label: {result['label']}")
print(f"Score: {result['score']:.2f}")
print(f"Explanation: {result['explanation']}")
print(f"Article Links: {result['article_links']}")
```

### Option 4: REST API

```bash
# Using curl
curl -X POST "http://localhost:8000/verify" \
     -H "Content-Type: application/json" \
     -d '{"headline": "Your headline here"}'

# API Documentation
# Visit http://localhost:8000/docs for interactive API docs
```

## 📊 Verification Process

1. **Data Collection**: Fetches articles from multiple sources (RSS, NewsAPI, Google Search)
2. **Semantic Analysis**: Calculates similarity using Sentence-BERT embeddings
3. **Credibility Check**: Evaluates source reputation and trustworthiness
4. **Clickbait Detection**: Identifies sensational language patterns
5. **Weighted Scoring**: Combines all signals with configurable weights
6. **Label Assignment**: Maps final score to verification label
7. **Result Formatting**: Provides explanation and supporting evidence

## ⚙️ Configuration

### Decision Weights (Optional)

You can customize the verification weights in `.env`:

```env
DECISION_SEMANTIC_WEIGHT=0.45
DECISION_CREDIBILITY_WEIGHT=0.35
DECISION_CLICKBAIT_WEIGHT=0.20
```

### Thresholds (Optional)

Customize label thresholds:

```env
DECISION_THRESHOLD_TRUE=0.75
DECISION_THRESHOLD_LIKELY_TRUE=0.60
DECISION_THRESHOLD_LIKELY_FALSE=0.40
```

## 🧪 Testing

```bash
# Run all tests
python -m unittest discover tests

# Run specific test file
python -m unittest tests.test_decision_logic -v

# Run test script
python test_run.py
```

## 🛠️ Development

### Code Formatting
```bash
black .
```

### Linting
```bash
flake8 .
```

### Type Checking
```bash
mypy .
```

## 📡 API Endpoints

### POST `/verify`
Verify a news headline or article.

**Request:**
```json
{
  "headline": "Your news headline here"
}
```

**Response:**
```json
{
  "label": "True",
  "score": 0.93,
  "explanation": "Multiple trusted sources reported...",
  "article_links": ["url1", "url2", "url3"],
  "breakdown": {
    "semantic_similarity": 0.83,
    "source_credibility": 1.0,
    "clickbait": 0.0,
    "clickbait_inverted": 1.0
  }
}
```

### GET `/health`
Health check endpoint.

### GET `/docs`
Interactive API documentation (Swagger UI).

## 🎨 Frontend Features

### Streamlit Frontend
- Dark theme matching reference design
- Real-time verification
- Score breakdown visualization
- Article links display
- Model performance metrics

### React Frontend
- Modern, responsive design
- TypeScript for type safety
- Tailwind CSS styling
- Component-based architecture
- Fast API integration

## 🔒 Security & Privacy

- All API keys are stored in `.env` file (never committed)
- Data is processed securely and never stored
- CORS enabled for frontend-backend communication
- Input validation on all endpoints

## 📝 License

[Add your license here]

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📧 Contact

[Add your contact information]

## 🙏 Acknowledgments

- Sentence-BERT for semantic similarity
- NewsAPI for news article access
- Google Custom Search API for web search
- All open-source contributors

---

**Made with ❤️ for fighting misinformation**
