import tempfile
import unittest
from pathlib import Path

import app as learnloop


class LearnLoopVersion0Tests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_db_path = learnloop.DB_PATH
        learnloop.DB_PATH = Path(self.temp_dir.name) / "test_learning_data.db"
        learnloop.app.config.update(TESTING=True, SECRET_KEY="test-secret")
        self.client = learnloop.app.test_client()
        learnloop.init_db()

    def tearDown(self):
        learnloop.DB_PATH = self.original_db_path
        self.temp_dir.cleanup()

    def test_homepage_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"What would you like to learn?", response.data)

    def test_invalid_form_is_rejected(self):
        response = self.client.post("/submit-request", data={
            "education_level": "", "subject": "Math", "topic": "Algebra",
            "request_text": "Please teach me algebra"
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Please complete", response.data)
        with learnloop.db() as con:
            self.assertEqual(con.execute("SELECT COUNT(*) FROM learning_requests").fetchone()[0], 0)


    def test_form_submission_persists_request_and_shows_confirmation(self):
        response = self.client.post("/submit-request", data={
            "name": "Test Student", "education_level": "Undergraduate (UG)",
            "stream": "Civil Engineering", "subject": "Mathematics",
            "topic": "Linear algebra",
            "request_text": "I want to understand eigenvalues from first principles and solve basic problems."
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"REQUEST SAVED", response.data)
        self.assertIn(b"LL-", response.data)
        with learnloop.db() as con:
            row = con.execute("SELECT subject, topic, status FROM learning_requests").fetchone()
        self.assertEqual(tuple(row), ("Mathematics", "Linear algebra", "received"))

    
    def test_my_requests_shows_only_current_session_requests(self):
        self.client.post("/submit-request", data={
            "education_level": "School", "subject": "Physics", "topic": "Motion",
            "request_text": "I want to learn the equations of motion with examples."
        })
        response = self.client.get("/my-requests")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Physics", response.data)
        self.assertIn(b"Motion", response.data)

    def test_assessment_page_shows_unassessed_prerequisites(self):
        self.client.post("/submit-request", data={
            "education_level": "Undergraduate (UG)",
            "stream": "Civil Engineering",
            "subject": "Astronomy",
            "topic": "Exoplanet detection",
            "request_text": "I want to understand this topic from basics."
        })

        with learnloop.db() as con:
            item = con.execute(
                "SELECT request_code FROM learning_requests"
            ).fetchone()

        response = self.client.get(
            f"/assessment/{item['request_code']}"
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Assessment coverage notice", response.data)
        self.assertIn(b"cannot be determined", response.data)

    def test_json_api_valid_and_invalid_payloads(self):
        valid = self.client.post("/api/requests", json={
            "education_level": "PG", "subject": "Chemistry", "topic": "Thermodynamics",
            "request_text": "Explain Gibbs free energy with examples."
        })
        self.assertEqual(valid.status_code, 201)
        self.assertTrue(valid.get_json()["ok"])
        invalid = self.client.post("/api/requests", json={"subject": "Math"})
        self.assertEqual(invalid.status_code, 400)

    def test_existing_beta_pages_still_work(self):
        for route in ("/lesson/algebra", "/practice/algebra", "/progress", "/export.csv"):
            with self.subTest(route=route):
                self.assertEqual(self.client.get(route).status_code, 200)

if __name__ == "__main__":
    unittest.main()
