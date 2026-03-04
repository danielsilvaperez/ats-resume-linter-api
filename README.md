# ATS Resume Linter API

Production-style API that scores resume alignment against a target role and returns actionable rewrite guidance.

## Why this project matters

Recruiters and ATS systems rank resumes by relevance and signal quality. This API helps applicants improve:

- **Keyword alignment** with role descriptions
- **Quantified impact** in experience bullets
- **Formatting fundamentals** (sections + contact/link hygiene)

## Features

- FastAPI endpoint: `POST /v1/lint`
- Weighted scoring rubric (0-100):
  - 45% keyword alignment
  - 35% quantification signal
  - 20% formatting quality
- Top missing keywords with priority labels
- Weak bullet diagnostics and rewrite direction
- Clean CI with lint + tests

## API

### Health
`GET /health`

### Lint Resume
`POST /v1/lint`

Request body:

```json
{
  "resume_text": "...full text...",
  "role_title": "Software Engineer Intern",
  "role_description": "...job description..."
}
```

Response (example):

```json
{
  "overall_score": 78,
  "keyword_alignment_score": 74,
  "quantification_score": 81,
  "formatting_score": 80,
  "missing_keywords": [
    {"keyword": "observability", "importance": "high", "reason": "Relevant to Software Engineer Intern posting language."}
  ],
  "weak_bullets": [
    {
      "bullet": "Developed internal tooling for analytics.",
      "has_metric": false,
      "has_action_verb": true,
      "suggestion": "Start with a strong action verb and quantify impact (%, $, latency, users, throughput)."
    }
  ],
  "rewrite_suggestions": [
    "Add measurable outcomes to at least 5 bullets (%, $, latency, uptime, users)."
  ]
}
```

## Local Development

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
uvicorn ats_linter.main:app --reload
```

Open docs at: `http://127.0.0.1:8000/docs`

## Test & Lint

```bash
ruff check src tests
pytest -q
```

## Professional standards baked in

- Atomic commits
- CI required on every push
- Typed request/response contracts
- Recruiter-readable README and API docs
