import requests
import streamlit as st


API_URL = "http://localhost:8000/analyze"


def _render_list(items: list[str]) -> None:
    if not items:
        st.write("None detected in this V1 analysis.")
        return
    for item in items:
        st.markdown(f"- {item}")


st.set_page_config(page_title="TPM Career Copilot", layout="wide")

st.title("TPM Career Copilot")
st.caption("Job fit analysis, resume tailoring, recruiter outreach, and interview prep for Technical Program Managers.")

resume_file = st.file_uploader("Upload resume", type=["pdf", "docx"])
jd_text = st.text_area("Paste job description", height=260)
company_name = st.text_input("Company name (optional)")

if st.button("Analyze", type="primary"):
    if resume_file is None:
        st.error("Please upload a PDF or DOCX resume.")
    elif not jd_text.strip():
        st.error("Please paste a job description.")
    else:
        with st.spinner("Analyzing resume and job description..."):
            files = {
                "resume_file": (
                    resume_file.name,
                    resume_file.getvalue(),
                    resume_file.type or "application/octet-stream",
                )
            }
            data = {"jd_text": jd_text, "company_name": company_name}

            try:
                response = requests.post(API_URL, files=files, data=data, timeout=60)
                response.raise_for_status()
            except requests.RequestException as exc:
                detail = ""
                if getattr(exc, "response", None) is not None:
                    try:
                        detail = exc.response.json().get("detail", "")
                    except ValueError:
                        detail = exc.response.text
                st.error(f"API request failed. {detail or str(exc)}")
            else:
                report = response.json()

                st.header("Fit Overview")
                score = report["score_result"]["fit_score"]
                st.metric("Fit score", f"{score}/100")
                st.write(f"Candidate: {report.get('candidate_name') or 'Unknown'}")
                st.write(f"Target role: {report.get('target_role') or 'Technical Program Manager'}")
                _render_list(report["score_result"].get("rationale", []))

                left, right = st.columns(2)
                with left:
                    st.subheader("Strengths")
                    _render_list(report["gap_analysis"].get("strengths", []))
                    st.subheader("Missing Keywords")
                    _render_list(report["gap_analysis"].get("missing_keywords", []))
                with right:
                    st.subheader("Gaps")
                    _render_list(report["gap_analysis"].get("gaps", []))
                    concerns = report["gap_analysis"].get("recruiter_concerns", [])
                    if concerns:
                        st.subheader("Recruiter Concerns")
                        _render_list(concerns)

                st.header("Tailored Resume Summary")
                st.write(report["tailoring"].get("tailored_summary", ""))

                st.subheader("Bullet Rewrite Suggestions")
                _render_list(report["tailoring"].get("bullet_rewrites", []))

                st.subheader("LinkedIn Headline")
                st.write(report["tailoring"].get("linkedin_headline", ""))

                st.header("Recruiter Outreach")
                st.subheader("LinkedIn Message")
                st.write(report["outreach"].get("recruiter_message", ""))
                st.subheader("Email Intro")
                st.write(report["outreach"].get("email_intro", ""))
                st.subheader("Why I'm a Fit")
                st.write(report["outreach"].get("why_im_a_fit_note", ""))

                st.header("Interview Prep")
                st.subheader("Interview Questions")
                _render_list(report["interview_prep"].get("interview_questions", []))
                st.subheader("STAR Story Themes")
                _render_list(report["interview_prep"].get("star_stories", []))
                st.subheader("Tell Me About Yourself")
                st.write(report["interview_prep"].get("tell_me_about_yourself", ""))
                st.subheader("Topics to Revise")
                _render_list(report["interview_prep"].get("topics_to_revise", []))
