
from dataclasses import dataclass, field


@dataclass
class PersonalizedLesson:
    prerequisite: str
    score: float
    objective: str
    explanation: str
    concepts: list[tuple[str, str]] = field(default_factory=list)
    examples: list[tuple[str, str]] = field(default_factory=list)
    content_source: str = "curated"


@dataclass
class PersonalizedLearningPath:
    topic: str
    lessons: list[PersonalizedLesson] = field(default_factory=list)
    mastered_prerequisites: list[str] = field(default_factory=list)
    unassessed_prerequisites: list[str] = field(default_factory=list)
    next_stage: str = ""
    provider: str = "mock"
    status: str = "simulated"


LESSON_CONTENT = {
        "Relevant mathematical or conceptual skills": {
        "objective": "Build the mathematical and reasoning skills needed to study a new subject.",
        "explanation": (
            "Many technical subjects require students to interpret "
            "symbols, recognize relationships, follow logical steps "
            "and solve problems systematically."
        ),
        "concepts": [
            (
                "Mathematical notation",
                "Understand how symbols represent quantities, variables "
                "and relationships."
            ),
            (
                "Logical reasoning",
                "Use given information and valid steps to reach a conclusion."
            ),
            (
                "Problem solving",
                "Break a complex problem into smaller, manageable steps."
            )
        ],
        "examples": [
            (
                "Variables",
                "In the expression 2x + 3, x represents an unknown value."
            ),
            (
                "Relationships",
                "If y = 2x, doubling x also doubles y."
            )
        ]
    },
        "Foundational concepts of Mathematics": {
        "objective": "Understand the core mathematical ideas needed for further study.",
        "explanation": (
            "Mathematics studies quantities, structures, patterns "
            "and relationships. Foundational knowledge helps students "
            "understand more advanced topics."
        ),
        "concepts": [
            (
                "Numbers and operations",
                "Understand numbers and the basic operations of addition, "
                "subtraction, multiplication and division."
            ),
            (
                "Variables and expressions",
                "Use symbols to represent unknown quantities and "
                "relationships."
            ),
            (
                "Equations",
                "Understand that an equation states that two expressions "
                "have equal values."
            )
        ],
        "examples": [
            (
                "Algebraic expression",
                "The expression 3x + 5 represents a quantity depending on x."
            ),
            (
                "Simple equation",
                "The equation x + 4 = 9 has the solution x = 5."
            )
        ]
    },
        "Basic terminology related to Linear Algebra": {
        "objective": "Understand the fundamental terms used in linear algebra.",
        "explanation": (
            "Linear algebra studies vectors, matrices and linear "
            "relationships. These concepts are widely used in science, "
            "engineering, computing and data analysis."
        ),
        "concepts": [
            (
                "Scalar",
                "A scalar is a single numerical value."
            ),
            (
                "Vector",
                "A vector is an ordered collection of values that "
                "can represent magnitude and direction."
            ),
            (
                "Matrix",
                "A matrix is a rectangular arrangement of numbers "
                "organized into rows and columns."
            ),
            (
                "Linear equation",
                "A linear equation is an equation in which variables "
                "have a maximum power of one."
            )
        ],
        "examples": [
            (
                "Vector",
                "The ordered pair (2, 3) represents a vector in "
                "two-dimensional space."
            ),
            (
                "Matrix",
                "The arrangement [[1, 2], [3, 4]] is a 2 by 2 matrix."
            )
        ]
    },
        "Basic mathematical skills": {
        "objective": "Develop basic mathematical skills used in scientific subjects.",
        "explanation": (
            "Scientific learning often requires numerical calculations, "
            "unit conversions, ratios and interpretation of simple "
            "mathematical relationships."
        ),
        "concepts": [
            (
                "Fractions and decimals",
                "Represent parts of a whole and perform basic calculations."
            ),
            (
                "Ratios and proportions",
                "Compare quantities and understand proportional relationships."
            ),
            (
                "Unit conversion",
                "Convert measurements between compatible units."
            )
        ],
        "examples": [
            (
                "Ratio",
                "A ratio of 2:1 means one quantity is twice the other."
            ),
            (
                "Unit conversion",
                "One kilometre is equal to 1000 metres."
            )
        ]
    },
        "Basic terminology related to Quantum Mechanics": {
        "objective": "Understand the fundamental terminology used in quantum mechanics.",
        "explanation": (
            "Quantum mechanics describes physical systems at atomic "
            "and subatomic scales. It uses concepts such as wave functions, "
            "quantization, probability and measurement."
        ),
        "concepts": [
            (
                "Wave function",
                "A wave function is a mathematical description of the "
                "quantum state of a system."
            ),
            (
                "Quantization",
                "Some physical quantities, such as the energy of an "
                "electron in an atom, can take only specific allowed values."
            ),
            (
                "Probability",
                "Quantum mechanics uses probabilities to predict "
                "possible outcomes of measurements."
            )
        ],
        "examples": [
            (
                "Photon",
                "A photon is a quantum of electromagnetic radiation."
            ),
            (
                "Atomic energy levels",
                "Electrons in an atom occupy allowed energy levels "
                "rather than arbitrary energy values."
            )
        ]
    },
    "Basic chemistry": {
        "objective": "Understand the basic chemical ideas needed for thermodynamics.",
        "explanation": (
            "Chemical thermodynamics studies energy changes during physical "
            "and chemical processes. Before studying these changes, understand "
            "atoms, molecules, chemical reactions and the mole."
        ),
        "concepts": [
            (
                "Atoms and molecules",
                "Atoms are the basic units of elements. Molecules consist "
                "of two or more atoms chemically bonded together."
            ),
            (
                "Chemical reactions",
                "A chemical reaction rearranges atoms to form new substances. "
                "Atoms are conserved in a balanced chemical equation."
            ),
            (
                "The mole",
                "One mole contains approximately 6.022 × 10²³ elementary entities."
            )
        ],
        "examples": [
            (
                "Water formation",
                "2H₂ + O₂ → 2H₂O. Four hydrogen atoms and two oxygen atoms "
                "are present on each side of the balanced equation."
            ),
            (
                "Mole concept",
                "One mole of oxygen molecules contains approximately "
                "6.022 × 10²³ oxygen molecules."
            )
        ]
    },
        "Foundational concepts of Physics": {
        "objective": "Understand the fundamental physical ideas needed to study advanced physics.",
        "explanation": (
            "Physics describes natural phenomena through measurable "
            "quantities, mathematical relationships and physical laws. "
            "Understanding motion, forces, energy and measurement provides "
            "a foundation for advanced topics."
        ),
        "concepts": [
            (
                "Physical quantities",
                "Physical quantities are measurable properties such as "
                "length, mass, time and energy."
            ),
            (
                "Motion and forces",
                "Motion describes changes in position over time. Forces "
                "can change an object's motion."
            ),
            (
                "Energy",
                "Energy is a physical quantity that can be transferred "
                "or transformed between different forms."
            )
        ],
        "examples": [
            (
                "Measuring motion",
                "If an object travels 20 metres in 4 seconds, its average "
                "speed is 20 / 4 = 5 metres per second."
            ),
            (
                "Energy transformation",
                "A falling object converts gravitational potential energy "
                "into kinetic energy."
            )
        ]
    },
    "Units and measurements": {
        "objective": "Work confidently with physical quantities and units.",
        "explanation": (
            "Thermodynamics uses measurable quantities such as energy, "
            "temperature, pressure and volume. Correct units and conversions "
            "are essential when applying physical equations."
        ),
        "concepts": [
            (
                "SI units",
                "Energy is measured in joules (J), temperature in kelvin (K), "
                "pressure in pascals (Pa) and volume in cubic metres (m³)."
            ),
            (
                "Unit conversion",
                "Convert quantities into compatible units before substituting "
                "them into an equation."
            ),
            (
                "Temperature scales",
                "Temperature in kelvin is related to Celsius by "
                "K = °C + 273.15."
            )
        ],
        "examples": [
            (
                "Temperature conversion",
                "Convert 27 °C to kelvin: T = 27 + 273.15 = 300.15 K."
            ),
            (
                "Energy conversion",
                "1 kJ = 1000 J. Therefore, 2.5 kJ = 2500 J."
            )
        ]
    },

    "Algebra fundamentals": {
        "objective": "Rearrange equations and solve for unknown quantities.",
        "explanation": (
            "Thermodynamic equations often contain several variables. "
            "You must be able to rearrange an equation while preserving "
            "mathematical equality."
        ),
        "concepts": [
            (
                "Like terms",
                "Terms with the same variable part can be combined. "
                "For example, 3x + 2x = 5x."
            ),
            (
                "Rearranging equations",
                "Apply the same operation to both sides of an equation "
                "to isolate the required variable."
            ),
            (
                "Substitution",
                "Replace variables with their known numerical values "
                "and calculate using the correct order of operations."
            )
        ],
        "examples": [
            (
                "Solve for q",
                "If ΔU = q + w, subtract w from both sides: "
                "q = ΔU − w."
            ),
            (
                "Numerical substitution",
                "If ΔU = 70 J and w = 20 J, then q = 70 − 20 = 50 J."
            )
        ]
    },

    "Thermodynamic terminology": {
        "objective": "Understand the language used to describe thermodynamic systems.",
        "explanation": (
            "Thermodynamic calculations depend on clearly defining the system, "
            "its surroundings, the boundary and the type of process being studied."
        ),
        "concepts": [
            (
                "System and surroundings",
                "The system is the part selected for study. Everything outside "
                "it is called the surroundings."
            ),
            (
                "Open, closed and isolated systems",
                "An open system exchanges matter and energy. A closed system "
                "exchanges energy but not matter. An isolated system exchanges "
                "neither."
            ),
            (
                "State and process",
                "A state describes the condition of a system. A process "
                "describes a change from one state to another."
            ),
            (
                "Heat and work",
                "Heat is energy transferred because of a temperature difference. "
                "Work is energy transferred through other specified interactions."
            )
        ],
        
        "examples": [
            (
                "Gas in a sealed piston",
                "A sealed piston-cylinder can be treated as a closed system "
                "when no matter crosses its boundary."
            ),
            (
                "Heating a system",
                "When heat enters a system, q is positive under the chemistry "
                "sign convention."
            )
        ]
    },

    "Basic physics concepts": {
        "objective": "Understand energy, energy transfer and conservation of energy before studying the First Law of Thermodynamics.",
        "explanation": (
            "The First Law of Thermodynamics is an application of the "
            "conservation of energy principle. Understanding energy, "
            "internal energy, heat and work provides the physical "
            "foundation for this law."
        ),
        "concepts": [
            (
                "Energy",
                "Energy is a physical quantity associated with the ability "
                "to cause changes or perform work. Its SI unit is the joule (J)."
            ),
            (
                "Conservation of energy",
                "Energy cannot be created or destroyed in an isolated system. "
                "It can be transferred or converted from one form to another."
            ),
            (
                "Internal energy",
                "Internal energy is the microscopic energy associated with "
                "the particles within a thermodynamic system."
            ),
            (
                "Energy transfer",
                "Heat and work are two ways energy can cross the boundary "
                "of a thermodynamic system."
            )
        ],
        "examples": [
            (
                "Energy conservation",
                "When a moving object slows down because of friction, "
                "some of its kinetic energy is converted into thermal energy."
            ),
            (
                "Energy transfer in a gas",
                "Heating a gas transfers energy into the system. "
                "The internal energy may increase, depending on the "
                "work exchanged with the surroundings."
            )
        ]
    }
}

def generate_fallback_lesson(prerequisite: str) -> dict:
    """
    Generate a transparent generic learning scaffold
    when curated lesson content is unavailable.

    This does not claim to teach the subject-specific concept.
    """

    return {
        "objective": (
            f"Build an initial understanding of {prerequisite} "
            "using a structured learning process."
        ),
        "explanation": (
            "A curated lesson for this prerequisite is not yet "
            "available in LearnLoop. This is a generic learning "
            "scaffold, not validated subject-specific instruction. "
            "Use your course materials or a trusted textbook to "
            "develop the actual concept."
        ),
        "concepts": [
            (
                "Define the concept",
                "Write a clear definition using your course materials."
            ),
            (
                "Identify important terminology",
                "List the important terms, symbols and relationships."
            ),
            (
                "Connect the prerequisite",
                "Explain how this foundational concept relates "
                "to your main learning topic."
            )
        ],
        "examples": [
            (
                "Concept explanation",
                "Explain the prerequisite in your own words "
                "and compare your explanation with a trusted source."
            ),
            (
                "Worked example",
                "Find a relevant example in your course material, "
                "solve it independently and check your reasoning."
            )
        ]
    }


def build_personalized_learning_path(
    prerequisite_scores: dict[str, float],
    topic: str,
    unassessed_prerequisites: list[str] | None = None
) -> PersonalizedLearningPath:

    if not isinstance(prerequisite_scores, dict) or not prerequisite_scores:
        raise ValueError(
            "Prerequisite scores must be a non-empty dictionary."
        )

    if not isinstance(topic, str) or not topic.strip():
        raise ValueError("A learning topic is required.")
    if unassessed_prerequisites is None:
        unassessed_prerequisites = []

    if not isinstance(unassessed_prerequisites, list):
        raise ValueError(
            "Unassessed prerequisites must be a list."
        )

    for prerequisite in unassessed_prerequisites:
        if not isinstance(prerequisite, str) or not prerequisite.strip():
            raise ValueError(
                "Every unassessed prerequisite must have a valid name."
            )    

    for prerequisite, score in prerequisite_scores.items():

        if not isinstance(prerequisite, str) or not prerequisite.strip():
            raise ValueError("Every prerequisite must have a valid name.")

        if isinstance(score, bool) or not isinstance(score, (int, float)):
            raise ValueError("Prerequisite scores must be numeric.")

        if not 0 <= score <= 100:
            raise ValueError(
                "Prerequisite scores must be between 0 and 100."
            )

    mastered = [
        prerequisite
        for prerequisite, score in prerequisite_scores.items()
        if score >= 70
    ]

    needs_review = [
        (prerequisite, score)
        for prerequisite, score in prerequisite_scores.items()
        if score < 70
    ]

    needs_review.sort(key=lambda item: item[1])

    lessons = []
    has_fallback = False

    for prerequisite, score in needs_review:

        content = LESSON_CONTENT.get(prerequisite)

        if content is None:
            content = generate_fallback_lesson(prerequisite)
            content_source = "generic_fallback"
            has_fallback = True
        else:
            content_source = "curated"

        lesson = PersonalizedLesson(
            prerequisite=prerequisite,
            score=score,
            objective=content["objective"],
            explanation=content["explanation"],
            concepts=list(content["concepts"]),
            examples=list(content["examples"]),
            content_source=content_source
        )

        lessons.append(lesson)

    if has_fallback:
        next_stage = (
            "Some prerequisites do not yet have curated lessons. "
            "Generic learning scaffolds have been provided. "
            "Use trusted course materials to validate "
            "subject-specific knowledge before proceeding."
        )

    elif lessons:
        next_stage = (
            "Complete the prerequisite lessons in order, then "
            "continue to the main topic."
        )

    else:
        next_stage = (
            "The assessed prerequisites meet the mastery threshold. "
            "Proceed to the main topic."
        )

    if unassessed_prerequisites:
        unassessed_names = ", ".join(unassessed_prerequisites)

        next_stage += (
            f" However, these prerequisites have not been assessed: "
            f"{unassessed_names}. Their mastery is unknown. "
            "Review them using trusted course materials or assess "
            "them when diagnostic questions become available "
            "before proceeding to the main topic."
        )

    return PersonalizedLearningPath(
        topic=topic.strip(),
        lessons=lessons,
        mastered_prerequisites=mastered,
        unassessed_prerequisites=unassessed_prerequisites,
        next_stage=next_stage
    )
