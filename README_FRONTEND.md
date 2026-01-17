# SATYA AI - Complete Setup Guide

This project now has both a **Streamlit frontend** and a **React frontend** with FastAPI backend.

## Architecture

- **Backend API**: FastAPI (`api.py`) - REST API for verification
- **React Frontend**: Modern React/TypeScript app (`frontend/`)
- **Streamlit Frontend**: Python-based web app (`app.py`)

## Quick Start

### Option 1: React Frontend (Recommended - matches reference design)

1. **Start the Backend API:**
   ```bash
   # Windows
   .\run_backend.bat
   
   # Linux/Mac
   ./run_backend.sh
   
   # Or manually:
   .\venv\Scripts\python.exe api.py
   ```
   Backend will run on `http://localhost:8000`

2. **Start the React Frontend:**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```
   Frontend will run on `http://localhost:3000`

3. **Open your browser:**
   Navigate to `http://localhost:3000`

### Option 2: Streamlit Frontend (Simpler, no separate frontend needed)

```bash
.\venv\Scripts\python.exe -m streamlit run app.py
```

Or use the batch file:
```bash
.\run_app.bat
```

## Project Structure

```
fakenews/
├── api.py                 # FastAPI backend API
├── app.py                 # Streamlit frontend
├── verifier.py            # Core verification logic
├── frontend/              # React frontend
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── App.tsx       # Main app component
│   │   └── types.ts      # TypeScript types
│   ├── package.json
│   └── vite.config.ts
├── analysis/             # Analysis modules
├── data_fetching/        # Data source modules
├── src/                  # Decision logic
└── requirements.txt      # Python dependencies
```

## API Endpoints

### POST `/api/verify`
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

### GET `/api/health`
Health check endpoint.

## Development

### Backend Development
- API runs on FastAPI with auto-reload
- Check `http://localhost:8000/docs` for API documentation

### Frontend Development
- React app with Vite hot-reload
- TypeScript for type safety
- Tailwind CSS for styling

## Production Deployment

### Backend
```bash
uvicorn api:app --host 0.0.0.0 --port 8000
```

### Frontend
```bash
cd frontend
npm run build
# Serve the dist/ directory with a web server
```

## Environment Variables

Make sure your `.env` file has:
```
NEWSAPI_KEY=your_key
GOOGLE_API_KEY=your_key
GOOGLE_CSE_ID=your_cse_id
```

## Troubleshooting

1. **CORS errors**: Make sure backend is running before starting frontend
2. **API not found**: Check that backend is on port 8000
3. **Module not found**: Run `npm install` in the frontend directory
