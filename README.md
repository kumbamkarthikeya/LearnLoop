# LearnLoop — Personalized Learning Platform

LearnLoop is a Flask-based personalized learning platform prototype designed to help students identify prerequisite knowledge gaps, assess their understanding, and follow a structured learning path.

Instead of treating a learning request as a standalone question, LearnLoop uses a multi-stage workflow: learning request → prerequisite identification → diagnostic assessment → performance analysis → personalized learning path.

## 1. Core Features

### Learning requests
- Responsive interface for submitting learning goals.
- Accepts different education levels, academic streams, subjects, and topics.
- Validates required fields and learning-goal descriptions.
- Stores learning requests in SQLite with unique request identifiers and timestamps.
- Provides a My Requests page for requests associated with the current browser session.

### Prerequisite identification and analysis
- Identifies prerequisite concepts using subject- and topic-based rules.
- Analyzes the submitted learning request using a simulated, rule-based provider.
- Identifies relevant background information, knowledge gaps, and learning objectives.
- Provides fallback prerequisite handling for topics without dedicated rules.

### Diagnostic assessment
- Generates diagnostic multiple-choice questions for supported prerequisites.
- Evaluates submitted answers and calculates assessment performance.
- Displays selected answers, correct answers, explanations, and prerequisite-level feedback.
- Identifies prerequisites without available diagnostic questions.
- Displays an assessment coverage notice rather than implying that unsupported areas were assessed.

### Recommendations and learning paths
- Classifies prerequisites according to assessment performance.
- Prioritizes weaker areas for review.
- Uses a 70% mastery threshold in its recommendation logic.
- Generates a structured learning path based on identified prerequisites and assessment results.
- Excludes prerequisites classified as mastered from the review-focused learning path.

### Learning content and existing features
- Curated lesson content for selected topics and prerequisites.
- Generic fallback lesson scaffolds where dedicated content is unavailable.
- Existing practice questions and answer feedback.
- Progress tracking and CSV export.
- JSON endpoint for learning-request integration at `POST /api/requests`.

## 2. How the Application Works

The main learning workflow consists of the following stages:

1. **Submit a learning request:** A student describes the subject, topic, academic background, and learning goal.
2. **Analyze the request:** The application processes the request using its simulated analysis provider.
3. **Identify prerequisites:** Subject- and topic-based rules determine the prerequisite concepts.
4. **Conduct a diagnostic assessment:** Questions are generated for prerequisites supported by the question bank.
5. **Evaluate performance:** Answers are checked and assessment scores and explanations are generated.
6. **Generate recommendations:** The application identifies areas requiring further review.
7. **Build a learning path:** The student receives a structured sequence of learning topics and lesson content.

## 3. Technical Architecture

LearnLoop uses a modular Python architecture.

| Component | Responsibility |
|---|---|
| `app.py` | Flask routes, request handling, database operations, and application workflow |
| `schemas.py` | Structured data models used across the application |
| `analyzer.py` | Learning-request analysis |
| `mock_provider.py` | Simulated rule-based analysis provider |
| `prerequisites.py` | Prerequisite identification |
| `assessment.py` | Diagnostic question generation and assessment evaluation |
| `recommendations.py` | Mastery classification and review recommendations |
| `lesson_engine.py` | Personalized learning-path and lesson generation |

The application uses SQLite for local persistence and Jinja templates for rendering its web interface.

## 4. Important Implementation Limitations

LearnLoop is a prototype, and its capabilities should be represented accurately.

- The current analysis provider is simulated and rule-based. The application does not currently use a live LLM API.
- Prerequisite identification relies on predefined rules and fallback logic.
- Diagnostic questions come from a limited question bank. Not every prerequisite or topic has dedicated questions.
- Some fallback questions are generic rather than deeply contextualized to the requested subject.
- Lesson content is curated for selected areas, with generic fallback scaffolds for other prerequisites.
- The 70% mastery threshold is a fixed rule, not a validated measure of long-term student mastery.
- The application does not yet establish whether a student has retained knowledge over an extended period.

An assessment coverage notice helps communicate when some prerequisites could not be assessed.

## 5. Technology Stack

- Python
- Flask
- SQLite
- HTML
- CSS
- Jinja templates
- Python `unittest` framework

## 6. Requirements

- Python 3.10 or newer.
- VS Code or another Python-compatible editor.
- Flask dependencies listed in `requirements.txt`.
- Internet access for initial package installation and optional external fonts.

## 7. Run on Windows

1. Open the `personalized_learning_platform` folder in VS Code.
2. Open **Terminal → New Terminal**.
3. Create a virtual environment:

   ```powershell
   python -m venv .venv
   ```

4. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, use Command Prompt:

   ```cmd
   .venv\Scripts\activate.bat
   ```

5. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

6. Start the application:

   ```powershell
   python app.py
   ```

7. Open the following address in your browser:

   `http://127.0.0.1:5000`

8. Submit a learning request to begin using LearnLoop.

9. Stop the development server with `Ctrl + C`.

## 8. Run on macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

## 9. Automated Testing

LearnLoop includes automated tests covering its major application components.

Run the complete test suite from the project directory:

```bash
python -m unittest discover -s tests -v
```

The current verified result during the December 6, 2026 development session was:

**71 tests passed.**

The test suite includes coverage for:
- Application routes and request handling.
- Learning-request analysis.
- Prerequisite identification.
- Diagnostic question generation and evaluation.
- Recommendation logic.
- Lesson and learning-path generation.

## 10. Database and Persistence

LearnLoop uses SQLite for local data storage.

The database file is:

`learning_data.db`

It is created automatically by the application.

The application stores learning requests and associated learner, assessment, and learning activity records. Assessment results and prerequisite coverage information are used by subsequent application stages.

The database is local to the installation. Data is not automatically synchronized across devices.

## 11. Privacy and Deployment Considerations

- The current prototype does not implement a full account and authentication system.
- Learning requests are scoped to the current browser session.
- Avoid entering sensitive personal information.
- The built-in Flask server is intended for local development.
- Before public deployment, configure a strong `LEARNLOOP_SECRET`, use a production WSGI server and HTTPS, and implement appropriate authentication, rate limiting, CSRF protection, data-retention controls, and privacy disclosures.

Deleting `learning_data.db` permanently deletes the locally stored application records. Stop the application before deleting the database.

## 12. Project Structure

```text
personalized_learning_platform/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── learnloop/
│   ├── __init__.py
│   ├── schemas.py
│   ├── analyzer.py
│   ├── mock_provider.py
│   ├── prerequisites.py
│   ├── assessment.py
│   ├── recommendations.py
│   └── lesson_engine.py
│
├── static/
│   └── style.css
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── request_received.html
│   ├── my_requests.html
│   ├── assessment.html
│   ├── assessment_results.html
│   ├── assessment_unavailable.html
│   ├── learning_path.html
│   ├── lesson.html
│   ├── practice.html
│   ├── practice_results.html
│   ├── feedback.html
│   ├── progress.html
│   └── unsupported.html
│
└── tests/
    ├── __init__.py
    ├── test_app.py
    ├── test_analyzer.py
    ├── test_assessment.py
    ├── test_lesson_engine.py
    ├── test_mock_provider.py
    ├── test_prerequisites.py
    └── test_recommendations.py
```

---

**LearnLoop is an evolving educational software prototype. Its central engineering goal is to move beyond stateless question answering toward a structured learning workflow that identifies prerequisites, evaluates available evidence of understanding, and guides students toward areas requiring further study.**