"""
NewsAPI fetcher module.

Fetches news articles using the NewsAPI service.
"""

import os
import requests
from typing import List, Dict, Optional
from urllib.parse import urlparse
from dotenv import load_dotenv

load_dotenv()

NEWSAPI_BASE_URL = "https://newsapi.org/v2/everything"
NEWSAPI_KEY = os.getenv('NEWSAPI_KEY', '')


def fetch_newsapi_articles(query: str, max_results: int = 20) -> List[Dict[str, str]]:
    """
    Fetch articles from NewsAPI based on a query.
    
    Args:
        query: Search query (typically the headline)
        max_results: Maximum number of results to return
    
    Returns:
        List of dictionaries with keys:
        - 'headline': Article headline
        - 'link': Article URL
        - 'source': Source domain
    """
    if not NEWSAPI_KEY:
        # Return empty list if API key is not configured
        print("Warning: NEWSAPI_KEY not set. Skipping NewsAPI fetch.")
        return []
    
    articles = []
    
    try:
        params = {
            'q': query,
            'apiKey': NEWSAPI_KEY,
            'language': 'en',
            'sortBy': 'relevancy',
            'pageSize': min(max_results, 100)  # NewsAPI max is 100
        }
        
        response = requests.get(NEWSAPI_BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
        if data.get('status') == 'ok':
            for article in data.get('articles', []):
                headline = article.get('title', '')
                link = article.get('url', '')
                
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
        
        return articles[:max_results]
    
    except requests.exceptions.RequestException as e:
        print(f"Warning: NewsAPI request failed: {e}")
        return []
    except Exception as e:
        print(f"Warning: NewsAPI fetch error: {e}")
        return []


def fetch_headlines_for_verification(headline: str, max_results: int = 20) -> List[Dict[str, str]]:
    """
    Fetch relevant headlines from NewsAPI for verification.
    
    Args:
        headline: The headline to verify
        max_results: Maximum number of results to return
    
    Returns:
        List of dictionaries with 'headline', 'link', and 'source' keys
    """
    # Use the headline directly as query
    # NewsAPI will handle keyword extraction and matching
    return fetch_newsapi_articles(query=headline, max_results=max_results)
