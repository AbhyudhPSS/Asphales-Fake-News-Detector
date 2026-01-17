"""
Google Custom Search API fetcher module.

Fetches news articles using Google Custom Search API for wide coverage.
"""

import os
import requests
from typing import List, Dict, Optional
from urllib.parse import urlparse
from dotenv import load_dotenv

load_dotenv()

GOOGLE_SEARCH_BASE_URL = "https://www.googleapis.com/customsearch/v1"
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY', '')
GOOGLE_CSE_ID = os.getenv('GOOGLE_CSE_ID', '')


def fetch_google_search_articles(query: str, max_results: int = 10) -> List[Dict[str, str]]:
    """
    Fetch articles from Google Custom Search based on a query.
    
    Args:
        query: Search query (typically the headline)
        max_results: Maximum number of results to return (max 10 per request)
    
    Returns:
        List of dictionaries with keys:
        - 'headline': Article headline
        - 'link': Article URL
        - 'source': Source domain
    """
    if not GOOGLE_API_KEY or not GOOGLE_CSE_ID:
        # Return empty list if API keys are not configured
        print("Warning: GOOGLE_API_KEY or GOOGLE_CSE_ID not set. Skipping Google Search fetch.")
        return []
    
    articles = []
    
    try:
        # Google Custom Search returns max 10 results per request
        num_results = min(max_results, 10)
        
        params = {
            'key': GOOGLE_API_KEY,
            'cx': GOOGLE_CSE_ID,
            'q': query,
            'num': num_results
        }
        
        response = requests.get(GOOGLE_SEARCH_BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
        for item in data.get('items', []):
            headline = item.get('title', '')
            link = item.get('link', '')
            
            if not headline or not link:
                continue
            
            # Extract source domain
            parsed_url = urlparse(link)
            source = parsed_url.netloc or ''
            
            articles.append({
                'headline': headline,
                'link': link,
                'source': source
            })
        
        return articles
    
    except requests.exceptions.RequestException as e:
        print(f"Warning: Google Search request failed: {e}")
        return []
    except Exception as e:
        print(f"Warning: Google Search fetch error: {e}")
        return []


def fetch_headlines_for_verification(headline: str, max_results: int = 10) -> List[Dict[str, str]]:
    """
    Fetch relevant headlines from Google Custom Search for verification.
    
    Args:
        headline: The headline to verify
        max_results: Maximum number of results to return (max 10)
    
    Returns:
        List of dictionaries with 'headline', 'link', and 'source' keys
    """
    # Use the headline directly as query
    return fetch_google_search_articles(query=headline, max_results=max_results)
