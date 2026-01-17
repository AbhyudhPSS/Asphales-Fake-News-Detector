"""
Main decision logic interface.

Public API that orchestrates the decision process for headline verification.
"""

from typing import List, Optional, Dict
from src.decision_engine import (
    calculate_weighted_score,
    map_to_label,
    generate_explanation,
    VerificationScores
)
from src.result_formatter import format_result, VerificationResult
from config.decision_config import get_config


def verify_headline(
    semantic_score: float,
    credibility_score: float,
    clickbait_score: float,
    article_links: Optional[List[str]] = None
) -> VerificationResult:
    """
    Main entry point for decision logic.
    
    Takes three verification scores and produces a final label with explanation
    and supporting article links.
    
    Args:
        semantic_score: Semantic similarity score (0.0-1.0)
        credibility_score: Source credibility score (0.0-1.0)
        clickbait_score: Clickbait detection score (0.0-1.0)
        article_links: Optional list of matching article URLs
    
    Returns:
        VerificationResult dictionary with:
        - label: "True" | "Likely True" | "Likely False" | "False"
        - score: Final weighted score (0.0 to 1.0)
        - explanation: One-line explanation
        - article_links: List of up to 3 article URLs (only for True/Likely True)
        - breakdown: Detailed score breakdown (optional)
    
    Raises:
        ValueError: If any score is out of range [0.0, 1.0]
    """
    # Load configuration
    config = get_config()
    
    # Prepare scores dictionary
    scores: VerificationScores = {
        "semantic_similarity": semantic_score,
        "source_credibility": credibility_score,
        "clickbait": clickbait_score
    }
    
    # Calculate weighted score
    final_score = calculate_weighted_score(scores, config)
    
    # Map to label
    label = map_to_label(final_score, config["thresholds"])
    
    # Generate explanation
    explanation = generate_explanation(scores, final_score, label)
    
    # Prepare breakdown for detailed output
    breakdown = {
        "semantic_similarity": semantic_score,
        "source_credibility": credibility_score,
        "clickbait": clickbait_score,
        "clickbait_inverted": 1.0 - clickbait_score
    }
    
    # Format and return result
    return format_result(
        label=label,
        score=final_score,
        explanation=explanation,
        article_links=article_links,
        breakdown=breakdown
    )

