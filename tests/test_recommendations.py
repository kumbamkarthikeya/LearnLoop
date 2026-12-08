import unittest

from learnloop.assessment import AssessmentResult
from learnloop.recommendations import (
    generate_adaptive_recommendations
)


class TestAdaptiveRecommendations(unittest.TestCase):

    def setUp(self):
        self.assessment = AssessmentResult(
            correct_count=5,
            total_questions=8,
            score_percentage=62.5,
            prerequisite_scores={
                "Basic chemistry": 100.0,
                "Units and measurements": 50.0,
                "Algebra fundamentals": 100.0,
                "Thermodynamic terminology": 0.0
            },
            needs_improvement=[
                "Units and measurements",
                "Thermodynamic terminology"
            ]
        )

    def test_identifies_mastered_prerequisites(self):
        result = generate_adaptive_recommendations(
            self.assessment
        )

        self.assertEqual(
            result.mastered_prerequisites,
            ["Basic chemistry", "Algebra fundamentals"]
        )

    def test_identifies_prerequisites_needing_review(self):
        result = generate_adaptive_recommendations(
            self.assessment
        )

        self.assertEqual(
            result.review_prerequisites,
            [
                "Thermodynamic terminology",
                "Units and measurements"
            ]
        )

    def test_prioritizes_lowest_score_first(self):
        result = generate_adaptive_recommendations(
            self.assessment
        )

        self.assertEqual(
            result.review_prerequisites[0],
            "Thermodynamic terminology"
        )

    def test_generates_next_learning_steps(self):
        result = generate_adaptive_recommendations(
            self.assessment
        )

        self.assertGreater(
            len(result.recommended_next_steps), 0
        )

    def test_rejects_invalid_assessment(self):
        with self.assertRaises(ValueError):
            generate_adaptive_recommendations(None)


if __name__ == "__main__":
    unittest.main()
