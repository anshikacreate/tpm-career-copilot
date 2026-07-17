from app.models.jd_models import JobDescriptionProfile
from app.models.resume_models import ResumeProfile
from app.models.scoring_models import FitScoreBreakdown, ScoreResult
from app.utils.text_utils import normalize_token


def _score_category(resume_terms: set[str], target_terms: list[str], weight: int) -> int:
    normalized_targets = {normalize_token(term) for term in target_terms if term}
    if not normalized_targets:
        return weight

    matched = {
        target
        for target in normalized_targets
        if any(target == term or target in term for term in resume_terms)
    }
    return round((len(matched) / len(normalized_targets)) * weight)


def _resume_terms(resume_profile: ResumeProfile) -> set[str]:
    terms = {normalize_token(skill) for skill in resume_profile.skills}
    for item in resume_profile.experience:
        terms.update(normalize_token(skill) for skill in item.skills)
        terms.update(normalize_token(tool) for tool in item.tools)
        terms.update(normalize_token(word) for word in item.title.split())
        for achievement in item.achievements:
            normalized_achievement = normalize_token(achievement)
            terms.add(normalized_achievement)
    return {term for term in terms if term}


def score_resume_against_jd(resume_profile: ResumeProfile, jd_profile: JobDescriptionProfile) -> ScoreResult:
    resume_terms = _resume_terms(resume_profile)
    resume_blob = normalize_token(
        " ".join(
            [
                resume_profile.headline,
                resume_profile.summary,
                " ".join(resume_profile.skills),
                " ".join(item.title for item in resume_profile.experience),
                " ".join(" ".join(item.achievements) for item in resume_profile.experience),
            ]
        )
    )

    mandatory = _score_category(resume_terms.union({resume_blob}), jd_profile.must_have_skills, 25)
    technical = _score_category(resume_terms.union({resume_blob}), jd_profile.technical_requirements, 15)
    leadership = _score_category(resume_terms.union({resume_blob}), jd_profile.leadership_requirements, 15)
    domain = _score_category(resume_terms.union({resume_blob}), jd_profile.domain_requirements, 10)
    tools = _score_category(resume_terms.union({resume_blob}), jd_profile.tools, 10)

    experience = 20 if len(resume_profile.experience) >= 2 else 12 if resume_profile.experience else 5
    evidence_quality = 5 if resume_profile.summary and resume_profile.experience else 3 if resume_profile.summary else 1

    breakdown = FitScoreBreakdown(
        mandatory_skills=mandatory,
        experience=experience,
        technical_fit=technical,
        leadership_fit=leadership,
        domain_fit=domain,
        tools_fit=tools,
        evidence_quality=evidence_quality,
    )
    fit_score = min(100, sum(breakdown.model_dump().values()))

    rationale = [
        f"Matched {mandatory} of 25 mandatory-skill points using resume and JD keyword overlap.",
        f"Experience signal scored {experience} of 20 based on extracted role and achievement evidence.",
        f"Technical, leadership, domain, and tooling fit contributed {technical + leadership + domain + tools} points.",
    ]

    return ScoreResult(fit_score=fit_score, breakdown=breakdown, rationale=rationale)
