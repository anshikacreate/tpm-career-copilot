from app.models.output_models import InterviewPrepResult


def generate_interview_prep(resume_profile, jd_profile, company_name=None) -> InterviewPrepResult:
    role = jd_profile.job_title or "Technical Program Manager"
    company = company_name or "the company"

    questions = [
        "Tell me about a complex cross-functional program you led from planning to delivery.",
        "How do you identify, track, and communicate program risks?",
        "Describe a time you had to influence stakeholders without direct authority.",
        "How do you handle competing priorities across product, engineering, and business teams?",
        "What metrics do you use to know whether a program is healthy?",
        "Tell me about a missed deadline or delivery issue and how you recovered.",
        "How do you run Agile ceremonies or operating rhythms for distributed teams?",
        "Describe how you build an executive status update.",
        "How do you manage dependencies across multiple teams?",
        f"What would your first 30 days look like as a {role} at {company}?",
    ]

    star_stories = [
        "A program where you aligned multiple teams around an ambiguous roadmap priority.",
        "A delivery risk you surfaced early and resolved before launch.",
        "A stakeholder conflict where you used data and tradeoffs to reach a decision.",
        "A process improvement that made Agile delivery or release management stronger.",
        "A technical initiative where you translated engineering complexity into business-facing updates.",
    ]

    tell_me = (
        "I am a Technical Program Manager focused on turning ambiguous business goals into clear execution plans. "
        "My background centers on cross-functional delivery, Agile operating rhythms, stakeholder alignment, and "
        "risk management. I enjoy partnering with product, engineering, and business leaders to create structure, "
        "track outcomes, and keep teams moving toward measurable results."
    )

    topics = [
        "Program risk and dependency management",
        "Agile and Scrum delivery practices",
        "Executive communication and status reporting",
        "Roadmap planning and prioritization tradeoffs",
        "Cloud, SaaS, data, and platform vocabulary from the JD",
    ]

    return InterviewPrepResult(
        interview_questions=questions,
        star_stories=star_stories,
        tell_me_about_yourself=tell_me,
        topics_to_revise=topics,
    )
