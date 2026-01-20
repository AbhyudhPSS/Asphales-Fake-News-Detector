"""
Google Custom Search API fetcher module.

Fetches news articles using Google Custom Search API for wide coverage.
"""

import os
import requests
from typing import List, Dict, Optional, Set
from urllib.parse import urlparse
from dotenv import load_dotenv
from analysis.source_credibility import TRUSTED_SOURCES

load_dotenv()

GOOGLE_SEARCH_BASE_URL = "https://www.googleapis.com/customsearch/v1"
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY', '')
GOOGLE_CSE_ID = os.getenv('GOOGLE_CSE_ID', '')

# Social media domains to exclude
SOCIAL_MEDIA_DOMAINS: Set[str] = {
    'facebook.com', 'fb.com', 'twitter.com', 'x.com', 'instagram.com',
    'linkedin.com', 'reddit.com', 'tiktok.com', 'youtube.com', 'youtu.be',
    'snapchat.com', 'pinterest.com', 'tumblr.com', 'medium.com',
    'quora.com', 'discord.com', 'telegram.org', 'whatsapp.com',
    'weibo.com', 'vk.com', 'myspace.com', 'flickr.com'
}

# Build a set of all trusted news domains
TRUSTED_NEWS_DOMAINS: Set[str] = set()
for tier_sources in TRUSTED_SOURCES.values():
    TRUSTED_NEWS_DOMAINS.update(tier_sources)


def _normalize_domain(url: str) -> str:
    """Normalize a URL to extract the domain."""
    if not url:
        return ""
    
    # Remove protocol
    url = url.replace('http://', '').replace('https://', '')
    
    # Remove www.
    if url.startswith('www.'):
        url = url[4:]
    
    # Extract domain (before first /)
    domain = url.split('/')[0]
    
    return domain.lower()


def _is_trusted_news_source(domain: str) -> bool:
    """
    Check if a domain is a trusted news source.
    
    Args:
        domain: Domain name to check
    
    Returns:
        True if domain is a trusted news source, False otherwise
    """
    normalized = _normalize_domain(domain)
    
    # Check if it's in trusted news domains
    if normalized in TRUSTED_NEWS_DOMAINS:
        return True
    
    # Check domain variants (e.g., bbc.co.uk matches bbc.com)
    domain_parts = normalized.split('.')
    if len(domain_parts) >= 2:
        base_domain = '.'.join(domain_parts[-2:])
        if base_domain in TRUSTED_NEWS_DOMAINS:
            return True
    
    return False


def _is_social_media(domain: str) -> bool:
    """
    Check if a domain is a social media platform.
    
    Args:
        domain: Domain name to check
    
    Returns:
        True if domain is social media, False otherwise
    """
    normalized = _normalize_domain(domain)
    
    # Direct match
    if normalized in SOCIAL_MEDIA_DOMAINS:
        return True
    
    # Check if domain contains social media domain (e.g., m.facebook.com)
    for social_domain in SOCIAL_MEDIA_DOMAINS:
        if social_domain in normalized or normalized.endswith('.' + social_domain):
            return True
    
    return False


def fetch_google_search_articles(query: str, max_results: int = 30) -> List[Dict[str, str]]:
    """
    Fetch articles from Google Custom Search based on a query.
    Filters to only include trusted news sources and excludes social media.
    Uses pagination to fetch more than 10 results.
    
    Args:
        query: Search query (typically the headline)
        max_results: Maximum number of results to return (default 30, can fetch more via pagination)
    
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
    start_index = 1
    results_per_page = 10  # Google CSE max per request
    
    try:
        # Fetch multiple pages to get more results
        while len(articles) < max_results:
            # Calculate how many results we need from this page
            remaining = max_results - len(articles)
            num_results = min(results_per_page, remaining)
            
            params = {
                'key': GOOGLE_API_KEY,
                'cx': GOOGLE_CSE_ID,
                'q': query,
                'num': num_results,
                'start': start_index
            }
            
            response = requests.get(GOOGLE_SEARCH_BASE_URL, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            items = data.get('items', [])
            
            # If no items returned, we've reached the end
            if not items:
                break
            
            # Filter items to only include trusted news sources and exclude social media
            for item in items:
                headline = item.get('title', '')
                link = item.get('link', '')
                
                if not headline or not link:
                    continue
                
                # Extract source domain
                parsed_url = urlparse(link)
                source = parsed_url.netloc or ''
                normalized_domain = _normalize_domain(source)
                
                # Skip social media platforms
                if _is_social_media(normalized_domain):
                    continue
                
                # Only include trusted news sources
                if not _is_trusted_news_source(normalized_domain):
                    continue
                
                articles.append({
                    'headline': headline,
                    'link': link,
                    'source': source
                })
                
                # Stop if we've reached max_results
                if len(articles) >= max_results:
                    break
            
            # Move to next page
            start_index += results_per_page
            
            # Google CSE typically returns max 100 results total, so stop if we've gone too far
            if start_index > 100:
                break
            
            # If we got fewer results than requested, we've likely reached the end
            if len(items) < num_results:
                break
        
        print(f"Google Search: Found {len(articles)} trusted news articles (filtered from social media)")
        return articles
    
    except requests.exceptions.RequestException as e:
        print(f"Warning: Google Search request failed: {e}")
        return []
    except Exception as e:
        print(f"Warning: Google Search fetch error: {e}")
        return []


def fetch_headlines_for_verification(headline: str, max_results: int = 30) -> List[Dict[str, str]]:
    """
    Fetch relevant headlines from Google Custom Search for verification.
    Only returns results from trusted news sources, excluding social media.
    
    Args:
        headline: The headline to verify
        max_results: Maximum number of results to return (default 30, uses pagination)
    
    Returns:
        List of dictionaries with 'headline', 'link', and 'source' keys
    """
    # Use the headline directly as query
    return fetch_google_search_articles(query=headline, max_results=max_results)
