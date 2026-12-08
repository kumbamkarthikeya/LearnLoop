
from dataclasses import dataclass, field


@dataclass
class StudentProfile:
    education_level: str
    stream: str
    subject: str
    topic: str
    learning_objective: str
    known_background: list[str] = field(default_factory=list)
    knowledge_gaps: list[str] = field(default_factory=list)


@dataclass
class LearningPlan:
    prerequisites: list[str] = field(default_factory=list)
    starting_level: str = "Needs assessment"
    learning_stages: list[str] = field(default_factory=list)
    estimated_difficulty: str = "To be assessed"


@dataclass
class AnalysisResult:
    profile: StudentProfile
    plan: LearningPlan
    provider: str = "mock"
    analysis_status: str = "simulated"
