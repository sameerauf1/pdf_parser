# riskassist-assessment

This is the starter kit for the 60-minute RiskAssist.ai Junior AI Developer assessment.

## Structure
- `main.py` – FastAPI app with `/health` (buggy) and `/extract` (stub)
- `utils/sanitizer.py` – Insecure logging (fix required)
- `extract_controls.py` – Parse PDF and write `controls.json`
- `tests/test_extract.py` – Basic pytest
- `Dockerfile`, `requirements.txt`
- `data/soc2_controls_sample.pdf` – sample input

## Quickstart
### Local
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python extract_controls.py         # generates controls.json
pytest -q                          # runs tests
uvicorn main:app --reload          # start API
```

### Docker
```bash
docker build -t riskassist-test .
docker run -p 8000:8000 riskassist-test
```

Visit http://localhost:8000/docs for Swagger UI.

## Tasks
1. Fix `/health` so repeated calls do not crash.
2. Secure `utils/sanitizer.py` logging by masking PII/secrets.
3. Implement real extraction in `extract_controls.py` to output at least 3 controls into `controls.json`.
4. Add a short note in this README about PII handling choices for logs/storage.

## Submission
PR on a private repo (or zip). Include commit messages explaining changes.
```

