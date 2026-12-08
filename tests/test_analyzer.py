
import unittest

from learnloop.analyzer import analyze_request


class TestAnalyzer(unittest.TestCase):

    def setUp(self):
        self.request = {
            "education_level": "Undergraduate (UG)",
            "stream": "Civil Engineering",
            "subject": "Chemistry",
            "topic": "Chemical Thermodynamics",
            "request_text": (
                "I know basic chemistry but struggle with "
                "thermodynamic concepts."
            )
        }

    def test_analyzer_creates_profile(self):
        result = analyze_request(self.request)

        self.assertEqual(result.profile.subject, "Chemistry")
        self.assertEqual(
            result.profile.topic,
            "Chemical Thermodynamics"
        )

    def test_analyzer_creates_learning_plan(self):
        result = analyze_request(self.request)

        self.assertGreater(
            len(result.plan.prerequisites), 0
        )
        self.assertGreater(
            len(result.plan.learning_stages), 0
        )

    def test_analyzer_identifies_mock_provider(self):
        result = analyze_request(self.request)

        self.assertEqual(result.provider, "mock")
        self.assertEqual(
            result.analysis_status, "simulated"
        )

    def test_analyzer_rejects_missing_subject(self):
        request = self.request.copy()
        request["subject"] = ""

        with self.assertRaises(ValueError):
            analyze_request(request)

    def test_analyzer_extracts_known_background(self):
        result = analyze_request(self.request)

        self.assertIn(
            "Basic chemistry",
            result.profile.known_background
        )

    def test_analyzer_identifies_knowledge_gaps(self):
        result = analyze_request(self.request)

        self.assertIn(
            "Thermodynamic concepts",
            result.profile.knowledge_gaps
        )

    def test_analyzer_identifies_learning_objective(self):
        request = self.request.copy()
        request["request_text"] = (
            "I want to solve numerical problems "
            "in chemical thermodynamics."
        )

        result = analyze_request(request)

        self.assertEqual(
            result.profile.learning_objective,
            "Solve numerical problems"
        )

    # NEW PREREQUISITE IDENTIFICATION TESTS

    def test_analyzer_identifies_thermodynamics_prerequisites(self):
        result = analyze_request(self.request)

        prerequisites = result.plan.prerequisites

        expected_prerequisites = [
            "Basic chemistry",
            "Units and measurements",
            "Algebra fundamentals",
            "Thermodynamic terminology"
        ]

        for prerequisite in expected_prerequisites:
            with self.subTest(prerequisite=prerequisite):
                self.assertIn(
                    prerequisite,
                    prerequisites
                )

    def test_analyzer_identifies_topic_specific_prerequisites(self):
        result = analyze_request(self.request)

        prerequisites = result.plan.prerequisites

        self.assertNotIn(
            "Review the foundational concepts of Chemistry.",
            prerequisites
        )

        self.assertNotIn(
            "Understand the basic terminology related to Chemical Thermodynamics.",
            prerequisites
        )


    def test_analyzer_identifies_multiple_learning_objectives(self):
        request = self.request.copy()
        request["request_text"] = (
            "I have limited knowledge of thermodynamics. "
            "I want to understand the First Law, study worked "
            "numerical examples, and solve problems independently."
        )

        result = analyze_request(request)

        objective = result.profile.learning_objective.lower()

        self.assertIn("conceptual understanding", objective)
        self.assertIn("numerical problem-solving", objective)

    def test_analyzer_identifies_limited_knowledge_as_a_gap(self):
        request = self.request.copy()
        request["request_text"] = (
            "I have limited knowledge of thermodynamics "
            "and want to learn the First Law."
        )

        result = analyze_request(request)

        self.assertIn(
            "Thermodynamic concepts",
            result.profile.knowledge_gaps
        )

    def test_analyzer_recognizes_numerical_examples(self):
        request = self.request.copy()
        request["request_text"] = (
            "I want to understand the concepts and practise "
            "worked numerical examples independently."
        )

        result = analyze_request(request)

        self.assertIn(
            "numerical problem-solving",
            result.profile.learning_objective.lower()
        )

    def test_analyzer_recognizes_multiple_backgrounds(self):
        from learnloop.analyzer import extract_known_background

        result = extract_known_background(
            "I know Python and have studied statistics."
        )

        self.assertIn("Python", result)
        self.assertIn("Statistics", result)

    def test_analyzer_does_not_mark_unknown_knowledge_as_known(self):
        from learnloop.analyzer import extract_known_background

        result = extract_known_background(
            "I don't know algebra."
        )

        self.assertNotIn("Algebra", result)

    def test_analyzer_recognizes_general_knowledge_gaps(self):
        from learnloop.analyzer import extract_knowledge_gaps

        result = extract_knowledge_gaps(
            "I struggle with probability and have difficulty with calculus."
        )

        self.assertIn("Probability", result)
        self.assertIn("Calculus", result)

    def test_analyzer_preserves_thermodynamics_gap_detection(self):
        from learnloop.analyzer import extract_knowledge_gaps

        result = extract_knowledge_gaps(
            "I have limited knowledge of thermodynamics."
        )

        self.assertIn("Thermodynamic concepts", result)


    def test_analyzer_recognizes_exam_preparation(self):
        from learnloop.analyzer import extract_learning_objective

        result = extract_learning_objective(
            "I want to prepare for exams in physics."
        )

        self.assertIn("Exam preparation", result)

    def test_analyzer_recognizes_practical_application(self):
        from learnloop.analyzer import extract_learning_objective

        result = extract_learning_objective(
            "I want to apply this knowledge to real-world applications."
        )

        self.assertIn("Practical application", result)

    def test_analyzer_recognizes_project_development(self):
        from learnloop.analyzer import extract_learning_objective

        result = extract_learning_objective(
            "I want to build a project using machine learning."
        )

        self.assertIn("Project development", result)

    def test_analyzer_recognizes_multiple_new_objectives(self):
        from learnloop.analyzer import extract_learning_objective

        result = extract_learning_objective(
            "I want to understand the concepts, prepare for exams, "
            "and build a prototype."
        )

        self.assertIn("Conceptual understanding", result)
        self.assertIn("Exam preparation", result)
        self.assertIn("Project development", result)

if __name__ == "__main__":
    unittest.main()