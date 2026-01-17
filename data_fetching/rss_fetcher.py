"""
RSS feed fetcher module.

Fetches headlines and articles from trusted news organization RSS feeds.
"""

import feedparser
from typing import List, Dict, Optional
from urllib.parse import urlparse


# List of trusted RSS feed URLs
RSS_FEEDS = [
    'http://feeds.bbci.co.uk/news/rss.xml',  # BBC News
    'https://feeds.reuters.com/reuters/topNews',  # Reuters Top News
    'https://feeds.reuters.com/reuters/USMostRead',  # Reuters US Most Read
    'http://feeds.washingtonpost.com/rss/world',  # Washington Post World
    'https://www.theguardian.com/world/rss',  # Guardian World
    'https://rss.nytimes.com/services/xml/rss/nyt/World.xml',  # NY Times World
    'https://feeds.npr.org/1001/rss.xml',  # NPR News
]


def fetch_rss_headlines(query: Optional[str] = None, max_results: int = 20) -> List[Dict[str, str]]:
    """
    Fetch headlines from RSS feeds.
    
    Args:
        query: Optional search query to filter headlines (searches in title)
        max_results: Maximum number of results to return
    
    Returns:
        List of dictionaries with keys:
        - 'headline': Article headline
        - 'link': Article URL
        - 'source': Source domain
    """
    all_articles = []
    
    for feed_url in RSS_FEEDS:
        try:
            feed = feedparser.parse(feed_url)
            
            for entry in feed.entries[:max_results]:
                headline = entry.get('title', '')
                link = entry.get('link', '')
                
                if not headline or not link:
                    continue
                
                # Filter by query if provided
                if query:
                    query_lower = query.lower()
                    headline_lower = headline.lower()
                    # Simple keyword matching - check if query words appear in headline
                    query_words = query_lower.split()
                    if not any(word in headline_lower for word in query_words if len(word) > 3):
                        continue
                
                # Extract source domain
                parsed_url = urlparse(link)
                source = parsed_url.netloc or ''
                
                all_articles.append({
                    'headline': headline,
                    'link': link,
                    'source': source
                })
        
        except Exception as e:
            # Silently continue if a feed fails
            print(f"Warning: Failed to fetch RSS feed {feed_url}: {e}")
            continue
    
    # Remove duplicates based on headline similarity
    seen_headlines = set()
    unique_articles = []
    for article in all_articles:
        headline_lower = article['headline'].lower().strip()
        if headline_lower not in seen_headlines:
            seen_headlines.add(headline_lower)
            unique_articles.append(article)
    
    return unique_articles[:max_results]


def fetch_headlines_for_verification(headline: str, max_results: int = 20) -> List[Dict[str, str]]:
    """
    Fetch relevant headlines from RSS feeds for verification.
    
    This function extracts keywords from the input headline and searches RSS feeds.
    
    Args:
        headline: The headline to verify
        max_results: Maximum number of results to return
    
    Returns:
        List of dictionaries with 'headline', 'link', and 'source' keys
    """
    # Extract significant words from headline (words > 4 characters)
    words = headline.split()
    significant_words = [w.lower() for w in words if len(w) > 4]
    
    # Use first few significant words as query
    query = ' '.join(significant_words[:3]) if significant_words else None
    
    return fetch_rss_headlines(query=query, max_results=max_results)
