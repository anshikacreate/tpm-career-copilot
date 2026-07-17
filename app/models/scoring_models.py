from pydantic import BaseModel, Field


class FitScoreBreakdown(BaseModel):
    mandatory_skills: int = 0
    experience: int = 0
    technical_fit: int = 0
    leadership_fit: int = 0
    domain_fit: int = 0
    tools_fit: int = 0
    evidence_quality: int = 0


class ScoreResult(BaseModel):
    fit_score: int = 0
    breakdown: FitScoreBreakdown = Field(default_factory=FitScoreBreakdown)
    rationale: list[str] = Field(default_factory=list)
