
from learnloop.schemas import LearningPlan, StudentProfile
from learnloop.prerequisites import identify_prerequisites


def generate_mock_plan(profile: StudentProfile) -> LearningPlan:
    """
    Generate a simulated, rule-based personalized learning plan.
    This is not a real AI-generated plan.
    """

    topic = profile.topic
    prerequisites = identify_prerequisites(
        subject=profile.subject,
        topic=topic
    )

    learning_stages = []

    # Stage 1: Connect existing knowledge.
    if profile.known_background:
        background = ", ".join(profile.known_background)
        learning_stages.append(
            f"Stage 1: Connect your existing knowledge of {background} "
            f"to {topic}."
        )
    else:
        learning_stages.append(
            f"Stage 1: Build the foundational knowledge needed for {topic}."
        )

    # Stage 2: Address knowledge gaps.
    if profile.knowledge_gaps:
        gaps = ", ".join(profile.knowledge_gaps)
        learning_stages.append(
            f"Stage 2: Strengthen your understanding of {gaps}."
        )
    else:
        learning_stages.append(
            f"Stage 2: Review the essential concepts of {topic}."
        )

    objective = profile.learning_objective.casefold()

    # Stage 3: Conceptual understanding.
    if "concept" in objective or "understand" in objective:
        learning_stages.append(
            f"Stage {len(learning_stages) + 1}: "
            f"Understand the core concepts of {topic} "
            "through step-by-step explanations."
        )

    # Include numerical problem-solving when requested.
    if any(word in objective for word in ["numerical", "problem-solving"]):
        learning_stages.append(
            f"Stage {len(learning_stages) + 1}: "
            f"Study worked numerical examples related to {topic}."
        )

    # Practice and assessment.
    learning_stages.append(
        f"Stage {len(learning_stages) + 1}: "
        f"Apply {topic} to progressively challenging problems."
    )

    learning_stages.append(
        f"Stage {len(learning_stages) + 1}: "
        f"Complete an assessment on {topic} and identify remaining gaps."
    )

    return LearningPlan(
        prerequisites=prerequisites,
        starting_level="Needs assessment",
        learning_stages=learning_stages,
        estimated_difficulty="To be assessed"
    )
