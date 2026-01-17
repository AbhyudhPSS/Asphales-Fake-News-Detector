"""
Source credibility scoring module.

Maintains a curated list of trusted news sources and scores
headlines based on source reputation.
"""

from typing import List, Dict, Tuple


# Trusted news sources with reputation tiers (tier 1 = highest credibility)
TRUSTED_SOURCES = {
    # Tier 1: Highly reputable mainstream news organizations
    'tier_1': [
        'bbc.com', 'bbc.co.uk', 'reuters.com', 'ap.org', 'apnews.com',
        'nytimes.com', 'washingtonpost.com', 'theguardian.com', 'wsj.com',
        'ft.com', 'economist.com', 'bloomberg.com', 'cnn.com', 'npr.org',
        'pbs.org', 'abcnews.go.com', 'cbsnews.com', 'nbcnews.com',
        'news.sky.com', 'independent.co.uk', 'telegraph.co.uk'
    ],
    # Tier 2: Reputable but slightly less authoritative
    'tier_2': [
        'usatoday.com', 'time.com', 'newsweek.com', 'forbes.com',
        'theatlantic.com', 'politico.com', 'axios.com', 'vox.com',
        'cnbc.com', 'marketwatch.com', 'businessinsider.com',
        'latimes.com', 'chicagotribune.com', 'usnews.com'
    ],
    # Tier 3: Generally reliable but less established
    'tier_3': [
        'thehill.com', 'huffpost.com', 'dailymail.co.uk', 'mirror.co.uk',
        'nypost.com', 'nypost.com', 'news.com.au', 'smh.com.au'
    ]
}

# Source domain variations (without protocol)
DOMAIN_VARIANTS = {
    'bbc': ['bbc.com', 'bbc.co.uk', 'bbcnews.com'],
    'reuters': ['reuters.com', 'reuters.co.uk'],
    'ap': ['ap.org', 'apnews.com'],
    'nyt': ['nytimes.com', 'nytimes.net'],
    'wp': ['washingtonpost.com', 'washpost.com'],
    'guardian': ['theguardian.com', 'guardian.co.uk'],
}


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


def _check_source_tier(domain: str) -> int:
    """
    Check which tier a source domain belongs to.
    
    Args:
        domain: Normalized domain name
    
    Returns:
        Tier number (1, 2, or 3), or 0 if not in trusted sources
    """
    # Check direct matches
    for tier, sources in TRUSTED_SOURCES.items():
        if domain in sources:
            tier_num = int(tier.split('_')[1])
            return tier_num
    
    # Check domain variants
    domain_parts = domain.split('.')
    base_domain = '.'.join(domain_parts[-2:]) if len(domain_parts) >= 2 else domain
    
    for tier, sources in TRUSTED_SOURCES.items():
        if base_domain in sources:
            tier_num = int(tier.split('_')[1])
            return tier_num
    
    return 0


def calculate_source_credibility(article_sources: List[str]) -> Tuple[float, List[str]]:
    """
    Calculate source credibility score based on article sources.
    
    Args:
        article_sources: List of article URLs or domain names
    
    Returns:
        Tuple of (credibility_score, matching_sources):
        - credibility_score: Score from 0.0 to 1.0 based on source tiers
        - matching_sources: List of trusted sources found
    """
    if not article_sources:
        return 0.0, []
    
    tier_scores = []
    matching_sources = []
    
    for source in article_sources:
        domain = _normalize_domain(source)
        tier = _check_source_tier(domain)
        
        if tier > 0:
            matching_sources.append(domain)
            # Tier 1 = 1.0, Tier 2 = 0.7, Tier 3 = 0.4
            tier_score = {
                1: 1.0,
                2: 0.7,
                3: 0.4
            }[tier]
            tier_scores.append(tier_score)
    
    if not tier_scores:
        return 0.0, []
    
    # Calculate average score from all matching sources
    # But give bonus for multiple tier-1 sources
    avg_score = sum(tier_scores) / len(tier_scores)
    
    # Bonus for multiple high-quality sources
    tier_1_count = sum(1 for score in tier_scores if score == 1.0)
    if tier_1_count >= 3:
        avg_score = min(1.0, avg_score + 0.1)
    elif tier_1_count >= 2:
        avg_score = min(1.0, avg_score + 0.05)
    
    return min(1.0, avg_score), matching_sources


def get_credibility_score(article_sources: List[str]) -> float:
    """
    Get the source credibility score.
    
    This is a convenience function that returns just the score.
    
    Args:
        article_sources: List of article URLs or domain names
    
    Returns:
        Credibility score (0.0 to 1.0)
    """
    score, _ = calculate_source_credibility(article_sources)
    return score
