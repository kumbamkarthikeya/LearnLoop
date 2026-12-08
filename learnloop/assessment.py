
from dataclasses import dataclass, field


@dataclass
class DiagnosticQuestion:
    prerequisite: str
    question: str
    options: list[str] = field(default_factory=list)
    correct_answer: str = ""
    explanation: str = ""


@dataclass
class AssessmentResult:
    correct_count: int
    total_questions: int
    score_percentage: float
    prerequisite_scores: dict[str, float]
    needs_improvement: list[str]


def generate_diagnostic_questions(
    prerequisites: list[str],
    topic: str | None = None
) -> list[DiagnosticQuestion]:
    """
    Generate two simulated diagnostic questions
    for each prerequisite.
    """

    if not prerequisites:
        raise ValueError("Prerequisites cannot be empty.")
    
    question_bank = {
                "Foundational concepts of Mathematics": [
            DiagnosticQuestion(
                prerequisite="Foundational concepts of Mathematics",
                question="What is the value of 4 + 3 × 2?",
                options=["14", "10", "11", "12"],
                correct_answer="10",
                explanation=(
                    "Multiplication comes before addition: "
                    "4 + (3 × 2) = 10."
                )
            ),
            DiagnosticQuestion(
                prerequisite="Foundational concepts of Mathematics",
                question="What is the square root of 81?",
                options=["7", "8", "9", "10"],
                correct_answer="9",
                explanation="9 × 9 = 81."
            )
        ],

        "Basic terminology related to Linear Algebra": [
            DiagnosticQuestion(
                prerequisite="Basic terminology related to Linear Algebra",
                question="What is a matrix?",
                options=[
                    "A rectangular arrangement of numbers",
                    "A single mathematical constant",
                    "A type of geometric angle",
                    "A mathematical inequality"
                ],
                correct_answer="A rectangular arrangement of numbers",
                explanation=(
                    "A matrix is a rectangular arrangement of "
                    "numbers or other mathematical elements."
                )
            ),
            DiagnosticQuestion(
                prerequisite="Basic terminology related to Linear Algebra",
                question="What is a vector commonly used to represent?",
                options=[
                    "A quantity with magnitude and direction",
                    "Only a temperature",
                    "Only a scalar number",
                    "A chemical reaction"
                ],
                correct_answer="A quantity with magnitude and direction",
                explanation=(
                    "A vector represents a quantity with magnitude "
                    "and direction."
                )
            )
        ],
        "Foundational concepts of Physics": [
            DiagnosticQuestion(
                prerequisite="Foundational concepts of Physics",
                question="Which of the following is a fundamental physical quantity?",
                options=["Force", "Energy", "Length", "Pressure"],
                correct_answer="Length",
                explanation=(
                    "Length is an SI base quantity. Force, energy and "
                    "pressure are derived quantities."
                )
            ),
            DiagnosticQuestion(
                prerequisite="Foundational concepts of Physics",
                question="What is the SI unit of energy?",
                options=["Newton", "Joule", "Watt", "Pascal"],
                correct_answer="Joule",
                explanation=(
                    "The joule (J) is the SI derived unit of energy."
                )
            )
        ],
                "Basic terminology related to Quantum Mechanics": [
            DiagnosticQuestion(
                prerequisite="Basic terminology related to Quantum Mechanics",
                question="What does a wave function represent in quantum mechanics?",
                options=[
                    "The exact classical path of a particle",
                    "The quantum state of a system",
                    "The temperature of a particle",
                    "The mass of an atom"
                ],
                correct_answer="The quantum state of a system",
                explanation=(
                    "A wave function mathematically describes the "
                    "quantum state of a system."
                )
            ),
            DiagnosticQuestion(
                prerequisite="Basic terminology related to Quantum Mechanics",
                question="What is a photon?",
                options=[
                    "A particle of light",
                    "A type of proton",
                    "A unit of electric current",
                    "A type of chemical bond"
                ],
                correct_answer="A particle of light",
                explanation=(
                    "A photon is the quantum of electromagnetic radiation."
                )
            )
        ],

        "Relevant mathematical or conceptual skills": [
            DiagnosticQuestion(
                prerequisite="Relevant mathematical or conceptual skills",
                question="What is the square of 5?",
                options=["10", "15", "20", "25"],
                correct_answer="25",
                explanation="5 squared means 5 multiplied by 5, which equals 25."
            ),
            DiagnosticQuestion(
                prerequisite="Relevant mathematical or conceptual skills",
                question="If y = 2x and x = 3, what is y?",
                options=["3", "5", "6", "9"],
                correct_answer="6",
                explanation="Substituting x = 3 gives y = 2 × 3 = 6."
            )
        ],
                "Basic mathematical skills": [
            DiagnosticQuestion(
                prerequisite="Basic mathematical skills",
                question="If 3x = 15, what is the value of x?",
                options=["3", "5", "12", "18"],
                correct_answer="5",
                explanation="Dividing both sides of 3x = 15 by 3 gives x = 5."
            ),
            DiagnosticQuestion(
                prerequisite="Basic mathematical skills",
                question="What is 20% of 150?",
                options=["15", "20", "30", "45"],
                correct_answer="30",
                explanation="20% of 150 is (20 / 100) × 150 = 30."
            )
        ],
                "Basic chemistry": [
            DiagnosticQuestion(
                prerequisite="Basic chemistry",
                question="What is the SI unit of amount of substance?",
                options=["Kilogram", "Mole", "Kelvin", "Pascal"],
                correct_answer="Mole",
                explanation=(
                    "The mole is the SI unit of amount of substance."
                )
            ),
            DiagnosticQuestion(
                prerequisite="Basic chemistry",
                question="What does a chemical equation represent?",
                options=[
                    "A physical measurement",
                    "A chemical reaction",
                    "A temperature scale",
                    "A mathematical graph"
                ],
                correct_answer="A chemical reaction",
                explanation=(
                    "A chemical equation represents reactants "
                    "changing into products."
                )
            )
        ],
        "Units and measurements": [
            DiagnosticQuestion(
                prerequisite="Units and measurements",
                question="What is the SI unit of temperature?",
                options=["Celsius", "Kelvin", "Joule", "Newton"],
                correct_answer="Kelvin",
                explanation=(
                    "The kelvin (K) is the SI base unit of "
                    "thermodynamic temperature."
                )
            ),
            DiagnosticQuestion(
                prerequisite="Units and measurements",
                question="How many metres are in one kilometre?",
                options=["10", "100", "1000", "10000"],
                correct_answer="1000",
                explanation=(
                    "One kilometre equals 1000 metres."
                )
            )
        ],

        "Algebra fundamentals": [
            DiagnosticQuestion(
                prerequisite="Algebra fundamentals",
                question="If x + 5 = 12, what is x?",
                options=["5", "7", "12", "17"],
                correct_answer="7",
                explanation=(
                    "Subtracting 5 from both sides gives x = 7."
                )
            ),
            DiagnosticQuestion(
                prerequisite="Algebra fundamentals",
                question="What is the value of 3x when x = 4?",
                options=["7", "12", "16", "24"],
                correct_answer="12",
                explanation=(
                    "Substitute x = 4: 3 × 4 = 12."
                )
            )
        ],

        "Basic physics concepts": [
            DiagnosticQuestion(
                prerequisite="Basic physics concepts",
                question="What is the SI unit of energy?",
                options=["Newton", "Joule", "Watt", "Pascal"],
                correct_answer="Joule",
                explanation=(
                    "The joule is the SI unit of energy."
                )
            ),
            DiagnosticQuestion(
                prerequisite="Basic physics concepts",
                question=(
                    "According to the law of conservation of energy, "
                    "what happens to total energy in an isolated system?"
                ),
                options=[
                    "It is always increasing",
                    "It is always decreasing",
                    "It remains constant",
                    "It becomes zero"
                ],
                correct_answer="It remains constant",
                explanation=(
                    "Energy can change form, but the total energy "
                    "of an isolated system remains constant."
                )
            )
        ],

        "Thermodynamic terminology": [
            DiagnosticQuestion(
                prerequisite="Thermodynamic terminology",
                question="What does a system mean in thermodynamics?",
                options=[
                    "The part selected for study",
                    "The entire universe",
                    "Only the surroundings",
                    "A chemical element"
                ],
                correct_answer="The part selected for study",
                explanation=(
                    "A thermodynamic system is the part of the "
                    "universe selected for investigation."
                )
            ),
            DiagnosticQuestion(
                prerequisite="Thermodynamic terminology",
                question="What is the SI unit of energy?",
                options=["Watt", "Joule", "Pascal", "Kelvin"],
                correct_answer="Joule",
                explanation=(
                    "The joule is the SI unit of energy."
                )
            )
        ]
    }
    topic_question_bank = {}

    if topic and "exoplanet" in topic.casefold():

        topic_question_bank = {
            "Foundational concepts of Exoplanet Detection": [
                DiagnosticQuestion(
                    prerequisite="Foundational concepts of Exoplanet Detection",
                    question="What is an exoplanet?",
                    options=[
                        "A planet orbiting a star outside our solar system",
                        "A moon orbiting Earth",
                        "A star that has stopped producing light",
                        "A planet located inside the Sun"
                    ],
                    correct_answer="A planet orbiting a star outside our solar system",
                    explanation=(
                        "An exoplanet is a planet orbiting a star "
                        "other than our Sun."
                    )
                ),
                DiagnosticQuestion(
                    prerequisite="Foundational concepts of Exoplanet Detection",
                    question=(
                        "What happens to a star's observed brightness "
                        "when a planet passes in front of it?"
                    ),
                    options=[
                        "It decreases slightly",
                        "It increases permanently",
                        "It becomes zero",
                        "It remains exactly unchanged"
                    ],
                    correct_answer="It decreases slightly",
                    explanation=(
                        "During a planetary transit, the planet blocks "
                        "a small fraction of the star's observed light."
                    )
                )
            ],

            "Basic terminology related to Exoplanet Detection": [
                DiagnosticQuestion(
                    prerequisite="Basic terminology related to Exoplanet Detection",
                    question="What is a planetary transit?",
                    options=[
                        "A planet passing in front of its star from our viewpoint",
                        "A planet changing its chemical composition",
                        "A star becoming a planet",
                        "A planet permanently leaving its orbit"
                    ],
                    correct_answer="A planet passing in front of its star from our viewpoint",
                    explanation=(
                        "A transit occurs when a planet crosses the "
                        "visible disk of its star from the observer's viewpoint."
                    )
                ),
                DiagnosticQuestion(
                    prerequisite="Basic terminology related to Exoplanet Detection",
                    question="What does the radial-velocity method measure?",
                    options=[
                        "Changes in a star's motion along our line of sight",
                        "The temperature of a planet's surface directly",
                        "The colour of an entire galaxy",
                        "The distance between two moons"
                    ],
                    correct_answer="Changes in a star's motion along our line of sight",
                    explanation=(
                        "A planet's gravitational influence can cause "
                        "its star to move slightly, detectable through "
                        "changes in the star's spectral lines."
                    )
                )
            ],

            "Relevant mathematical or conceptual skills": [
                DiagnosticQuestion(
                    prerequisite="Relevant mathematical or conceptual skills",
                    question=(
                        "A star's observed brightness decreases from "
                        "1000 units to 990 units during a transit. "
                        "What is the percentage decrease?"
                    ),
                    options=["0.1%", "1%", "10%", "99%"],
                    correct_answer="1%",
                    explanation=(
                        "The decrease is 10 units. "
                        "(10 / 1000) × 100 = 1%."
                    )
                ),
                DiagnosticQuestion(
                    prerequisite="Relevant mathematical or conceptual skills",
                    question=(
                        "Successive transits of the same planet occur "
                        "12 days apart. What is its estimated orbital period?"
                    ),
                    options=[
                        "6 days",
                        "12 days",
                        "24 days",
                        "36 days"
                    ],
                    correct_answer="12 days",
                    explanation=(
                        "The interval between successive transits "
                        "of the same planet estimates its orbital period."
                    )
                )
            ]
        }
    questions = []

    for prerequisite in prerequisites:
        matching_questions = topic_question_bank.get(prerequisite)

        if matching_questions is None:
            matching_questions = question_bank.get(prerequisite)

        if matching_questions is None:
            continue

        questions.extend(matching_questions)

    if not questions:
        raise ValueError(
            "No diagnostic questions are available "
            "for the supplied prerequisites."
        )

    return questions

def evaluate_answers(
    questions: list[DiagnosticQuestion],
    answers: list[str]
) -> AssessmentResult:
    """
    Evaluate student answers and calculate overall
    and prerequisite-specific performance.
    """

    if not questions:
        raise ValueError("Questions cannot be empty.")

    if len(questions) != len(answers):
        raise ValueError(
            "The number of answers must match the number of questions."
        )

    correct_count = 0
    prerequisite_results = {}

    for question, answer in zip(questions, answers):

        is_correct = (
            isinstance(answer, str)
            and answer.strip().casefold()
            == question.correct_answer.strip().casefold()
        )

        if question.prerequisite not in prerequisite_results:
            prerequisite_results[question.prerequisite] = {
                "correct": 0,
                "total": 0
            }

        prerequisite_results[question.prerequisite]["total"] += 1

        if is_correct:
            correct_count += 1
            prerequisite_results[question.prerequisite]["correct"] += 1

    total_questions = len(questions)

    score_percentage = round(
        (correct_count / total_questions) * 100,
        1
    )

    prerequisite_scores = {}
    needs_improvement = []

    for prerequisite, result in prerequisite_results.items():

        score = round(
            (result["correct"] / result["total"]) * 100,
            1
        )

        prerequisite_scores[prerequisite] = score

        if score < 70:
            needs_improvement.append(prerequisite)

    return AssessmentResult(
        correct_count=correct_count,
        total_questions=total_questions,
        score_percentage=score_percentage,
        prerequisite_scores=prerequisite_scores,
        needs_improvement=needs_improvement
    )
