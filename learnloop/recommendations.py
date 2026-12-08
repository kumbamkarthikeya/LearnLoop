from dataclasses import dataclass, field

from learnloop.assessment import AssessmentResult


@dataclass
class RecommendationResult:
    mastered_prerequisites: list[str] = field(default_factory=list)
    review_prerequisites: list[str] = field(default_factory=list)
    recommended_next_steps: list[str] = field(default_factory=list)


def generate_adaptive_recommendations(
    assessment: AssessmentResult
) -> RecommendationResult:

    if not isinstance(assessment, AssessmentResult):
        raise ValueError("A valid assessment result is required.")

    mastered = []
    review = []

    for prerequisite, score in assessment.prerequisite_scores.items():

        if score >= 70:
            mastered.append(prerequisite)
        else:
            review.append(prerequisite)

    review.sort(
        key=lambda prerequisite: assessment.prerequisite_scores[prerequisite]
    )

    next_steps = []

    for prerequisite in review:
        next_steps.append(
            f"Review and strengthen {prerequisite} before progressing."
        )

    if not review:
        next_steps.append(
            "All assessed prerequisites are sufficiently understood. "
            "Proceed to the main topic."
        )

    return RecommendationResult(
        mastered_prerequisites=mastered,
        review_prerequisites=review,
        recommended_next_steps=next_steps
    )
