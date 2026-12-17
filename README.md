# NanoGPT Evaluation Lab

A beginner-friendly project for measuring how well an LLM answers a fixed set of questions. It sends prompts to NanoGPT, checks answers against simple expected-answer rules, and produces a readable JSON report.

## Learning goals
- Understand why AI applications need repeatable evaluations.
- Build a small test dataset instead of judging answers by intuition.
- Call a NanoGPT-compatible chat-completions API.
- Separate model execution from scoring.
- Track accuracy and inspect failures.

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -e ".[dev]"
cp .env.example .env       # Windows: copy .env.example .env
# Add your NanoGPT API key to .env
python -m app
```

## Run without an API key
```bash
pytest
```

## Project structure
- `app/client.py`: NanoGPT API client.
- `app/evaluator.py`: runs examples and scores answers.
- `app/scoring.py`: transparent exact/contains checks.
- `app/report.py`: saves a JSON report.
- `data/questions.json`: small starter evaluation set.
- `docs/`: two guided learning chapters.

## Important limitations
This starter uses simple string-based scoring. It is easy to understand, but it cannot reliably judge paraphrases or reasoning quality. Model outputs can vary between runs. Do not treat a small dataset as proof of general model quality.
