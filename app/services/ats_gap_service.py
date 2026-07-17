from app.models.output_models import GapAnalysisResult
from app.utils.text_utils import normalize_token


def _resume_skill_set(resume_profile) -> set[str]:
    terms = {normalize_token(skill) for skill in resume_profile.skills}
    for item in resume_profile.experience:
        terms.update(normalize_token(skill) for skill in item.skills)
        terms.update(normalize_token(tool) for tool in item.tools)
        terms.add(normalize_token(item.title))
        for achievement in item.achievements:
            terms.add(normalize_token(achievement))
    return {term for term in terms if term}


def _matches(resume_terms: set[str], keywords: list[str]) -> list[str]:
    return [keyword for keyword in keywords if any(keyword in term or term in keyword for term in resume_terms)]


def generate_gap_analysis(resume_profile, jd_profile, score_result) -> GapAnalysisResult:
    resume_terms = _resume_skill_set(resume_profile)
    required_keywords = jd_profile.must_have_skills + jd_profile.preferred_skills + jd_profile.tools
    matched_must_haves = _matches(resume_terms, jd_profile.must_have_skills)
    matched_keywords = set(_matches(resume_terms, required_keywords))
    missing_keywords = [keyword for keyword in required_keywords if keyword not in matched_keywords]

    strengths = [f"Resume shows evidence of {keyword}." for keyword in matched_must_haves]
    if resume_profile.experience:
        strengths.append("Resume includes role or achievement lines with TPM-relevant delivery signals.")

    gaps = [f"Add clearer evidence for {keyword}." for keyword in missing_keywords[:8]]
    recruiter_concerns = []
    if score_result.fit_score < 60:
        recruiter_concerns.append("Overall match may look light unless the resume is tailored more directly to this JD.")
    if not resume_profile.summary:
        recruiter_concerns.append("Resume summary is missing or too hard to extract.")
    if len(resume_profile.experience) < 2:
        recruiter_concerns.append("Experience extraction is weak; add more explicit role and achievement bullets.")
    if not jd_profile.must_have_skills:
        recruiter_concerns.append("JD must-have skills were sparse, so scoring is more directional than precise.")

    return GapAnalysisResult(
        strengths=strengths or ["Resume has enough content to begin a TPM-focused review."],
        gaps=gaps or ["No major keyword gaps detected by the V1 heuristic parser."],
        missing_keywords=missing_keywords,
        recruiter_concerns=recruiter_concerns,
    )
