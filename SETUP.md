# Setup Instructions

## Virtual Environment Activation

### Windows (PowerShell)
```powershell
# Activate virtual environment
.\venv\Scripts\Activate.ps1

# To deactivate
deactivate
```

### Windows (Command Prompt)
```cmd
# Activate virtual environment
venv\Scripts\activate.bat

# To deactivate
deactivate
```

### Linux/macOS
```bash
# Activate virtual environment
source venv/bin/activate

# To deactivate
deactivate
```

## Installation Steps

1. **Activate the virtual environment** (see commands above)

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**
   - Create a `.env` file in the project root
   - Add your API keys:
     ```
     NEWSAPI_KEY=your_key_here
     GOOGLE_API_KEY=your_key_here
     GOOGLE_CSE_ID=your_cse_id_here
     ```

4. **Verify installation:**
   ```bash
   python -m unittest tests.test_decision_logic -v
   ```

## Project Structure

```
fakenews/
├── analysis/              # Verification analysis modules
│   ├── semantic_similarity.py
│   ├── clickbait_detector.py
│   └── source_credibility.py
├── config/               # Configuration modules
│   └── decision_config.py
├── data_fetching/        # Data source modules
│   ├── rss_fetcher.py
│   ├── newsapi_fetcher.py
│   └── google_search_fetcher.py
├── src/                  # Decision logic modules
│   ├── decision_engine.py
│   ├── decision_logic.py
│   └── result_formatter.py
├── tests/                # Unit tests
├── utils/                # Utility functions
├── verifier.py           # Main entry point
└── requirements.txt      # Python dependencies
```

