import unittest

from learnloop.assessment import generate_diagnostic_questions


class TestPrerequisiteAssessment(unittest.TestCase):

    def test_skips_unsupported_prerequisites(self):
        prerequisites = [
            "Basic chemistry",
            "Unknown prerequisite"
        ]

        questions = generate_diagnostic_questions(
            prerequisites
        )

        covered = {
            question.prerequisite
            for question in questions
        }

        self.assertIn("Basic chemistry", covered)
        self.assertNotIn("Unknown prerequisite", covered)
        self.assertEqual(len(questions), 2)

    def test_rejects_prerequisites_when_none_are_supported(self):
        prerequisites = [
            "Unknown prerequisite A",
            "Unknown prerequisite B"
        ]

        with self.assertRaises(ValueError):
            generate_diagnostic_questions(prerequisites)
            
    def setUp(self):
        self.prerequisites = [
            "Basic chemistry",
            "Units and measurements",
            "Algebra fundamentals",
            "Thermodynamic terminology"
        ]

    def test_generates_two_questions_per_prerequisite(self):
        questions = generate_diagnostic_questions(
            self.prerequisites
        )

        self.assertEqual(len(questions), 8)

    def test_questions_cover_all_prerequisites(self):
        questions = generate_diagnostic_questions(
            self.prerequisites
        )

        covered_prerequisites = {
            question.prerequisite
            for question in questions
        }

        self.assertEqual(
            covered_prerequisites,
            set(self.prerequisites)
        )

    def test_each_question_has_required_fields(self):
        questions = generate_diagnostic_questions(
            self.prerequisites
        )

        for question in questions:
            with self.subTest(question=question):
                self.assertTrue(question.prerequisite)
                self.assertTrue(question.question)
                self.assertGreaterEqual(
                    len(question.options), 2
                )
                self.assertTrue(question.correct_answer)
                self.assertTrue(question.explanation)

    def test_correct_answer_exists_in_options(self):
        questions = generate_diagnostic_questions(
            self.prerequisites
        )

        for question in questions:
            with self.subTest(question=question):
                self.assertIn(
                    question.correct_answer,
                    question.options
                )

    def test_rejects_empty_prerequisites(self):
        with self.assertRaises(ValueError):
            generate_diagnostic_questions([])


    def test_evaluates_all_correct_answers(self):
        from learnloop import assessment

        questions = generate_diagnostic_questions(
            self.prerequisites
        )

        answers = [
            question.correct_answer
            for question in questions
        ]

        result = assessment.evaluate_answers(
            questions, answers
        )

        self.assertEqual(result.correct_count, 8)
        self.assertEqual(result.total_questions, 8)
        self.assertEqual(result.score_percentage, 100.0)

    def test_evaluates_incorrect_answers(self):
        from learnloop import assessment

        questions = generate_diagnostic_questions(
            self.prerequisites
        )

        answers = ["Wrong answer"] * 8

        result = assessment.evaluate_answers(
            questions, answers
        )

        self.assertEqual(result.correct_count, 0)
        self.assertEqual(result.score_percentage, 0.0)

    def test_identifies_prerequisite_performance(self):
        from learnloop import assessment

        questions = generate_diagnostic_questions(
            self.prerequisites
        )

        answers = [
            question.correct_answer
            for question in questions
        ]

        result = assessment.evaluate_answers(
            questions, answers
        )

        self.assertEqual(
            len(result.prerequisite_scores), 4
        )

        for score in result.prerequisite_scores.values():
            self.assertEqual(score, 100.0)

    def test_identifies_prerequisites_needing_improvement(self):
        from learnloop import assessment

        questions = generate_diagnostic_questions(
            self.prerequisites
        )

        answers = [
            question.correct_answer
            for question in questions
        ]

        answers[0] = "Wrong answer"
        answers[1] = "Wrong answer"

        result = assessment.evaluate_answers(
            questions, answers
        )

        self.assertIn(
            "Basic chemistry",
            result.needs_improvement
        )

    def test_rejects_mismatched_answer_count(self):
        from learnloop import assessment

        questions = generate_diagnostic_questions(
            self.prerequisites
        )

        with self.assertRaises(ValueError):
            assessment.evaluate_answers(
                questions, ["Mole"]
            )

    def test_rejects_empty_question_list(self):
        from learnloop import assessment

        with self.assertRaises(ValueError):
            assessment.evaluate_answers([], [])

if __name__ == "__main__":
    unittest.main()
