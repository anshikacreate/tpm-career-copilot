from app.models.output_models import CareerCopilotReport
from app.parsers.jd_parser import parse_job_description
from app.parsers.resume_file_parser import parse_resume_file
from app.parsers.resume_structurer import structure_resume
from app.services.ats_gap_service import generate_gap_analysis
from app.services.interview_prep_service import generate_interview_prep
from app.services.outreach_service import generate_recruiter_message
from app.services.scoring_service import score_resume_against_jd
from app.services.tailoring_service import generate_tailored_resume_content


def run_career_copilot(
    filename: str,
    file_bytes: bytes,
    jd_text: str,
    company_name: str | None = None,
) -> CareerCopilotReport:
    resume_text = parse_resume_file(filename, file_bytes)
    resume_profile = structure_resume(resume_text)
    jd_profile = parse_job_description(jd_text)
    score_result = score_resume_against_jd(resume_profile, jd_profile)
    gap_analysis = generate_gap_analysis(resume_profile, jd_profile, score_result)
    tailoring = generate_tailored_resume_content(resume_profile, jd_profile, gap_analysis)
    outreach = generate_recruiter_message(resume_profile, jd_profile, company_name)
    interview_prep = generate_interview_prep(resume_profile, jd_profile, company_name)

    return CareerCopilotReport(
        candidate_name=resume_profile.name,
        target_role=jd_profile.job_title or "Technical Program Manager",
        parsed_resume=resume_profile,
        parsed_jd=jd_profile,
        score_result=score_result,
        gap_analysis=gap_analysis,
        tailoring=tailoring,
        outreach=outreach,
        interview_prep=interview_prep,
    )
