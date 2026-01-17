"""
Decision engine module.

Implements weighted score calculation, label mapping, and explanation generation.
"""

from typing import Dict
from config.decision_config import (
    SEMANTIC_SIMILARITY_WEIGHT,
    SOURCE_CREDIBILITY_WEIGHT,
    CLICKBAIT_WEIGHT,
    THRESHOLDS
)


VerificationScores = Dict[str, float]


def _validate_score_range(score: float, name: str) -> None:
    """Validate that a score is in the range [0.0, 1.0]."""
    if not 0.0 <= score <= 1.0:
        raise ValueError(f"{name} score must be between 0.0 and 1.0, got {score}")


def calculate_weighted_score(scores: VerificationScores, config: Dict = None) -> float:
    """
    Calculate the weighted combination of verification scores.
    
    Formula: (0.45 * semantic) + (0.35 * credibility) + (0.20 * (1 - clickbait))
    
    Args:
        scores: Dictionary with keys 'semantic_similarity', 'source_credibility', 'clickbait'
        config: Optional configuration dict with weights. If None, uses module defaults.
    
    Returns:
        Final weighted score (0.0 to 1.0), rounded to 2 decimal places
    
    Raises:
        ValueError: If scores are out of range or missing required keys
    """
    # Use provided config or module defaults
    if config is None:
        semantic_weight = SEMANTIC_SIMILARITY_WEIGHT
        credibility_weight = SOURCE_CREDIBILITY_WEIGHT
        clickbait_weight = CLICKBAIT_WEIGHT
    else:
        weights = config.get("weights", {})
        semantic_weight = weights.get("semantic_similarity", SEMANTIC_SIMILARITY_WEIGHT)
        credibility_weight = weights.get("source_credibility", SOURCE_CREDIBILITY_WEIGHT)
        clickbait_weight = weights.get("clickbait", CLICKBAIT_WEIGHT)
    
    # Extract and validate scores
    semantic_score = scores.get("semantic_similarity")
    credibility_score = scores.get("source_credibility")
    clickbait_score = scores.get("clickbait")
    
    if semantic_score is None:
        raise ValueError("Missing required score: 'semantic_similarity'")
    if credibility_score is None:
        raise ValueError("Missing required score: 'source_credibility'")
    if clickbait_score is None:
        raise ValueError("Missing required score: 'clickbait'")
    
    _validate_score_range(semantic_score, "Semantic similarity")
    _validate_score_range(credibility_score, "Source credibility")
    _validate_score_range(clickbait_score, "Clickbait")
    
    # Calculate weighted score with clickbait inversion
    clickbait_inverted = 1.0 - clickbait_score
    final_score = (
        semantic_weight * semantic_score +
        credibility_weight * credibility_score +
        clickbait_weight * clickbait_inverted
    )
    
    # Round to 2 decimal places
    return round(final_score, 2)


def map_to_label(final_score: float, thresholds: Dict[str, float] = None) -> str:
    """
    Map a final weighted score to a label using thresholds.
    
    Thresholds:
    - final_score >= 0.75 → "True"
    - 0.60 <= final_score < 0.75 → "Likely True"
    - 0.40 <= final_score < 0.60 → "Likely False"
    - final_score < 0.40 → "False"
    
    Args:
        final_score: The calculated weighted score (0.0 to 1.0)
        thresholds: Optional thresholds dict. If None, uses module defaults.
    
    Returns:
        Label string: "True", "Likely True", "Likely False", or "False"
    
    Raises:
        ValueError: If final_score is out of range
    """
    if not 0.0 <= final_score <= 1.0:
        raise ValueError(f"Final score must be between 0.0 and 1.0, got {final_score}")
    
    # Use provided thresholds or module defaults
    if thresholds is None:
        thresholds = THRESHOLDS
    
    threshold_true = thresholds["True"]
    threshold_likely_true = thresholds["Likely True"]
    threshold_likely_false = thresholds["Likely False"]
    
    # Map score to label (exactly at threshold goes to higher label)
    if final_score >= threshold_true:
        return "True"
    elif final_score >= threshold_likely_true:
        return "Likely True"
    elif final_score >= threshold_likely_false:
        return "Likely False"
    else:
        return "False"


def generate_explanation(
    scores: VerificationScores,
    final_score: float,
    label: str
) -> str:
    """
    Generate a one-line human-readable explanation for the decision.
    
    The explanation identifies the primary reason based on dominant signals.
    
    Args:
        scores: Dictionary with verification scores
        final_score: The final weighted score
        label: The assigned label
    
    Returns:
        One-line explanation string
    """
    semantic = scores.get("semantic_similarity", 0.0)
    credibility = scores.get("source_credibility", 0.0)
    clickbait = scores.get("clickbait", 0.0)
    
    # Decision tree for explanation generation
    # 1. High semantic + high credibility
    if semantic >= 0.7 and credibility >= 0.6:
        return "Multiple trusted sources reported the same event with high semantic similarity."
    
    # 2. High clickbait + low credibility
    if clickbait >= 0.6 and credibility < 0.4:
        return "The headline uses exaggerated language and lacks confirmation from credible outlets."
    
    # 3. Medium semantic + low credibility
    if semantic >= 0.5 and credibility < 0.5:
        return "Partial semantic overlap exists, but the story is reported by few reliable sources."
    
    # 4. High clickbait
    if clickbait >= 0.5:
        return "The headline contains sensational language that reduces its credibility."
    
    # 5. Very low credibility
    if credibility < 0.3:
        return "No strong confirmation from trusted sources was found."
    
    # 6. Default case
    return "Mixed signals indicate uncertain verification status."

