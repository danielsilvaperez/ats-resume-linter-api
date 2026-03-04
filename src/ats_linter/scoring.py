from __future__ import annotations

import re
from collections import Counter

from .models import BulletFeedback, Gap, LintResponse

ACTION_VERBS = {
    "built", "designed", "developed", "implemented", "optimized", "shipped", "led", "improved", "automated",
    "created", "deployed", "reduced", "increased", "launched", "scaled", "refactored", "analyzed",
}
STOPWORDS = {
    "the", "and", "for", "with", "you", "your", "that", "this", "will", "from", "are", "our", "have",
    "has", "into", "about", "using", "experience", "years", "work", "team", "across", "their", "they",
}


def _tokenize(text: str) -> list[str]:
    return re.findall(r"[a-zA-Z][a-zA-Z+.#-]{1,}", text.lower())


def _extract_keywords(job_desc: str, limit: int = 20) -> list[str]:
    toks = [t for t in _tokenize(job_desc) if t not in STOPWORDS and len(t) > 2]
    counts = Counter(toks)
    return [w for w, _ in counts.most_common(limit)]


def _split_bullets(resume_text: str) -> list[str]:
    lines = [line.strip(" -•\t") for line in resume_text.splitlines()]
    bullets = [
        line
        for line in lines
        if len(line) > 20 and ("•" in line or line.startswith("-") or line.startswith("*") or line[0].isupper())
    ]
    return bullets[:20]


def _has_metric(text: str) -> bool:
    return bool(re.search(r"\b\d+(?:\.\d+)?%?\b|\$\d+|\b\d+\s*(users|ms|s|x|k|m|million|billion)\b", text.lower()))


def lint_resume(resume_text: str, role_title: str, role_description: str) -> LintResponse:
    resume_l = resume_text.lower()
    keywords = _extract_keywords(role_description)

    missing: list[Gap] = []
    matched = 0
    for i, kw in enumerate(keywords):
        if kw in resume_l:
            matched += 1
        else:
            importance = "high" if i < 6 else "medium" if i < 12 else "low"
            missing.append(Gap(keyword=kw, importance=importance, reason=f"Relevant to {role_title} posting language."))

    keyword_score = int((matched / max(1, len(keywords))) * 100)

    bullets = _split_bullets(resume_text)
    weak: list[BulletFeedback] = []
    metric_hits = 0
    for b in bullets:
        bl = b.lower()
        has_metric = _has_metric(bl)
        has_action = any(v in bl.split()[:3] for v in ACTION_VERBS)
        metric_hits += int(has_metric)
        if not (has_metric and has_action):
            weak.append(
                BulletFeedback(
                    bullet=b,
                    has_metric=has_metric,
                    has_action_verb=has_action,
                    suggestion="Start with a strong action verb and quantify impact (%, $, latency, users, throughput).",
                )
            )

    quant_score = int((metric_hits / max(1, len(bullets))) * 100)

    # Very lightweight formatting heuristics
    sections = ["experience", "projects", "education", "skills"]
    section_hits = sum(1 for s in sections if s in resume_l)
    has_email = bool(re.search(r"[\w\.-]+@[\w\.-]+", resume_text))
    has_links = "github.com" in resume_l or "linkedin.com" in resume_l
    formatting_score = min(100, section_hits * 20 + (20 if has_email else 0) + (20 if has_links else 0))

    overall = int(round(keyword_score * 0.45 + quant_score * 0.35 + formatting_score * 0.20))

    rewrites = []
    if weak:
        rewrites.append("Rewrite top 3 weakest bullets using verb + impact + scope + tech stack structure.")
    if missing:
        rewrites.append("Add a focused skills/project line covering the highest-priority missing keywords.")
    if quant_score < 60:
        rewrites.append("Add measurable outcomes to at least 5 bullets (%, $, latency, uptime, users).")

    return LintResponse(
        overall_score=overall,
        keyword_alignment_score=keyword_score,
        quantification_score=quant_score,
        formatting_score=formatting_score,
        missing_keywords=missing[:10],
        weak_bullets=weak[:8],
        rewrite_suggestions=rewrites,
    )
