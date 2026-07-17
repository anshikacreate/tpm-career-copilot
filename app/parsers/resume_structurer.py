from app.models.resume_models import ExperienceItem, ResumeProfile
from app.utils.text_utils import normalize_token, normalize_whitespace


KNOWN_SKILLS = [
    "agile",
    "scrum",
    "safe",
    "jira",
    "confluence",
    "program management",
    "technical program management",
    "stakeholder management",
    "cloud",
    "saas",
    "portfolio management",
    "roadmap",
    "release management",
    "oracle",
    "oac",
    "ado",
    "azure devops",
]

EXPERIENCE_SIGNALS = [
    "manager",
    "lead",
    "program",
    "scrum",
    "agile",
    "consultant",
    "director",
]


def _extract_present_keywords(text: str, keywords: list[str]) -> list[str]:
    normalized_text = normalize_token(text)
    return [keyword for keyword in keywords if keyword in normalized_text]


def _extract_experience_heuristic(lines: list[str]) -> list[ExperienceItem]:
    items: list[ExperienceItem] = []
    seen_titles: set[str] = set()

    for line in lines:
        normalized_line = normalize_token(line)
        if not any(signal in normalized_line for signal in EXPERIENCE_SIGNALS):
            continue
        if normalized_line in seen_titles:
            continue

        seen_titles.add(normalized_line)
        skills = _extract_present_keywords(line, KNOWN_SKILLS)
        items.append(
            ExperienceItem(
                title=line[:120],
                achievements=[line],
                tools=[skill for skill in skills if skill in {"jira", "confluence", "ado", "azure devops", "oracle", "oac"}],
                skills=skills,
            )
        )

        if len(items) >= 5:
            break

    return items


def structure_resume(resume_text: str) -> ResumeProfile:
    text = normalize_whitespace(resume_text)
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    name = lines[0] if lines else ""
    headline = lines[1] if len(lines) > 1 else ""
    summary = " ".join(lines[2:6]) if len(lines) > 2 else ""
    skills = _extract_present_keywords(text, KNOWN_SKILLS)

    certifications = [
        line for line in lines if any(marker in normalize_token(line) for marker in ["pmp", "csm", "safe", "certified"])
    ][:5]

    return ResumeProfile(
        name=name,
        headline=headline,
        summary=summary,
        skills=skills,
        certifications=certifications,
        experience=_extract_experience_heuristic(lines),
    )
