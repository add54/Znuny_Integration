<!-- Copilot / AI agent instructions for contributors and AI assistants -->
# Luxembourg Job Agent — Copilot Instructions

Purpose: help an AI coding assistant be immediately productive in this repo by documenting architecture, key files, developer workflows, integration points, and project-specific patterns.

1) Big picture
- **Components**: Node-RED flow (`workflow/luxembourg-job-agent.json`) drives searches and orchestration; a FastAPI microservice (`ai-agent-service/main.py`) exposes two endpoints used by Node-RED: `/match-and-score` and `/generate-application`.
- **Data flow**: Node-RED collects job postings (LinkedIn, JobsInLux), normalizes them, POSTs to `http://ai-agent-service:8000/match-and-score`, filters >=75% scored jobs, then requests `/generate-application` to produce tailored documents and triggers the Playwright auto-apply step.
- **Why this structure**: orchestration and crawling live in Node-RED for visual flows and retries; AI and business logic live in a single FastAPI service for easier local LLM integration and GDPR-friendly Ollama usage.

2) Key files to read first
- `ai-agent-service/main.py` — scoring logic, weights, and Ollama integration (motivation letter + tailored summary generation).
- `workflow/luxembourg-job-agent.json` — Node-RED flow showing search sources, filters, env var names, and how the FastAPI endpoints are consumed.

3) Integration points & environment
- HTTP endpoints:
  - POST `/match-and-score` expects `{ "jobs": [...], "candidate_profile": {...} }` and returns `{"scored_jobs": [...]}`.
  - POST `/generate-application` expects `{ "job": {...}, "candidate_profile": {...} }` and returns `{"motivation_letter": ..., "tailored_summary": ..., "application_ready": true}`.
- External services referenced in `workflow` (set these env vars when running): `LI_TOKEN`, `LI_EMAIL`, `LI_PASSWORD`, `JOBSINLUX_EMAIL`, `GMAIL_USER`, `GMAIL_PASS`.
- Ollama: `ai-agent-service` uses the `ollama` Python client and expects a local Ollama daemon with a `llama2` model available.
- Node-RED expects `ai-agent-service` at host `ai-agent-service:8000` (container host). When running locally for development, update the URLs to `http://localhost:8000` in Node-RED or run the FastAPI service under that name in Docker compose.

4) Project-specific conventions & patterns
- Scoring thresholds and weights are defined in `LUX_WEIGHTS` in `main.py`. The code uses `score >= 75` to mark `auto_apply`.
- Matched skills are computed by checking candidate skills lowercase substring membership against job `title`+`description`. The `matched_skills` field is attached to each scored job.
- Salary parsing is Euro-focused: code looks for `€` and digits and uses a simple regex to extract the minimum number.
- Sector matching uses the `SECTORS` list in `main.py` (example: `Finance`, `IT Services`, `Space`).

5) Common edits you might be asked to make (with examples)
- To change scoring weights: update `LUX_WEIGHTS` in `ai-agent-service/main.py`.
- To change the auto-apply threshold: update the `score >= 75` check in `match-and-score` or the Node-RED `filter-high-match` node.
- To add an external source: modify `workflow/luxembourg-job-agent.json` to POST results into the shared `parse-jobs` node; structure job objects to match existing fields (`id`, `title`, `company`, `description`, `url`, `remote`, `salary`, `languages`).

6) Run & debug steps (local development)
- Create a Python venv and install deps:
  - `python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -r ai-agent-service\requirements.txt`
- Run the FastAPI service locally:
  - `uvicorn ai-agent-service.main:app --host 0.0.0.0 --port 8000 --reload`
- Verify endpoints (example):
  - `curl -X POST http://localhost:8000/match-and-score -H "Content-Type: application/json" -d "{\"jobs\":[],\"candidate_profile\":{}}"`
- Ensure Ollama daemon and the `llama2` model are available and running before calling `/generate-application`.

7) Testing & safety notes
- The codebase currently has no test suite. When adding tests, focus on `match-and-score` scoring behavior and salary parsing edge cases.
- The FastAPI service catches exceptions during AI generation and returns HTTP 500; avoid exposing raw exception traces in responses.

8) Examples & payload shapes (copy/paste)
- Candidate profile snippet (from `workflow`):
```
{
  "name": "John Doe",
  "skills": ["Linux","VMware","Azure"],
  "languages": ["English","French"],
  "experience": 8,
  "summary": "Experienced system engineer..."
}
```
- Node-RED POST to score endpoint (body): `{ "jobs": [ { ... } ], "candidate_profile": { ... } }`

9) When uncertain, prioritize safety and reproducibility
- Prefer small, focused changes to `ai-agent-service/main.py` (preserve public endpoint shapes).
- If modifying Node-RED flow, keep original JSON formatting and test in a separate Node-RED instance before replacing the flow.

Feedback: If any section is unclear or you want more examples (unit tests, Docker compose, or a sample cURL request with a realistic job object), tell me which area to expand.
