from app.models.output_models import TailoringResult


def generate_tailored_resume_content(resume_profile, jd_profile, gap_result) -> TailoringResult:
    role = jd_profile.job_title or "Technical Program Manager"
    priority_keywords = gap_result.missing_keywords[:8]
    keyword_phrase = ", ".join(priority_keywords[:4]) if priority_keywords else "Agile delivery, stakeholder leadership, and execution"

    tailored_summary = (
        f"Technical Program Manager with experience driving cross-functional program delivery, Agile execution, "
        f"roadmap alignment, and stakeholder communication for {role} priorities. Brings a practical delivery "
        f"mindset across {keyword_phrase}, with a focus on measurable outcomes and clear operating rhythms."
    )

    bullet_rewrites = [
        "Led cross-functional delivery across product, engineering, and business teams to move roadmap priorities from planning through release.",
        "Built program plans, dependency trackers, and executive-ready status updates to improve transparency and decision-making.",
        "Facilitated Agile ceremonies and delivery routines that reduced ambiguity, surfaced risks, and kept teams aligned on milestones.",
        "Partnered with stakeholders to translate business goals into prioritized execution plans, success metrics, and release commitments.",
        "Managed risks, blockers, and tradeoffs across complex initiatives while keeping customer and business outcomes visible.",
    ]

    linkedin_headline = "Technical Program Manager | Agile Delivery | Cross-Functional Leadership | Roadmap & Execution"

    return TailoringResult(
        tailored_summary=tailored_summary,
        bullet_rewrites=bullet_rewrites,
        keywords_to_add=priority_keywords,
        linkedin_headline=linkedin_headline,
    )
