"""
Main entry point for the fake news verification system.

This module orchestrates the three verification checks and combines their results
to produce a final verification label with explanation and supporting evidence.
"""

from typing import Dict, Optional, List
from src.decision_logic import verify_headline as _verify_headline
from data_fetching.rss_fetcher import fetch_headlines_for_verification as fetch_rss
from data_fetching.newsapi_fetcher import fetch_headlines_for_verification as fetch_newsapi
from data_fetching.google_search_fetcher import fetch_headlines_for_verification as fetch_google
from analysis.semantic_similarity import get_semantic_score
from analysis.source_credibility import get_credibility_score
from analysis.clickbait_detector import get_clickbait_score


def verify_headline(headline: str) -> Dict:
    """
    Verify a news headline and return a verification result.
    
    This is the main public API for the verification system. It:
    1. Fetches data from RSS feeds, NewsAPI, and Google Custom Search
    2. Runs three verification checks:
       - Semantic similarity analysis
       - Source credibility scoring
       - Clickbait detection
    3. Combines results using weighted decision logic
    4. Returns structured output with label, explanation, and article links
    
    Args:
        headline: The news headline to verify
    
    Returns:
        Dictionary containing:
        - label: "True" | "Likely True" | "Likely False" | "False"
        - score: Final weighted score (0.0 to 1.0)
        - explanation: One-line explanation
        - article_links: List of up to 3 article URLs (only for True/Likely True)
        - breakdown: Detailed score breakdown
    
    Example:
        >>> result = verify_headline("Breaking: Major event happened today")
        >>> print(result['label'])
        'Likely True'
    """
    if not headline or not headline.strip():
        return _verify_headline(
            semantic_score=0.0,
            credibility_score=0.0,
            clickbait_score=1.0,
            article_links=[]
        )
    
    # Step 1: Fetch articles from multiple sources
    print("Fetching articles from RSS feeds...")
    rss_articles = fetch_rss(headline, max_results=20)
    
    print("Fetching articles from NewsAPI...")
    newsapi_articles = fetch_newsapi(headline, max_results=20)
    
    print("Fetching articles from Google Search...")
    google_articles = fetch_google(headline, max_results=10)
    
    # Combine all articles and remove duplicates
    all_articles = []
    seen_links = set()
    
    for article_list in [rss_articles, newsapi_articles, google_articles]:
        for article in article_list:
            link = article.get('link', '')
            if link and link not in seen_links:
                seen_links.add(link)
                all_articles.append(article)
    
    print(f"Found {len(all_articles)} unique articles")
    
    # Extract headlines and links for analysis
    article_headlines = [article.get('headline', '') for article in all_articles]
    article_links = [article.get('link', '') for article in all_articles]
    article_sources = [article.get('source', '') or article.get('link', '') for article in all_articles]
    
    # Step 2: Run verification checks
    print("Calculating semantic similarity...")
    semantic_score = get_semantic_score(headline, article_headlines)
    
    print("Calculating source credibility...")
    credibility_score = get_credibility_score(article_sources)
    
    print("Detecting clickbait...")
    clickbait_score = get_clickbait_score(headline)
    
    # Step 3: Select best article links (top 3 based on source credibility)
    # For simplicity, just take first 3 unique links
    selected_links = article_links[:3]
    
    # Step 4: Combine results using decision logic
    return _verify_headline(
        semantic_score=semantic_score,
        credibility_score=credibility_score,
        clickbait_score=clickbait_score,
        article_links=selected_links
    )


if __name__ == "__main__":
    # Example usage
    headline = input("Enter a headline to verify: ")
    result = verify_headline(headline)
    
    print(f"\nVerification Result:")
    print(f"Label: {result['label']}")
    print(f"Score: {result['score']:.2f}")
    print(f"Explanation: {result['explanation']}")
    if result['article_links']:
        print(f"Article Links:")
        for link in result['article_links']:
            print(f"  - {link}")

