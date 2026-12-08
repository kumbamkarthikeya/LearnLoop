from learnloop.schemas import AnalysisResult, StudentProfile
from learnloop.mock_provider import generate_mock_plan



def extract_known_background(request_text: str) -> list[str]:
    """
    Extract explicitly stated background knowledge.

    Uses keyword rules and positive knowledge indicators.
    This is rule-based extraction, not AI reasoning.
    """

    if not isinstance(request_text, str):
        return []

    text = " ".join(request_text.casefold().split())

    background_rules = {
        "Basic chemistry": [
            "basic chemistry",
            "chemistry basics",
        ],
        "Basic mathematics": [
            "basic mathematics",
            "basic maths",
            "basic math",
        ],
        "Algebra": ["algebra"],
        "Calculus": ["calculus"],
        "Basic physics": [
            "basic physics",
            "physics basics",
        ],
        "Programming": [
            "programming",
            "coding",
        ],
        "Python": ["python"],
        "Basic biology": [
            "basic biology",
            "biology basics",
        ],
        "Statistics": ["statistics"],
        "Probability": ["probability"],
        "Geometry": ["geometry"],
        "Linear algebra": ["linear algebra"],
        "Java": ["java"],
        "SQL": ["sql"],
    }

    positive_indicators = [
        "know",
        "understand",
        "studied",
        "have studied",
        "familiar with",
        "am familiar with",
        "background in",
        "comfortable with",
        "have experience with",
    ]

    negative_indicators = [
        "don't know",
        "do not know",
        "dont know",
        "don't understand",
        "do not understand",
        "not familiar with",
        "never studied",
        "no knowledge of",
        "little knowledge of",
        "limited knowledge of",
        "struggle with",
        "difficulty with",
    ]

    known = []

    for knowledge, phrases in background_rules.items():
        for phrase in phrases:
            position = text.find(phrase)

            if position == -1:
                continue

            preceding_text = text[max(0, position - 65):position]

            is_positive = any(
                indicator in preceding_text
                for indicator in positive_indicators
            )

            is_negative = any(
                indicator in preceding_text
                for indicator in negative_indicators
            )

            if is_positive and not is_negative:
                known.append(knowledge)
                break

    return known


def extract_knowledge_gaps(request_text: str) -> list[str]:
    """
    Identify explicitly stated learning difficulties.

    Uses reusable keyword patterns across multiple subjects.
    This is rule-based extraction, not semantic AI reasoning.
    """

    if not isinstance(request_text, str):
        return []

    text = " ".join(request_text.casefold().split())

    gap_rules = {
        "Thermodynamic concepts": [
            "thermodynamic concepts",
            "thermodynamics",
        ],
        "Algebra": ["algebra"],
        "Calculus": ["calculus"],
        "Probability": ["probability"],
        "Statistics": ["statistics"],
        "Geometry": ["geometry"],
        "Programming": [
            "programming",
            "coding",
        ],
        "Python": ["python"],
        "Basic physics concepts": [
            "physics concepts",
            "basic physics",
        ],
        "Basic chemistry": [
            "basic chemistry",
        ],
        "Basic biology": [
            "basic biology",
        ],
        "Linear algebra": ["linear algebra"],
    }

    gap_indicators = [
        "struggle with",
        "find",
        "difficulty with",
        "have difficulty with",
        "limited knowledge of",
        "limited understanding of",
        "little knowledge of",
        "no knowledge of",
        "not familiar with",
        "weak in",
        "need help with",
        "don't understand",
        "do not understand",
    ]

    gaps = []

    for gap, phrases in gap_rules.items():
        for phrase in phrases:
            for indicator in gap_indicators:
                if indicator == "find":
                    pattern = f"find {phrase} difficult"
                else:
                    pattern = f"{indicator} {phrase}"

                if pattern in text:
                    gaps.append(gap)
                    break

            if gap in gaps:
                break

    return gaps


def extract_learning_objective(request_text: str) -> str:
    """
    Identify multiple learning objectives using keyword rules.

    Supports conceptual, numerical, examination, practical,
    project-development, and revision objectives.

    This is rule-based classification, not AI reasoning.
    """

    if not isinstance(request_text, str) or not request_text.strip():
        return "General learning"

    text = " ".join(request_text.casefold().split())
    objectives = []

    # 1. Conceptual understanding
    conceptual_phrases = [
        "understand",
        "learn the concepts",
        "conceptual understanding",
        "explain the concepts",
        "understand the theory",
        "understand how",
        "understand why",
    ]

    if any(phrase in text for phrase in conceptual_phrases):
        objectives.append("Conceptual understanding")

    # 2. Numerical problem-solving
    numerical_phrases = [
        "solve numerical problems",
        "solve numericals",
        "practice numerical problems",
        "practise numerical problems",
        "worked numerical examples",
        "worked numerical problems",
        "practise worked numerical examples",
        "practice worked numerical examples",
        "solve problems independently",
    ]

    if any(phrase in text for phrase in numerical_phrases):
        if (
            "solve numerical problems" in text
            or "solve numericals" in text
        ):
            objectives.append("Solve numerical problems")
        else:
            objectives.append("Numerical problem-solving")

    # 3. Examination preparation
    exam_phrases = [
        "prepare for my exam",
        "exam preparation",
        "prepare for semester exam",
        "prepare for an examination",
        "prepare for exams",
        "exam practice",
        "examination preparation",
    ]

    if any(phrase in text for phrase in exam_phrases):
        objectives.append("Exam preparation")

    # 4. Practical application
    practical_phrases = [
        "practical application",
        "engineering problems",
        "real-world applications",
        "apply this knowledge",
        "apply what i learn",
        "practical implementation",
        "hands-on application",
    ]

    if any(phrase in text for phrase in practical_phrases):
        objectives.append("Practical application")

    # 5. Project development
    project_phrases = [
        "build a project",
        "develop a project",
        "create a project",
        "build a prototype",
        "develop a prototype",
        "project development",
    ]

    if any(phrase in text for phrase in project_phrases):
        objectives.append("Project development")

    # 6. Revision and reinforcement
    revision_phrases = [
        "revise the topic",
        "revise this topic",
        "revision",
        "refresh my knowledge",
        "reinforce my understanding",
        "review the concepts",
    ]

    if any(phrase in text for phrase in revision_phrases):
        objectives.append("Revision and reinforcement")

    if not objectives:
        return "General learning"

    return "; ".join(objectives)

def analyze_request(request: dict) -> AnalysisResult:
    """
    Convert a saved learning request into a student profile
    and a simulated learning plan.
    """

    required_fields = [
        "education_level",
        "subject",
        "topic",
        "request_text"
    ]

    for field in required_fields:
        if not request.get(field):
            raise ValueError(f"Missing required field: {field}")

    request_text = request["request_text"].strip()

    profile = StudentProfile(
        education_level=request["education_level"].strip(),
        stream=(request.get("stream") or "Not specified").strip(),
        subject=request["subject"].strip(),
        topic=request["topic"].strip(),
        learning_objective=extract_learning_objective(request_text),
        known_background=extract_known_background(request_text),
        knowledge_gaps=extract_knowledge_gaps(request_text)
    )

    plan = generate_mock_plan(profile)

    return AnalysisResult(
        profile=profile,
        plan=plan,
        provider="mock",
        analysis_status="simulated"
    )
