from app.models.output_models import OutreachResult


def generate_recruiter_message(resume_profile, jd_profile, company_name=None) -> OutreachResult:
    candidate = resume_profile.name or "I"
    role = jd_profile.job_title or "Technical Program Manager"
    company = company_name or "your team"

    recruiter_message = (
        f"Hi, I came across the {role} opening at {company} and wanted to reach out. "
        "My background aligns with TPM work across Agile delivery, stakeholder management, roadmap execution, "
        "and cross-functional coordination. I would welcome the chance to connect and share how I could help."
    )

    email_intro = (
        f"Hello, I am interested in the {role} role at {company}. "
        "I bring hands-on experience in program delivery, risk management, Agile execution, and stakeholder alignment, "
        "and I would appreciate the opportunity to be considered."
    )

    why_im_a_fit_note = (
        f"{candidate} is a fit for this role because the resume shows TPM-relevant signals around delivery, "
        "Agile collaboration, stakeholder communication, and structured execution."
    )

    return OutreachResult(
        recruiter_message=recruiter_message,
        email_intro=email_intro,
        why_im_a_fit_note=why_im_a_fit_note,
    )
