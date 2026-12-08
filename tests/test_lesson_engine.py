
import unittest

from learnloop.lesson_engine import build_personalized_learning_path

class TestPersonalizedLearningEngine(unittest.TestCase):

    def test_weak_prerequisites_generate_lessons(self):
        scores = {
            "Basic chemistry": 50,
            "Units and measurements": 100,
            "Algebra fundamentals": 0,
            "Thermodynamic terminology": 50
        }

        result = build_personalized_learning_path(
            scores,
            "Chemical thermodynamics"
        )

        self.assertEqual(len(result.lessons), 3)

    def test_weakest_prerequisite_comes_first(self):
        scores = {
            "Basic chemistry": 50,
            "Units and measurements": 100,
            "Algebra fundamentals": 0,
            "Thermodynamic terminology": 50
        }

        result = build_personalized_learning_path(
            scores,
            "Chemical thermodynamics"
        )

        self.assertEqual(
            result.lessons[0].prerequisite,
            "Algebra fundamentals"
        )

    def test_mastered_prerequisites_are_excluded(self):
        scores = {
            "Basic chemistry": 100,
            "Units and measurements": 100,
            "Algebra fundamentals": 50,
            "Thermodynamic terminology": 100
        }

        result = build_personalized_learning_path(
            scores,
            "Chemical thermodynamics"
        )

        self.assertEqual(len(result.lessons), 1)
        self.assertEqual(
            result.mastered_prerequisites,
            [
                "Basic chemistry",
                "Units and measurements",
                "Thermodynamic terminology"
            ]
        )

    def test_all_mastered_generates_no_lessons(self):
        scores = {
            "Basic chemistry": 100,
            "Units and measurements": 100,
            "Algebra fundamentals": 100,
            "Thermodynamic terminology": 100
        }

        result = build_personalized_learning_path(
            scores,
            "Chemical thermodynamics"
        )

        self.assertEqual(len(result.lessons), 0)
        self.assertIn("Proceed to the main topic", result.next_stage)

    def test_empty_scores_are_rejected(self):
        with self.assertRaises(ValueError):
            build_personalized_learning_path(
                {},
                "Chemical thermodynamics"
            )

    def test_unsupported_prerequisite_generates_fallback(self):
        scores = {
            "Computational thinking": 50
        }

        result = build_personalized_learning_path(
            scores,
            "Programming"
        )

        self.assertEqual(len(result.lessons), 1)

        lesson = result.lessons[0]

        self.assertEqual(
            lesson.content_source,
            "generic_fallback"
        )

        self.assertIn(
            "not yet available",
            lesson.explanation
        )

        self.assertIn(
            "trusted course materials",
            result.next_stage
        )

    def test_curated_prerequisite_keeps_curated_source(self):
        scores = {
            "Basic chemistry": 50
        }

        result = build_personalized_learning_path(
            scores,
            "Organic Chemistry"
        )

        self.assertEqual(len(result.lessons), 1)

        self.assertEqual(
            result.lessons[0].content_source,
            "curated"
        )
    def test_unassessed_prerequisites_prevent_automatic_progression(self):
        scores = {
            "Basic chemistry": 100,
            "Algebra fundamentals": 100
        }

        result = build_personalized_learning_path(
            scores,
            "Chemical thermodynamics",
            unassessed_prerequisites=[
                "Advanced mathematics"
            ]
        )

        self.assertEqual(len(result.lessons), 0)

        self.assertEqual(
            result.unassessed_prerequisites,
            ["Advanced mathematics"]
        )

        self.assertIn(
            "Advanced mathematics",
            result.next_stage
        )

        self.assertIn(
            "mastery is unknown",
            result.next_stage
        )

    def test_unassessed_prerequisites_are_reported_alongside_review_lessons(self):
        scores = {
            "Basic chemistry": 50,
            "Algebra fundamentals": 100
        }

        result = build_personalized_learning_path(
            scores,
            "Chemical thermodynamics",
            unassessed_prerequisites=[
                "Advanced mathematics"
            ]
        )

        self.assertEqual(len(result.lessons), 1)

        self.assertEqual(
            result.lessons[0].prerequisite,
            "Basic chemistry"
        )

        self.assertIn(
            "Advanced mathematics",
            result.next_stage
        )

        self.assertIn(
            "mastery is unknown",
            result.next_stage
        )
    def test_generated_lessons_do_not_modify_curated_content(self):
        first_result = build_personalized_learning_path(
            {"Basic chemistry": 50},
            "Chemical thermodynamics"
        )

        original_concept_count = len(
            first_result.lessons[0].concepts
        )

        original_example_count = len(
            first_result.lessons[0].examples
        )

        first_result.lessons[0].concepts.append(
            ("Test concept", "Temporary test description")
        )

        first_result.lessons[0].examples.append(
            ("Test example", "Temporary test explanation")
        )

        second_result = build_personalized_learning_path(
            {"Basic chemistry": 50},
            "Chemical thermodynamics"
        )

        self.assertEqual(
            len(second_result.lessons[0].concepts),
            original_concept_count
        )

        self.assertEqual(
            len(second_result.lessons[0].examples),
            original_example_count
        )
        
if __name__ == "__main__":
    unittest.main()
