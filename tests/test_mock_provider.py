
import unittest

from learnloop.schemas import StudentProfile
from learnloop.mock_provider import generate_mock_plan


class TestMockProvider(unittest.TestCase):

    def setUp(self):
        self.profile = StudentProfile(
            education_level="Undergraduate",
            stream="Chemical Engineering",
            subject="Chemistry",
            topic="First Law of Thermodynamics",
            learning_objective=(
                "Conceptual understanding; Numerical problem-solving"
            ),
            known_background=["Basic chemistry"],
            knowledge_gaps=["Thermodynamic concepts"]
        )

    def test_plan_contains_prerequisites(self):
        plan = generate_mock_plan(self.profile)
        self.assertTrue(plan.prerequisites)

    def test_plan_contains_learning_stages(self):
        plan = generate_mock_plan(self.profile)
        self.assertTrue(plan.learning_stages)

    def test_plan_addresses_conceptual_understanding(self):
        plan = generate_mock_plan(self.profile)
        stages = " ".join(plan.learning_stages).lower()
        self.assertIn("concept", stages)

    def test_plan_addresses_numerical_problem_solving(self):
        plan = generate_mock_plan(self.profile)
        stages = " ".join(plan.learning_stages).lower()
        self.assertTrue(
            "numerical" in stages or "worked example" in stages
        )

    def test_plan_accounts_for_knowledge_gaps(self):
        plan = generate_mock_plan(self.profile)
        stages = " ".join(plan.learning_stages).lower()
        self.assertIn("thermodynamic", stages)

    def test_plan_accounts_for_known_background(self):
        plan = generate_mock_plan(self.profile)
        stages = " ".join(plan.learning_stages).lower()
        self.assertIn("chemistry", stages)


if __name__ == "__main__":
    unittest.main()