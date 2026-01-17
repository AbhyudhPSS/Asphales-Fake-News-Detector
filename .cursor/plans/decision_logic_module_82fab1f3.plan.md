---
name: Decision Logic Module
overview: Design and implement a weighted combination decision logic system that takes three verification scores (semantic similarity, source credibility, clickbait) and produces a final label (True/Likely True/Likely False/False) with explanations and article links.
todos:
  - id: config-module
    content: Create config/decision_config.py with weights, thresholds, and environment variable support
    status: pending
  - id: decision-engine
    content: Implement src/decision_engine.py with calculate_weighted_score, map_to_label, and generate_explanation functions
    status: pending
    dependencies:
      - config-module
  - id: result-formatter
    content: Implement src/result_formatter.py with format_result and filter_article_links functions
    status: pending
  - id: main-interface
    content: Implement src/decision_logic.py as the main public API that orchestrates the decision process
    status: pending
    dependencies:
      - decision-engine
      - result-formatter
  - id: unit-tests
    content: Create tests/test_decision_logic.py with comprehensive unit tests for all decision logic components
    status: pending
    dependencies:
      - main-interface
---

# Decision Logic Module Design

## Architecture Overview

The decision logic module will be the central orchestrator that combines three independent verification signals into a final verdict. It follows a weighted combination approach with configurable weights and thresholds.

## Core Components

### 1. Configuration Module (`config/decision_config.py`)

- Store default weights for the three signals
- Store threshold values for label mapping
- Allow environment variable overrides
- Structure:
  ```python
        SEMANTIC_SIMILARITY_WEIGHT = 0.45
        SOURCE_CREDIBILITY_WEIGHT = 0.35
        CLICKBAIT_WEIGHT = 0.20
        THRESHOLDS = {
            "True": 0.75,
            "Likely True": 0.60,
            "Likely False": 0.40
        }
  ```




### 2. Decision Engine (`src/decision_engine.py`)

Main module that implements the weighted combination logic:**Input Structure:**

```python
VerificationScores = {
    "semantic_similarity": float,  # 0.0 to 1.0
    "source_credibility": float,    # 0.0 to 1.0
    "clickbait": float              # 0.0 to 1.0
}
```

**Core Functions:**

- `calculate_weighted_score(scores: VerificationScores, config: dict) -> float`
- Implements: `(0.45 * semantic) + (0.35 * credibility) + (0.20 * (1 - clickbait))`
- Validates input ranges (0.0 to 1.0)
- `map_to_label(final_score: float, thresholds: dict) -> str`
- Maps score to: "True", "Likely True", "Likely False", or "False"
- Uses threshold-based classification
- `generate_explanation(scores: VerificationScores, final_score: float, label: str) -> str`
- Generates one-line human-readable explanation
- Identifies primary reason based on dominant signal
- Examples:
    - High semantic + high credibility → "Multiple trusted sources reported the same event with high semantic similarity."
    - Low credibility + high clickbait → "The headline uses exaggerated language and lacks confirmation from credible outlets."
    - Medium scores → "Partial semantic overlap exists, but the story is reported by few reliable sources."

### 3. Result Formatter (`src/result_formatter.py`)

Handles output structure and article links:**Output Structure:**

```python
VerificationResult = {
    "label": str,              # "True" | "Likely True" | "Likely False" | "False"
    "score": float,            # Final weighted score (0.0 to 1.0)
    "explanation": str,        # One-line explanation
    "article_links": List[str], # Up to 3 links (only for True/Likely True)
    "breakdown": {             # Optional: detailed score breakdown
        "semantic_similarity": float,
        "source_credibility": float,
        "clickbait": float,
        "clickbait_inverted": float
    }
}
```

**Functions:**

- `format_result(label: str, score: float, explanation: str, article_links: List[str], breakdown: dict) -> VerificationResult`
- `filter_article_links(links: List[str], max_count: int = 3) -> List[str]`
- Ensures only True/Likely True labels get links
- Limits to 3 links maximum

### 4. Main Decision Interface (`src/decision_logic.py`)

Public API that orchestrates the decision process:**Function:**

```python
def verify_headline(
    semantic_score: float,
    credibility_score: float,
    clickbait_score: float,
    article_links: List[str] = None
) -> VerificationResult:
    """
    Main entry point for decision logic.
    
    Args:
        semantic_score: Semantic similarity score (0.0-1.0)
        credibility_score: Source credibility score (0.0-1.0)
        clickbait_score: Clickbait detection score (0.0-1.0)
        article_links: Optional list of matching article URLs
    
    Returns:
        VerificationResult with label, explanation, and links
    """
```



## Data Flow

```mermaid
flowchart TD
    A[Input Scores] --> B[Calculate Weighted Score]
    B --> C[Map to Label]
    C --> D[Generate Explanation]
    D --> E[Format Result]
    E --> F[Filter Article Links]
    F --> G[Output VerificationResult]
    
    H[Config] --> B
    H --> C
    I[Article Links] --> F
```



## Implementation Details

### Score Calculation

- Validate all input scores are in [0.0, 1.0] range
- Apply clickbait inversion: `(1 - clickbait_score)`
- Calculate weighted sum with configurable weights
- Round final score to 2 decimal places for readability

### Label Mapping

- Strict threshold-based classification (no ties)
- Thresholds: True ≥ 0.75, Likely True ≥ 0.60, Likely False ≥ 0.40, False < 0.40
- Edge cases: exactly at threshold goes to higher label

### Explanation Generation

Decision tree for explanation:

1. If semantic ≥ 0.7 AND credibility ≥ 0.6 → "Multiple trusted sources reported the same event with high semantic similarity."
2. If clickbait ≥ 0.6 AND credibility < 0.4 → "The headline uses exaggerated language and lacks confirmation from credible outlets."
3. If semantic ≥ 0.5 AND credibility < 0.5 → "Partial semantic overlap exists, but the story is reported by few reliable sources."
4. If clickbait ≥ 0.5 → "The headline contains sensational language that reduces its credibility."
5. If credibility < 0.3 → "No strong confirmation from trusted sources was found."
6. Default → "Mixed signals indicate uncertain verification status."

### Article Links Handling

- Only include links for "True" or "Likely True" labels
- For "False" or "Likely False", set `article_links` to empty list
- Maximum 3 links (prioritize by source credibility if available)
- Include explicit message in explanation if no links available for False/Likely False

## File Structure

```javascript
fakenews/
├── src/
│   ├── decision_engine.py      # Core weighted calculation and label mapping
│   ├── result_formatter.py      # Output formatting and link handling
│   └── decision_logic.py        # Main public API
├── config/
│   └── decision_config.py       # Configuration with weights and thresholds
└── tests/
    └── test_decision_logic.py   # Unit tests for decision logic
```



## Configuration Flexibility

All weights and thresholds will be:

- Defined as constants in `config/decision_config.py`
- Overridable via environment variables (e.g., `DECISION_SEMANTIC_WEIGHT=0.50`)
- Validated on module load (weights must sum to 1.0, thresholds must be in [0.0, 1.0])

## Testing Strategy

Unit tests will cover:

- Weighted score calculation with various input combinations
- Label mapping at threshold boundaries
- Explanation generation for different score patterns