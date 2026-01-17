"""
Clickbait detection module.

Detects sensational or exaggerated language in headlines using
pattern matching and keyword analysis.
"""

import re
from typing import List, Tuple


# Clickbait patterns and keywords
CLICKBAIT_PATTERNS = [
    r'\b(you won\'t believe|you\'ll never guess|this will shock you|shocking|unbelievable)\b',
    r'\b(number \d+ will|number [\d]+ will|top \d+|this \d+ things?)\b',
    r'\b(viral|breaking now|just in|urgent|alert|warning)\b',
    r'!{2,}',  # Multiple exclamation marks
    r'\b(must read|must see|must watch|can\'t miss)\b',
    r'\b(doctors hate|experts are furious|they don\'t want you to know)\b',
    r'\b(this one trick|this simple trick|one weird trick)\b',
    r'\b(click here|read more|find out|watch this)\b',
    r'\b(before and after|then vs now|you\'ll be amazed)\b',
]

CLICKBAIT_KEYWORDS = [
    'viral', 'breaking', 'shocking', 'unbelievable', 'amazing', 'incredible',
    'outrageous', 'scandalous', 'explosive', 'devastating', 'terrifying',
    'miraculous', 'mind-blowing', 'life-changing', 'game-changing',
    'jaw-dropping', 'heartbreaking', 'stunning', 'sensational'
]

# Headline characteristics that suggest clickbait
EXCESSIVE_CAPS_THRESHOLD = 0.5  # More than 50% capital letters
EXCLAMATION_THRESHOLD = 2  # More than 2 exclamation marks


def detect_clickbait(headline: str) -> Tuple[float, List[str]]:
    """
    Detect clickbait patterns in a headline.
    
    Args:
        headline: The headline to analyze
    
    Returns:
        Tuple of (clickbait_score, detected_patterns):
        - clickbait_score: Score from 0.0 (not clickbait) to 1.0 (very clickbait)
        - detected_patterns: List of detected clickbait patterns/keywords
    """
    if not headline or not headline.strip():
        return 0.0, []
    
    headline_lower = headline.lower()
    detected_patterns = []
    score_components = []
    
    # Check for pattern matches
    for pattern in CLICKBAIT_PATTERNS:
        matches = re.findall(pattern, headline_lower, re.IGNORECASE)
        if matches:
            detected_patterns.append(f"Pattern: {pattern}")
            score_components.append(0.4)  # Pattern match adds 0.4 to score
    
    # Check for keyword matches
    keyword_matches = []
    for keyword in CLICKBAIT_KEYWORDS:
        if keyword in headline_lower:
            keyword_matches.append(keyword)
    
    if keyword_matches:
        detected_patterns.append(f"Keywords: {', '.join(keyword_matches)}")
        # Each keyword adds 0.15, capped at 0.6
        keyword_score = min(0.6, len(keyword_matches) * 0.15)
        score_components.append(keyword_score)
    
    # Check for excessive capitalization
    if len(headline) > 0:
        caps_ratio = sum(1 for c in headline if c.isupper()) / len(headline)
        if caps_ratio > EXCESSIVE_CAPS_THRESHOLD:
            detected_patterns.append("Excessive capitalization")
            score_components.append(0.3)
    
    # Check for multiple exclamation marks
    exclamation_count = headline.count('!')
    if exclamation_count > EXCLAMATION_THRESHOLD:
        detected_patterns.append(f"Multiple exclamations ({exclamation_count})")
        score_components.append(0.25)
    
    # Check for question marks (can indicate clickbait)
    if headline.count('?') > 1:
        detected_patterns.append("Multiple question marks")
        score_components.append(0.2)
    
    # Calculate final score
    # Sum components and cap at 1.0
    final_score = min(1.0, sum(score_components))
    
    # If no patterns detected, score is 0.0
    if not detected_patterns:
        final_score = 0.0
    
    return final_score, detected_patterns


def get_clickbait_score(headline: str) -> float:
    """
    Get the clickbait score for a headline.
    
    This is a convenience function that returns just the score.
    
    Args:
        headline: The headline to analyze
    
    Returns:
        Clickbait score (0.0 to 1.0)
    """
    score, _ = detect_clickbait(headline)
    return score
