"""
Configuration module for decision logic.

Defines weights, thresholds, and allows environment variable overrides.
"""

import os
from typing import Dict


# Default weights for the three verification signals
DEFAULT_SEMANTIC_SIMILARITY_WEIGHT = 0.45
DEFAULT_SOURCE_CREDIBILITY_WEIGHT = 0.35
DEFAULT_CLICKBAIT_WEIGHT = 0.20

# Default thresholds for label mapping
DEFAULT_THRESHOLDS = {
    "True": 0.75,
    "Likely True": 0.60,
    "Likely False": 0.40
}


def _load_float_from_env(env_var: str, default: float) -> float:
    """Load a float value from environment variable or return default."""
    value = os.getenv(env_var)
    if value is not None:
        try:
            return float(value)
        except ValueError:
            raise ValueError(f"Invalid value for {env_var}: {value}. Must be a float.")
    return default


def _validate_weights(semantic: float, credibility: float, clickbait: float) -> None:
    """Validate that weights sum to approximately 1.0."""
    total = semantic + credibility + clickbait
    if abs(total - 1.0) > 0.01:  # Allow small floating point errors
        raise ValueError(
            f"Weights must sum to 1.0, but sum to {total}. "
            f"Semantic: {semantic}, Credibility: {credibility}, Clickbait: {clickbait}"
        )


def _validate_thresholds(thresholds: Dict[str, float]) -> None:
    """Validate that thresholds are in valid range and properly ordered."""
    for label, threshold in thresholds.items():
        if not 0.0 <= threshold <= 1.0:
            raise ValueError(f"Threshold for {label} must be between 0.0 and 1.0, got {threshold}")
    
    # Check ordering: True >= Likely True >= Likely False
    if thresholds["True"] < thresholds["Likely True"]:
        raise ValueError("Threshold for 'True' must be >= threshold for 'Likely True'")
    if thresholds["Likely True"] < thresholds["Likely False"]:
        raise ValueError("Threshold for 'Likely True' must be >= threshold for 'Likely False'")


# Load weights from environment variables or use defaults
SEMANTIC_SIMILARITY_WEIGHT = _load_float_from_env(
    "DECISION_SEMANTIC_WEIGHT",
    DEFAULT_SEMANTIC_SIMILARITY_WEIGHT
)
SOURCE_CREDIBILITY_WEIGHT = _load_float_from_env(
    "DECISION_CREDIBILITY_WEIGHT",
    DEFAULT_SOURCE_CREDIBILITY_WEIGHT
)
CLICKBAIT_WEIGHT = _load_float_from_env(
    "DECISION_CLICKBAIT_WEIGHT",
    DEFAULT_CLICKBAIT_WEIGHT
)

# Validate weights
_validate_weights(SEMANTIC_SIMILARITY_WEIGHT, SOURCE_CREDIBILITY_WEIGHT, CLICKBAIT_WEIGHT)

# Load thresholds from environment variables or use defaults
THRESHOLDS = {
    "True": _load_float_from_env("DECISION_THRESHOLD_TRUE", DEFAULT_THRESHOLDS["True"]),
    "Likely True": _load_float_from_env("DECISION_THRESHOLD_LIKELY_TRUE", DEFAULT_THRESHOLDS["Likely True"]),
    "Likely False": _load_float_from_env("DECISION_THRESHOLD_LIKELY_FALSE", DEFAULT_THRESHOLDS["Likely False"])
}

# Validate thresholds
_validate_thresholds(THRESHOLDS)


def get_config() -> Dict:
    """
    Get the current configuration as a dictionary.
    
    Returns:
        Dictionary containing weights and thresholds
    """
    return {
        "weights": {
            "semantic_similarity": SEMANTIC_SIMILARITY_WEIGHT,
            "source_credibility": SOURCE_CREDIBILITY_WEIGHT,
            "clickbait": CLICKBAIT_WEIGHT
        },
        "thresholds": THRESHOLDS.copy()
    }

