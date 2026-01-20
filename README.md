
# 🛡️ SATYA AI

## Fake News Validation Engine

An AI-powered fake news verification system that combines **semantic similarity**, **source credibility**, and **clickbait detection** to classify news headlines as **True**, **Likely True**, **Likely False**, or **False**, with explainable reasoning and supporting evidence links.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)
![React](https://img.shields.io/badge/React-18.2-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)

---

## 📌 Table of Contents

* [Features](#-features)
* [System Architecture](#-system-architecture)
* [Project Structure](#-project-structure)
* [Quick Start](#-quick-start)
* [Usage](#-usage)
* [Verification Process](#-verification-process)
* [Configuration](#-configuration)
* [Testing](#-testing)
* [Development](#-development)
* [API Endpoints](#-api-endpoints)
* [Frontend Features](#-frontend-features)
* [Security & Privacy](#-security--privacy)
* [Contributing](#-contributing)
* [Acknowledgments](#-acknowledgments)

---

## ✨ Features

* **Multi-Source Verification**
  Fetches articles from RSS feeds, NewsAPI, and Google Custom Search.

* **Three Verification Signals**

  * **Semantic Similarity (45%)**
    Uses Sentence-BERT to compare headlines with trusted sources.
  * **Source Credibility (35%)**
    Verifies presence across reputable news outlets.
  * **Clickbait Detection (20%)**
    Detects sensational or misleading language.

* **Dual Frontend Options**

  * **Streamlit Web App** for rapid prototyping
  * **React Frontend** for modern production UI

* **REST API**
  FastAPI backend for integration and automation.

* **Explainable Results**
  Score breakdowns, reasoning, and evidence links.

---

## 🏗️ System Architecture

```
┌────────────────────┐
│ Frontend           │
│ (React / Streamlit)│
└─────────┬──────────┘
          │
          ▼
┌────────────────────┐
│ FastAPI Backend    │
│ (api.py)           │
└─────────┬──────────┘
          │
          ▼
┌────────────────────┐
│ Verifier Core      │
│ (verifier.py)      │
└─────────┬──────────┘
     ┌────┴────┐
     ▼         ▼         ▼
┌────────┐ ┌────────┐ ┌──────────┐
│Semantic│ │Source  │ │Clickbait │
│Similarity│Credibility│Detection│
└────────┘ └────────┘ └──────────┘
```

---

## 📁 Project Structure

```
fakenews/
├── api.py
├── app.py
├── verifier.py
├── analysis/
│   ├── semantic_similarity.py
│   ├── clickbait_detector.py
│   └── source_credibility.py
├── config/
│   └── decision_config.py
├── data_fetching/
│   ├── rss_fetcher.py
│   ├── newsapi_fetcher.py
│   └── google_search_fetcher.py
├── src/
│   ├── decision_engine.py
│   ├── decision_logic.py
│   └── result_formatter.py
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── App.tsx
│   │   └── types.ts
│   ├── package.json
│   └── vite.config.ts
├── tests/
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🚀 Quick Start

### Prerequisites

* Python **3.8+**
* Node.js **16+**
* API Keys:

  * NewsAPI
  * Google API + Custom Search Engine ID

---

### Installation

#### 1. Clone the repository

```bash
git clone https://github.com/AbhyudhPSS/SatyaAI
cd SatyaAI
```

#### 2. Set up Python environment

```bash
python -m venv venv

# Windows
.\venv\Scripts\Activate.ps1

# Linux / macOS
source venv/bin/activate

pip install -r requirements.txt
```

#### 3. Configure environment variables

```bash
cp .env.example .env
```

```env
NEWSAPI_KEY=your_key_here
GOOGLE_API_KEY=your_key_here
GOOGLE_CSE_ID=your_cse_id_here
```

#### 4. Set up React frontend (optional)

```bash
cd frontend
npm install
cd ..
```

---

## 🎯 Usage

### Option 1: Streamlit Frontend

```bash
streamlit run app.py
```

Access at **[http://localhost:8501](http://localhost:8501)**

---

### Option 2: React Frontend

**Backend**

```bash
python api.py
```

Runs on **[http://localhost:8000](http://localhost:8000)**

**Frontend**

```bash
cd frontend
npm run dev
```

Runs on **[http://localhost:3000](http://localhost:3000)**

---

### Option 3: Python API

```python
from verifier import verify_headline

result = verify_headline("Scientists discover new planet in habitable zone")
print(result)
```

---

### Option 4: REST API

```bash
curl -X POST http://localhost:8000/verify \
-H "Content-Type: application/json" \
-d '{"headline":"Your headline here"}'
```

API Docs: **[http://localhost:8000/docs](http://localhost:8000/docs)**

---

## 📊 Verification Process

1. Data collection from multiple sources
2. Semantic similarity using Sentence-BERT
3. Source credibility evaluation
4. Clickbait detection
5. Weighted score aggregation
6. Label classification
7. Explainable output generation

---

## ⚙️ Configuration

### Decision Weights

```env
DECISION_SEMANTIC_WEIGHT=0.45
DECISION_CREDIBILITY_WEIGHT=0.35
DECISION_CLICKBAIT_WEIGHT=0.20
```

### Thresholds

```env
DECISION_THRESHOLD_TRUE=0.75
DECISION_THRESHOLD_LIKELY_TRUE=0.60
DECISION_THRESHOLD_LIKELY_FALSE=0.40
```

---

## 🧪 Testing

```bash
python -m unittest discover tests
```

---

## 🛠️ Development

```bash
black .
flake8 .
mypy .
```

---

## 📡 API Endpoints

### POST `/verify`

```json
{
  "headline": "Your news headline here"
}
```

### GET `/health`

Health check endpoint.

### GET `/docs`

Swagger UI documentation.

---

## 🎨 Frontend Features

### Streamlit

* Dark UI
* Live scoring
* Evidence links
* Score visualization

### React

* TypeScript
* Tailwind CSS
* Modular components
* FastAPI integration

---

## 🔒 Security & Privacy

* API keys stored in `.env`
* No data persistence
* Input validation
* CORS enabled

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit changes
4. Push and open a Pull Request

---

## 🙏 Acknowledgments

* Sentence-BERT
* NewsAPI
* Google Custom Search API
* Open-source contributors

---

**Built to fight misinformation with clarity and evidence.** 🛡️📡
