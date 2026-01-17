---
name: Fake News Verification System Architecture
overview: ""
todos:
  - id: todo-1766755178074-tz86pd082
    content: ""
    status: pending
---

# Fake News Verification System Architecture

## System Overview

A headline-based verification system that combines three independent checks to classify headlines as True, Likely True, Likely False, or False, with explainable reasoning and supporting evidence links.

## Architecture Components

### Core Modules

1. **`verifier.py`** - Main orchestration module

- Coordinates the three verification checks
- Combines results using configurable weights/thresholds
- Generates final label and explanation
- Returns structured output with evidence links

2. **`source_credibility.py`** - Source credibility scoring

- Maintains a curated list of trusted news sources
- Scores sources based on reputation tiers
- Checks if headline appears in credible sources

3. **`clickbait_detector.py`** - Sensational language detection

- Uses pattern matching and keyword analysis
- Detects common clickbait patterns (excessive punctuation, emotional triggers, etc.)