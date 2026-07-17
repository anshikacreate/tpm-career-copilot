from typing import List

from pydantic import BaseModel, Field

from app.models.jd_models import JobDescriptionProfile
from app.models.resume_models import ResumeProfile
from app.models.scoring_models import ScoreResult


class GapAnalysisResult(BaseModel):
    strengths: List[str] = Field(default_factory=list)
    gaps: List[str] = Field(default_factory=list)
    missing_keywords: List[str] = Field(default_factory=list)
    recruiter_concerns: List[str] = Field(default_factory=list)


class TailoringResult(BaseModel):
    tailored_summary: str = ""
    bullet_rewrites: List[str] = Field(default_factory=list)
    keywords_to_add: List[str] = Field(default_factory=list)
    linkedin_headline: str = ""


class OutreachResult(BaseModel):
    recruiter_message: str = ""
    email_intro: str = ""
    why_im_a_fit_note: str = ""


class InterviewPrepResult(BaseModel):
    interview_questions: List[str] = Field(default_factory=list)
    star_stories: List[str] = Field(default_factory=list)
    tell_me_about_yourself: str = ""
    topics_to_revise: List[str] = Field(default_factory=list)


class CareerCopilotReport(BaseModel):
    candidate_name: str = ""
    target_role: str = ""
    parsed_resume: ResumeProfile
    parsed_jd: JobDescriptionProfile
    score_result: ScoreResult
    gap_analysis: GapAnalysisResult
    tailoring: TailoringResult
    outreach: OutreachResult
    interview_prep: InterviewPrepResult
