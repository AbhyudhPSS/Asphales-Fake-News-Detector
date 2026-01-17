"""
Semantic similarity analysis module.

Uses Sentence-BERT to calculate semantic similarity between headlines
and articles from trusted sources.
"""

from typing import List, Tuple, Optional
from sentence_transformers import SentenceTransformer
import numpy as np


# Load model lazily (cached after first load)
_model: Optional[SentenceTransformer] = None


def _get_model() -> SentenceTransformer:
    """Get or load the Sentence-BERT model."""
    global _model
    if _model is None:
        # Using a lightweight model for better performance
        _model = SentenceTransformer('all-MiniLM-L6-v2')
    return _model


def calculate_semantic_similarity(
    headline: str,
    article_headlines: List[str],
    min_similarity: float = 0.3
) -> Tuple[float, List[str]]:
    """
    Calculate semantic similarity between a headline and a list of article headlines.
    
    Args:
        headline: The headline to verify
        article_headlines: List of article headlines from trusted sources
        min_similarity: Minimum similarity threshold to consider (default: 0.3)
    
    Returns:
        Tuple of (max_similarity_score, matching_headlines):
        - max_similarity_score: The highest similarity score found (0.0 to 1.0)
        - matching_headlines: List of headlines with similarity >= min_similarity
    """
    if not article_headlines:
        return 0.0, []
    
    try:
        model = _get_model()
        
        # Calculate embeddings
        headline_embedding = model.encode([headline], convert_to_numpy=True)
        article_embeddings = model.encode(article_headlines, convert_to_numpy=True)
        
        # Calculate cosine similarity
        # Normalize embeddings for cosine similarity
        headline_norm = headline_embedding / np.linalg.norm(headline_embedding)
        article_norms = article_embeddings / np.linalg.norm(article_embeddings, axis=1, keepdims=True)
        
        # Calculate similarities
        similarities = np.dot(article_norms, headline_norm.T).flatten()
        
        # Get maximum similarity and clamp to [0.0, 1.0] range
        # Cosine similarity can theoretically be [-1, 1], but we clamp to [0, 1] for semantic similarity
        max_similarity = float(np.max(similarities))
        max_similarity = max(0.0, min(1.0, max_similarity))
        
        # Filter matching headlines
        matching_indices = np.where(similarities >= min_similarity)[0]
        matching_headlines = [article_headlines[i] for i in matching_indices]
        
        return max_similarity, matching_headlines
        
    except Exception as e:
        # If model loading or encoding fails, return low score
        print(f"Warning: Semantic similarity calculation failed: {e}")
        return 0.0, []


def get_semantic_score(headline: str, article_headlines: List[str]) -> float:
    """
    Get the semantic similarity score for a headline.
    
    This is a convenience function that returns just the score.
    
    Args:
        headline: The headline to verify
        article_headlines: List of article headlines from trusted sources
    
    Returns:
        Semantic similarity score (0.0 to 1.0)
    """
    score, _ = calculate_semantic_similarity(headline, article_headlines)
    return score
