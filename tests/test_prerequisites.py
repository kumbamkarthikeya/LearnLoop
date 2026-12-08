
import unittest

from learnloop.prerequisites import identify_prerequisites


class TestPrerequisites(unittest.TestCase):

    def test_chemical_thermodynamics_prerequisites(self):
        prerequisites = identify_prerequisites(
            "Chemistry",
            "Chemical Thermodynamics"
        )

        expected = [
            "Basic chemistry",
            "Units and measurements",
            "Algebra fundamentals",
            "Thermodynamic terminology"
        ]

        self.assertEqual(prerequisites, expected)

    def test_general_chemistry_prerequisites(self):
        prerequisites = identify_prerequisites(
            "Chemistry",
            "Organic Chemistry"
        )

        self.assertIn("Basic chemistry", prerequisites)
        self.assertIn("Units and measurements", prerequisites)

    def test_programming_prerequisites(self):
        prerequisites = identify_prerequisites(
            "Computer Science",
            "Python Programming"
        )

        self.assertIn("Computational thinking", prerequisites)
        self.assertIn("Basic logical reasoning", prerequisites)

    def test_fallback_for_unsupported_subject(self):
        prerequisites = identify_prerequisites(
            "History",
            "Ancient Civilizations"
        )

        self.assertGreater(len(prerequisites), 0)
        self.assertIn(
            "Foundational concepts of History",
            prerequisites
        )

    def test_subject_and_topic_are_case_insensitive(self):
        prerequisites = identify_prerequisites(
            "CHEMISTRY",
            "CHEMICAL THERMODYNAMICS"
        )

        self.assertIn("Basic chemistry", prerequisites)

    def test_empty_subject_and_topic(self):
        prerequisites = identify_prerequisites("", "")

        self.assertGreater(len(prerequisites), 0)

    def test_first_law_of_thermodynamics_prerequisites(self):
        prerequisites = identify_prerequisites(
            "Chemistry",
            "First Law of Thermodynamics"
        )

        expected = [
            "Basic chemistry",
            "Units and measurements",
            "Algebra fundamentals",
            "Thermodynamic terminology"
        ]

        self.assertEqual(prerequisites, expected)

    def test_mathematics_aliases(self):
        prerequisites = identify_prerequisites(
            "Maths",
            "Calculus"
        )

        self.assertIn(
            "Foundational concepts of Mathematics",
            prerequisites
        )
        self.assertIn(
            "Basic mathematical skills",
            prerequisites
        )

    def test_general_physics_prerequisites(self):
        prerequisites = identify_prerequisites(
            "Physics",
            "Classical Mechanics"
        )

        self.assertIn(
            "Foundational concepts of Physics",
            prerequisites
        )
        self.assertIn(
            "Basic physics concepts",
            prerequisites
        )

    def test_linear_algebra_topic_recognition(self):
        prerequisites = identify_prerequisites(
            "Mathematics",
            "Linear Algebra"
        )

        self.assertIn(
            "Basic terminology related to Linear Algebra",
            prerequisites
        )

if __name__ == "__main__":
    unittest.main()
