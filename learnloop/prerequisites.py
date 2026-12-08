
def normalize_text(value: str) -> str:
    """Normalize text for consistent rule-based matching."""

    if not isinstance(value, str):
        return ""

    return " ".join(
        value.casefold().replace("&", " and ").split()
    )


def identify_subject_family(subject: str) -> str:
    """
    Identify a broad subject family using keyword rules.

    This is rule-based classification, not AI reasoning.
    """

    subject = normalize_text(subject)

    if any(term in subject for term in [
        "physics",
        "physical science"
    ]):
        return "physics"

    if "chemistry" in subject:
        return "chemistry"

    if any(term in subject for term in [
        "mathematics",
        "maths",
        "math"
    ]):
        return "mathematics"

    if any(term in subject for term in [
        "programming",
        "computer science"
    ]):
        return "programming"

    if any(term in subject for term in [
        "biology",
        "life science"
    ]):
        return "biology"

    return "other"


def identify_prerequisites(subject: str, topic: str) -> list[str]:
    """
    Identify foundational concepts required for a topic.

    Uses predefined subject and topic-family rules.
    It does not use AI reasoning or claim universal topic coverage.
    """

    subject_text = normalize_text(subject)
    topic_text = normalize_text(topic)

    subject_family = identify_subject_family(subject_text)

    # Physics: First Law of Thermodynamics
    if (
        subject_family == "physics"
        and "first law" in topic_text
        and "thermodynamics" in topic_text
    ):
        return [
            "Units and measurements",
            "Algebra fundamentals",
            "Basic physics concepts",
            "Thermodynamic terminology"
        ]

    # Chemical Thermodynamics
    if (
        "thermodynamics" in topic_text
        and (
            "chemical" in topic_text
            or subject_family == "chemistry"
        )
    ):
        return [
            "Basic chemistry",
            "Units and measurements",
            "Algebra fundamentals",
            "Thermodynamic terminology"
        ]

    # General Chemistry
    if subject_family == "chemistry":
        return [
            "Basic chemistry",
            "Units and measurements",
            "Basic mathematical skills"
        ]

    # Programming and Computer Science
    if subject_family == "programming":
        return [
            "Computational thinking",
            "Basic logical reasoning",
            "Fundamental programming concepts"
        ]

    # Mathematics: Linear Algebra
    if (
        subject_family == "mathematics"
        and "linear algebra" in topic_text
    ):
        return [
            "Foundational concepts of Mathematics",
            "Basic terminology related to Linear Algebra",
            "Relevant mathematical or conceptual skills"
        ]

    # General Mathematics topics
    if subject_family == "mathematics":
        return [
            "Foundational concepts of Mathematics",
            "Basic mathematical skills",
            "Relevant mathematical or conceptual skills"
        ]

    # Physics: Quantum Mechanics
    if (
        subject_family == "physics"
        and "quantum mechanics" in topic_text
    ):
        return [
            "Foundational concepts of Physics",
            "Basic terminology related to Quantum Mechanics",
            "Relevant mathematical or conceptual skills"
        ]

    # Physics: Thermodynamics
    if (
        subject_family == "physics"
        and "thermodynamics" in topic_text
    ):
        return [
            "Foundational concepts of Physics",
            "Units and measurements",
            "Algebra fundamentals",
            "Basic physics concepts",
            "Thermodynamic terminology"
        ]

    # General Physics topics
    if subject_family == "physics":
        return [
            "Foundational concepts of Physics",
            "Basic physics concepts",
            "Units and measurements",
            "Relevant mathematical or conceptual skills"
        ]

    # Generic fallback for unsupported subjects
    subject_label = subject_text.title() or "Unspecified Subject"
    topic_label = topic_text.title() or "Unspecified Topic"

    return [
        f"Foundational concepts of {subject_label}",
        f"Basic terminology related to {topic_label}",
        "Relevant mathematical or conceptual skills"
    ]