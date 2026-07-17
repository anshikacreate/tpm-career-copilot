from typing import List

from pydantic import BaseModel, Field


class JobDescriptionProfile(BaseModel):
    job_title: str = ""
    responsibilities: List[str] = Field(default_factory=list)
    must_have_skills: List[str] = Field(default_factory=list)
    preferred_skills: List[str] = Field(default_factory=list)
    tools: List[str] = Field(default_factory=list)
    leadership_requirements: List[str] = Field(default_factory=list)
    domain_requirements: List[str] = Field(default_factory=list)
    technical_requirements: List[str] = Field(default_factory=list)
