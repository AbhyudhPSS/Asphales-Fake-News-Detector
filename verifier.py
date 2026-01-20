"""
Main entry point for the fake news verification system.

This module orchestrates the three verification checks and combines their results
to produce a final verification label with explanation and supporting evidence.
"""

from typing import Dict, Optional, List, Set
import re
from src.decision_logic import verify_headline as _verify_headline
from data_fetching.rss_fetcher import fetch_headlines_for_verification as fetch_rss
from data_fetching.newsapi_fetcher import fetch_headlines_for_verification as fetch_newsapi
from data_fetching.google_search_fetcher import fetch_headlines_for_verification as fetch_google
from analysis.semantic_similarity import calculate_semantic_similarity
from analysis.source_credibility import get_credibility_score
from analysis.clickbait_detector import get_clickbait_score


def _extract_key_entities(text: str) -> Set[str]:
    """
    Extract key entities and important words from a headline.
    Filters out common stop words and focuses on nouns, proper nouns, and key verbs.
    """
    if not text:
        return set()
    
    # Convert to lowercase for comparison
    text_lower = text.lower()
    
    # Words to exclude (common stop words and articles)
    stop_words = {
        'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
        'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'be',
        'been', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would',
        'could', 'should', 'may', 'might', 'can', 'this', 'that', 'these', 'those'
    }
    
    # Extract words (alphanumeric sequences)
    words = re.findall(r'\b[a-zA-Z]+\b', text_lower)
    
    # Filter out stop words and short words (less than 3 chars unless they're important)
    key_words = {w for w in words if len(w) >= 3 and w not in stop_words}
    
    # Also include important short words that might be key entities
    important_short = {'ai', 'us', 'uk', 'eu', 'tv', 'id', 'ceo', 'cfo', 'cto'}
    short_words = {w for w in words if w in important_short}
    
    return key_words | short_words


def _has_relative_indicators(text: str) -> bool:
    """
    Check if text mentions relatives or family members, which might indicate
    a different subject than the main headline.
    """
    relative_keywords = [
        'grandfather', 'grandmother', 'grandpa', 'grandma', 'grandparent',
        'father', 'mother', 'dad', 'mom', 'parent', 'parents',
        'son', 'daughter', 'brother', 'sister', 'sibling',
        'uncle', 'aunt', 'cousin', 'nephew', 'niece',
        'wife', 'husband', 'spouse', 'partner',
        'family', 'relative', 'ancestor', 'descendant'
    ]
    
    text_lower = text.lower()
    return any(keyword in text_lower for keyword in relative_keywords)


def _filter_matching_articles(
    headline: str,
    article_headlines: List[str],
    article_links: List[str],
    article_sources: List[str],
    semantic_scores: List[float],
    matching_indices: List[int],
    min_similarity: float = 0.75
) -> tuple[List[str], List[str], float]:
    """
    Filter articles to only include those that:
    1. Meet the semantic similarity threshold
    2. Share key entities with the headline
    3. Don't mention relatives/family (unless headline also does)
    
    Returns:
        Tuple of (filtered_links, filtered_sources, max_semantic_score)
    """
    if not matching_indices:
        return [], [], 0.0
    
    headline_entities = _extract_key_entities(headline)
    headline_has_relatives = _has_relative_indicators(headline)
    
    filtered_links = []
    filtered_sources = []
    max_score = 0.0
    
    for idx in matching_indices:
        if idx >= len(article_headlines):
            continue
        
        article_headline = article_headlines[idx]
        semantic_score = semantic_scores[idx] if idx < len(semantic_scores) else 0.0
        
        # Must meet minimum similarity threshold
        if semantic_score < min_similarity:
            continue
        
        # Check for relative indicators - if headline doesn't mention relatives,
        # exclude articles that do (they're likely about different people)
        if not headline_has_relatives and _has_relative_indicators(article_headline):
            print(f"Filtering out article about relative: {article_headline[:60]}...")
            continue
        
        # Extract entities from article headline
        article_entities = _extract_key_entities(article_headline)
        
        # Calculate entity overlap - need at least 30% overlap or at least 2 key entities match
        if headline_entities:
            overlap = len(headline_entities & article_entities)
            overlap_ratio = overlap / len(headline_entities)
            
            # Require meaningful entity overlap
            if overlap < 2 and overlap_ratio < 0.3:
                print(f"Filtering out article with low entity overlap ({overlap}/{len(headline_entities)}): {article_headline[:60]}...")
                continue
        
        # Article passed all filters
        filtered_links.append(article_links[idx])
        filtered_sources.append(article_sources[idx])
        max_score = max(max_score, semantic_score)
    
    return filtered_links, filtered_sources, max_score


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
    google_articles = fetch_google(headline, max_results=30)
    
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
    # Use a lower initial threshold to get all potential matches, then filter strictly
    semantic_score, matching_headlines, matching_indices, all_similarities = calculate_semantic_similarity(
        headline,
        article_headlines,
        min_similarity=0.5  # Lower threshold initially, will filter more strictly below
    )
    
    # Apply strict filtering: high similarity + entity matching + no relative confusion
    filtered_links, filtered_sources, max_semantic_score = _filter_matching_articles(
        headline,
        article_headlines,
        article_links,
        article_sources,
        all_similarities,
        matching_indices,
        min_similarity=0.75  # Strict threshold: 75% similarity required
    )
    
    # Update semantic score to the maximum from filtered articles
    semantic_score = max_semantic_score
    
    # If no matching articles after strict filtering, set credibility to 0 and links empty
    if not filtered_links:
        print(f"No articles passed strict filtering (semantic similarity >= 0.75 and entity matching).")
        print(f"Best semantic score found: {max(all_similarities) if all_similarities else 0.0:.3f}")
        credibility_score = 0.0
        selected_links = []
    else:
        print(f"Found {len(filtered_links)} articles passing strict filtering (semantic >= 0.75, entity match)")
        print("Calculating source credibility...")
        credibility_score = get_credibility_score(filtered_sources)
        # Select up to 3 matching links
        selected_links = filtered_links[:3]
    
    print("Detecting clickbait...")
    clickbait_score = get_clickbait_score(headline)
    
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

