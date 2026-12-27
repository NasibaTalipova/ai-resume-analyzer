# AI Resume Analyzer — Skill Coverage API
An interpretable NLP keyword coverage prototype for self-review of resumes against job descriptions. It finds recognized technical skills, describes matches and gaps, and computes coverage only when known skills exist in the description. The analysis is rule-based, not an LLM or hiring recommendation.

## Run locally
```bash
pip install -r requirements.txt
uvicorn app:app --reload
```
Open http://127.0.0.1:8000/docs and use POST /analyze with synthetic text, e.g. {"resume":"Python and SQL","job":"Python, SQL and Docker"}.

```bash
python -m unittest -v
```
The example returns 66.7% recognized skill coverage, not a hiring probability. Tests cover exact boundaries, undefined scores and HTTP validation. No resume data is logged or persisted by the application; do not expose it to the internet without authentication and a privacy review. Never use it for automated candidate screening.
