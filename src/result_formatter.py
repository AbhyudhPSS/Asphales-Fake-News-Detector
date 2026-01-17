"""
Result formatter module.

Handles output structure and article link filtering.
"""

from typing import List, Dict, Optional


VerificationResult = Dict


def filter_article_links(links: Optional[List[str]], label: str, max_count: int = 3) -> List[str]:
    """
    Filter article links based on label and maximum count.
    
    Only includes links for "True" or "Likely True" labels.
    For "False" or "Likely False", returns empty list.
    
    Args:
        links: Optional list of article URLs
        label: The verification label
        max_count: Maximum number of links to return (default: 3)
    
    Returns:
        Filtered list of article links (empty for False/Likely False labels)
    """
    if links is None:
        links = []
    
    # Only include links for True or Likely True labels
    if label not in ("True", "Likely True"):
        return []
    
    # Filter out None/empty strings and limit count
    valid_links = [link for link in links if link and isinstance(link, str) and link.strip()]
    return valid_links[:max_count]


def format_result(
    label: str,
    score: float,
    explanation: str,
    article_links: Optional[List[str]] = None,
    breakdown: Optional[Dict] = None
) -> VerificationResult:
    """
    Format the verification result into a structured dictionary.
    
    Args:
        label: The verification label ("True", "Likely True", "Likely False", or "False")
        score: The final weighted score (0.0 to 1.0)
        explanation: One-line explanation string
        article_links: Optional list of article URLs
        breakdown: Optional dictionary with detailed score breakdown
    
    Returns:
        VerificationResult dictionary with all fields
    """
    # Filter links based on label
    filtered_links = filter_article_links(article_links, label)
    
    result = {
        "label": label,
        "score": score,
        "explanation": explanation,
        "article_links": filtered_links,
    }
    
    # Add breakdown if provided
    if breakdown is not None:
        result["breakdown"] = breakdown
    
    return result

