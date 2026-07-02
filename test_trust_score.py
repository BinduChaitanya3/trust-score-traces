"""Unit tests for the Trust Score Calculator."""

import unittest
from trust_score import (
    calculate_trust_score,
    generate_risk_flags,
    save_evidence,
    generate_hash
)


class TestTrustScore(unittest.TestCase):
    """Test cases for trust score functions."""

    def test_full_score(self):
        """Test maximum trust score."""

        scores = {
            "fairness": 100,
            "privacy": 100,
            "security": 100,
            "reliability": 100,
            "transparency": 100
        }

        self.assertEqual(calculate_trust_score(scores), 100)

    def test_zero_score(self):
        """Test zero trust score."""

        scores = {
            "fairness": 0,
            "privacy": 0,
            "security": 0,
            "reliability": 0,
            "transparency": 0
        }

        self.assertEqual(calculate_trust_score(scores), 0)

    def test_risk_flag(self):
        """Test risk flag generation."""

        scores = {
            "fairness": 40,
            "privacy": 80,
            "security": 90,
            "reliability": 70,
            "transparency": 60
        }

        risks = generate_risk_flags(scores)

        self.assertIn("High Fairness Risk", risks)

    def test_json_creation(self):
        """Test evidence file creation."""

        scores = {
            "fairness": 80,
            "privacy": 90,
            "security": 95,
            "reliability": 85,
            "transparency": 70
        }

        trust = calculate_trust_score(scores)

        evidence = save_evidence(scores, trust, [])

        self.assertEqual(evidence["trust_score"], 85.25)

    def test_hash_generation(self):
        """Test hash generation."""

        hash_value = generate_hash("evidence.json")

        self.assertEqual(len(hash_value), 64)

    def test_multiple_risks(self):
        """Test multiple risk flags."""

        scores = {
            "fairness": 30,
            "privacy": 40,
            "security": 80,
            "reliability": 45,
            "transparency": 90
        }

        risks = generate_risk_flags(scores)

        self.assertEqual(len(risks), 3)


if __name__ == "__main__":
    unittest.main()