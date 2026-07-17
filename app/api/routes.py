from typing import Optional

from fastapi import APIRouter, File, Form, HTTPException, UploadFile

from app.agents.career_copilot_agent import run_career_copilot
from app.models.output_models import CareerCopilotReport


router = APIRouter()


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.post("/analyze", response_model=CareerCopilotReport)
async def analyze(
    resume_file: UploadFile = File(...),
    jd_text: str = Form(...),
    company_name: Optional[str] = Form(default=None),
) -> CareerCopilotReport:
    try:
        file_bytes = await resume_file.read()
        return run_career_copilot(
            filename=resume_file.filename or "",
            file_bytes=file_bytes,
            jd_text=jd_text,
            company_name=company_name,
        )
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
