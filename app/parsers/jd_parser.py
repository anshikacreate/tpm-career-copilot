from app.models.jd_models import JobDescriptionProfile
from app.utils.text_utils import normalize_token, normalize_whitespace


MUST_HAVE_KEYWORDS = [
    "program management",
    "technical program management",
    "agile",
    "scrum",
    "stakeholder management",
    "cross-functional",
    "delivery",
    "jira",
    "cloud",
    "saas",
    "roadmap",
    "execution",
]

PREFERRED_KEYWORDS = [
    "safe",
    "portfolio management",
    "data",
    "platform",
    "analytics",
    "azure devops",
    "confluence",
    "change management",
]

LEADERSHIP_KEYWORDS = ["stakeholder", "cross-functional", "executive"]
TECHNICAL_KEYWORDS = ["cloud", "platform", "api", "data", "analytics", "saas"]
TOOL_KEYWORDS = ["jira", "confluence", "azure devops"]
DOMAIN_KEYWORDS = ["cloud", "saas", "platform", "data", "analytics"]


def _present_keywords(text: str, keywords: list[str]) -> list[str]:
    normalized_text = normalize_token(text)
    return [keyword for keyword in keywords if keyword in normalized_text]


def parse_job_description(jd_text: str) -> JobDescriptionProfile:
    text = normalize_whitespace(jd_text)
    lines = [line.strip(" -•\t") for line in text.splitlines() if line.strip()]
    first_line = lines[0] if lines else ""
    job_title = first_line if len(first_line) <= 80 else ""

    responsibilities = [
        line for line in lines[1:] if any(word in normalize_token(line) for word in ["manage", "lead", "deliver", "drive", "coordinate"])
    ][:8]

    return JobDescriptionProfile(
        job_title=job_title,
        responsibilities=responsibilities,
        must_have_skills=_present_keywords(text, MUST_HAVE_KEYWORDS),
        preferred_skills=_present_keywords(text, PREFERRED_KEYWORDS),
        tools=_present_keywords(text, TOOL_KEYWORDS),
        leadership_requirements=_present_keywords(text, LEADERSHIP_KEYWORDS),
        domain_requirements=_present_keywords(text, DOMAIN_KEYWORDS),
        technical_requirements=_present_keywords(text, TECHNICAL_KEYWORDS),
    )
