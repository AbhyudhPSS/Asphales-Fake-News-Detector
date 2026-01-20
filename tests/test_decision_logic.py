"""
Comprehensive unit tests for decision logic components.
"""

import unittest
from unittest.mock import patch
import os
import sys

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.decision_engine import (
    calculate_weighted_score,
    map_to_label,
    generate_explanation
)
from src.result_formatter import filter_article_links, format_result
from src.decision_logic import verify_headline
from config.decision_config import get_config


class TestDecisionEngine(unittest.TestCase):
    """Tests for decision_engine module."""
    
    def test_calculate_weighted_score_basic(self):
        """Test basic weighted score calculation."""
        scores = {
            "semantic_similarity": 0.8,
            "source_credibility": 0.7,
            "clickbait": 0.3
        }
        result = calculate_weighted_score(scores)
        # Uses default weights from config.decision_config.py:
        # semantic=0.15, credibility=0.80, clickbait=0.05 (with clickbait inverted)
        # Expected: 0.15*0.8 + 0.80*0.7 + 0.05*(1-0.3) = 0.12 + 0.56 + 0.035 = 0.715 -> 0.71
        self.assertAlmostEqual(result, 0.71, places=2)
    
    def test_calculate_weighted_score_clickbait_inversion(self):
        """Test that clickbait is properly inverted."""
        # High clickbait should lower the score
        scores_high_clickbait = {
            "semantic_similarity": 0.8,
            "source_credibility": 0.7,
            "clickbait": 0.9  # High clickbait
        }
        scores_low_clickbait = {
            "semantic_similarity": 0.8,
            "source_credibility": 0.7,
            "clickbait": 0.1  # Low clickbait
        }
        
        score_high = calculate_weighted_score(scores_high_clickbait)
        score_low = calculate_weighted_score(scores_low_clickbait)
        
        # Lower clickbait should result in higher final score
        self.assertGreater(score_low, score_high)
    
    def test_calculate_weighted_score_edge_cases(self):
        """Test edge cases for score calculation."""
        # All zeros
        scores = {
            "semantic_similarity": 0.0,
            "source_credibility": 0.0,
            "clickbait": 1.0  # Max clickbait
        }
        result = calculate_weighted_score(scores)
        # Expected: 0.45*0 + 0.35*0 + 0.20*(1-1) = 0.0
        self.assertEqual(result, 0.0)
        
        # All ones (perfect scores, no clickbait)
        scores = {
            "semantic_similarity": 1.0,
            "source_credibility": 1.0,
            "clickbait": 0.0
        }
        result = calculate_weighted_score(scores)
        # Expected: 0.45*1 + 0.35*1 + 0.20*(1-0) = 1.0
        self.assertEqual(result, 1.0)
    
    def test_calculate_weighted_score_validation(self):
        """Test input validation for score calculation."""
        scores = {
            "semantic_similarity": 0.5,
            "source_credibility": 0.5,
            "clickbait": 0.5
        }
        
        # Missing key
        with self.assertRaises(ValueError):
            calculate_weighted_score({"semantic_similarity": 0.5, "source_credibility": 0.5})
        
        # Out of range (too high)
        with self.assertRaises(ValueError):
            scores["semantic_similarity"] = 1.5
            calculate_weighted_score(scores)
        
        # Out of range (negative)
        with self.assertRaises(ValueError):
            scores["semantic_similarity"] = -0.1
            calculate_weighted_score(scores)
    
    def test_map_to_label_thresholds(self):
        """Test label mapping at threshold boundaries."""
        # At True threshold
        self.assertEqual(map_to_label(0.75), "True")
        self.assertEqual(map_to_label(0.76), "True")
        
        # At Likely True threshold
        self.assertEqual(map_to_label(0.60), "Likely True")
        self.assertEqual(map_to_label(0.74), "Likely True")
        
        # At Likely False threshold
        self.assertEqual(map_to_label(0.40), "Likely False")
        self.assertEqual(map_to_label(0.59), "Likely False")
        
        # Below Likely False threshold
        self.assertEqual(map_to_label(0.39), "False")
        self.assertEqual(map_to_label(0.0), "False")
    
    def test_map_to_label_validation(self):
        """Test input validation for label mapping."""
        with self.assertRaises(ValueError):
            map_to_label(1.5)
        
        with self.assertRaises(ValueError):
            map_to_label(-0.1)
    
    def test_generate_explanation_high_semantic_credibility(self):
        """Test explanation for high semantic and credibility."""
        scores = {
            "semantic_similarity": 0.8,
            "source_credibility": 0.7,
            "clickbait": 0.2
        }
        explanation = generate_explanation(scores, 0.75, "True")
        self.assertIn("Multiple trusted sources", explanation)
        self.assertIn("high semantic similarity", explanation)
    
    def test_generate_explanation_high_clickbait_low_credibility(self):
        """Test explanation for high clickbait and low credibility."""
        scores = {
            "semantic_similarity": 0.3,
            "source_credibility": 0.2,
            "clickbait": 0.8
        }
        explanation = generate_explanation(scores, 0.35, "Likely False")
        self.assertIn("exaggerated language", explanation)
        self.assertIn("lacks confirmation", explanation)
    
    def test_generate_explanation_low_credibility(self):
        """Test explanation for very low credibility."""
        scores = {
            "semantic_similarity": 0.4,
            "source_credibility": 0.2,
            "clickbait": 0.3
        }
        explanation = generate_explanation(scores, 0.45, "Likely False")
        self.assertIn("No strong confirmation", explanation)
    
    def test_generate_explanation_default(self):
        """Test default explanation for mixed signals."""
        scores = {
            "semantic_similarity": 0.4,
            "source_credibility": 0.4,
            "clickbait": 0.4
        }
        explanation = generate_explanation(scores, 0.50, "Likely False")
        self.assertIn("Mixed signals", explanation)


class TestResultFormatter(unittest.TestCase):
    """Tests for result_formatter module."""
    
    def test_filter_article_links_true_label(self):
        """Test that True label includes links."""
        links = ["http://example.com/1", "http://example.com/2", "http://example.com/3"]
        result = filter_article_links(links, "True")
        self.assertEqual(len(result), 3)
        self.assertEqual(result, links)
    
    def test_filter_article_links_likely_true_label(self):
        """Test that Likely True label includes links."""
        links = ["http://example.com/1", "http://example.com/2"]
        result = filter_article_links(links, "Likely True")
        self.assertEqual(len(result), 2)
    
    def test_filter_article_links_false_label(self):
        """Test that False label excludes links."""
        links = ["http://example.com/1", "http://example.com/2"]
        result = filter_article_links(links, "False")
        self.assertEqual(len(result), 0)
    
    def test_filter_article_links_likely_false_label(self):
        """Test that Likely False label excludes links."""
        links = ["http://example.com/1"]
        result = filter_article_links(links, "Likely False")
        self.assertEqual(len(result), 0)
    
    def test_filter_article_links_max_count(self):
        """Test that links are limited to max_count."""
        links = ["http://example.com/1", "http://example.com/2", "http://example.com/3", "http://example.com/4"]
        result = filter_article_links(links, "True", max_count=3)
        self.assertEqual(len(result), 3)
        self.assertEqual(result, links[:3])
    
    def test_filter_article_links_none_input(self):
        """Test handling of None input."""
        result = filter_article_links(None, "True")
        self.assertEqual(result, [])
    
    def test_filter_article_links_empty_strings(self):
        """Test filtering of empty strings."""
        links = ["http://example.com/1", "", "http://example.com/2", None]
        result = filter_article_links(links, "True")
        self.assertEqual(len(result), 2)
        self.assertEqual(result, ["http://example.com/1", "http://example.com/2"])
    
    def test_format_result_complete(self):
        """Test complete result formatting."""
        result = format_result(
            label="True",
            score=0.85,
            explanation="Test explanation",
            article_links=["http://example.com/1"],
            breakdown={"semantic_similarity": 0.8}
        )
        
        self.assertEqual(result["label"], "True")
        self.assertEqual(result["score"], 0.85)
        self.assertEqual(result["explanation"], "Test explanation")
        self.assertEqual(len(result["article_links"]), 1)
        self.assertIn("breakdown", result)
    
    def test_format_result_no_breakdown(self):
        """Test result formatting without breakdown."""
        result = format_result(
            label="False",
            score=0.30,
            explanation="Test explanation"
        )
        
        self.assertEqual(result["label"], "False")
        self.assertNotIn("breakdown", result)
        self.assertEqual(len(result["article_links"]), 0)


class TestDecisionLogic(unittest.TestCase):
    """Tests for main decision_logic interface."""
    
    def test_verify_headline_true(self):
        """Test verification with high scores resulting in True."""
        result = verify_headline(
            semantic_score=0.9,
            credibility_score=0.8,
            clickbait_score=0.1,
            article_links=["http://example.com/1", "http://example.com/2"]
        )
        
        self.assertEqual(result["label"], "True")
        self.assertGreaterEqual(result["score"], 0.75)
        self.assertIn("article_links", result)
        self.assertEqual(len(result["article_links"]), 2)
        self.assertIn("breakdown", result)
    
    def test_verify_headline_false(self):
        """Test verification with low scores resulting in False."""
        result = verify_headline(
            semantic_score=0.2,
            credibility_score=0.1,
            clickbait_score=0.9
        )
        
        self.assertEqual(result["label"], "False")
        self.assertLess(result["score"], 0.40)
        self.assertEqual(len(result["article_links"]), 0)
    
    def test_verify_headline_likely_true(self):
        """Test verification resulting in Likely True."""
        result = verify_headline(
            semantic_score=0.7,
            credibility_score=0.6,
            clickbait_score=0.3
        )
        
        self.assertEqual(result["label"], "Likely True")
        self.assertGreaterEqual(result["score"], 0.60)
        self.assertLess(result["score"], 0.75)
    
    def test_verify_headline_likely_false(self):
        """Test verification resulting in Likely False."""
        result = verify_headline(
            semantic_score=0.5,
            credibility_score=0.4,
            clickbait_score=0.5
        )
        
        self.assertEqual(result["label"], "Likely False")
        self.assertGreaterEqual(result["score"], 0.40)
        self.assertLess(result["score"], 0.60)
    
    def test_verify_headline_validation(self):
        """Test input validation."""
        with self.assertRaises(ValueError):
            verify_headline(
                semantic_score=1.5,
                credibility_score=0.5,
                clickbait_score=0.5
            )
    
    def test_verify_headline_article_links_filtered(self):
        """Test that article links are filtered based on label."""
        # False label should filter out links
        result = verify_headline(
            semantic_score=0.2,
            credibility_score=0.1,
            clickbait_score=0.9,
            article_links=["http://example.com/1", "http://example.com/2"]
        )
        
        self.assertEqual(result["label"], "False")
        self.assertEqual(len(result["article_links"]), 0)
        
        # True label should keep links
        result = verify_headline(
            semantic_score=0.9,
            credibility_score=0.8,
            clickbait_score=0.1,
            article_links=["http://example.com/1", "http://example.com/2", "http://example.com/3", "http://example.com/4"]
        )
        
        self.assertEqual(result["label"], "True")
        self.assertLessEqual(len(result["article_links"]), 3)


class TestConfig(unittest.TestCase):
    """Tests for configuration module."""
    
    def test_get_config_structure(self):
        """Test that config has correct structure."""
        config = get_config()
        
        self.assertIn("weights", config)
        self.assertIn("thresholds", config)
        
        self.assertIn("semantic_similarity", config["weights"])
        self.assertIn("source_credibility", config["weights"])
        self.assertIn("clickbait", config["weights"])
        
        self.assertIn("True", config["thresholds"])
        self.assertIn("Likely True", config["thresholds"])
        self.assertIn("Likely False", config["thresholds"])
    
    def test_config_weights_sum_to_one(self):
        """Test that weights sum to approximately 1.0."""
        config = get_config()
        weights = config["weights"]
        total = weights["semantic_similarity"] + weights["source_credibility"] + weights["clickbait"]
        self.assertAlmostEqual(total, 1.0, places=2)


if __name__ == "__main__":
    unittest.main()

