from __future__ import annotations

from typing import Literal
from pydantic import BaseModel, Field


class LintRequest(BaseModel):
    resume_text: str = Field(min_length=80, description="Raw resume text")
    role_title: str = Field(min_length=2)
    role_description: str = Field(min_length=80)


class Gap(BaseModel):
    keyword: str
    importance: Literal["high", "medium", "low"]
    reason: str


class BulletFeedback(BaseModel):
    bullet: str
    has_metric: bool
    has_action_verb: bool
    suggestion: str


class LintResponse(BaseModel):
    overall_score: int
    keyword_alignment_score: int
    quantification_score: int
    formatting_score: int
    missing_keywords: list[Gap]
    weak_bullets: list[BulletFeedback]
    rewrite_suggestions: list[str]
