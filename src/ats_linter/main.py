from __future__ import annotations

from fastapi import FastAPI

from .models import LintRequest, LintResponse
from .scoring import lint_resume

app = FastAPI(
    title="ATS Resume Linter API",
    version="0.1.0",
    description="Production-style API for ATS-focused resume analysis and scoring.",
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/v1/lint", response_model=LintResponse)
def lint(payload: LintRequest) -> LintResponse:
    return lint_resume(
        resume_text=payload.resume_text,
        role_title=payload.role_title,
        role_description=payload.role_description,
    )
