# TPM Career Copilot

An AI career copilot for Technical Program Managers - built to turn job descriptions into tailored applications, recruiter outreach, and interview prep.

## What The App Does

TPM Career Copilot accepts a resume, a job description, and an optional company name. It generates a structured career report with:

- Fit score
- Strengths, gaps, and missing keywords
- Tailored resume summary
- Bullet rewrite suggestions
- Recruiter outreach
- Interview prep questions and story prompts

## V1 Scope

V1 is intentionally deterministic and locally demoable. It uses:

- Heuristic resume parsing
- Heuristic JD parsing
- Heuristic fit scoring
- Deterministic output generation

There are no real LLM API calls in V1. Placeholder LLM settings are included so the project can grow cleanly later.

## Tech Stack

- FastAPI
- Streamlit
- Python
- Pydantic
- pypdf
- python-docx

## Project Structure

```text
tpm-career-copilot/
  app/
    api/
    agents/
    models/
    parsers/
    services/
    utils/
    main.py
    config.py
  ui/
    streamlit_app.py
  tests/
  requirements.txt
  .env.example
  README.md
```

## How It Works

1. Parse raw resume text from an uploaded PDF or DOCX.
2. Structure the resume into a candidate profile.
3. Parse the job description into role requirements and keywords.
4. Score resume fit against the job description.
5. Generate strengths, gaps, missing keywords, and recruiter concerns.
6. Generate tailored resume content, recruiter outreach, and interview prep.

## Local Setup

Clone the repo and move into the project folder:

```bash
git clone <your-repo-url>
cd tpm-career-copilot
```

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Copy the environment example:

```bash
copy .env.example .env
```

## Run Instructions

Start the FastAPI backend:

```bash
uvicorn app.main:app --reload
```

Start the Streamlit frontend in a second terminal:

```bash
streamlit run ui/streamlit_app.py
```

Health check:

```text
http://127.0.0.1:8000/health
```

## Demo Flow

1. Upload a PDF or DOCX resume.
2. Paste a job description.
3. Optionally enter a company name.
4. Click Analyze.
5. Review the fit score, gaps, tailored content, outreach, and interview prep.

## Planned Next Upgrades

- LLM-powered resume parsing
- LLM-powered JD parsing
- Improved tailored outputs
- Company-aware interview prep
- Stronger scoring calibration and test coverage

## Disclaimer

Outputs are directional and should be used with human judgment. The app is designed to support career preparation, not replace careful review, editing, or professional advice.
