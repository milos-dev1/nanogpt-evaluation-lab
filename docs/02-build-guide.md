# Chapter 2 — Build the Evaluation Lab

## 1. Create the environment
Install Python 3.10 or newer, create a virtual environment, then install the project:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
```

On Windows, activate with `.venv\\Scripts\\activate` and copy the example file with `copy .env.example .env`.

## 2. Configure NanoGPT
Put your API key in `.env`. The base URL and model are configurable because model names and account availability can change. The client uses the OpenAI-compatible `/chat/completions` endpoint.

## 3. Understand the architecture

```text
questions.json
     |
     v
load_dataset() ---> Example objects
     |
     v
run_evaluation() ---> NanoGPTClient.answer()
     |                       |
     |                       v
     |                 chat completions API
     v
score_answer()
     |
     v
Result objects ---> build_report() ---> JSON report
```

## 4. Follow the code
- `config.py` centralizes environment settings.
- `client.py` knows how to call NanoGPT; it does not score answers.
- `evaluator.py` coordinates examples and model calls.
- `scoring.py` contains small, independently tested rules.
- `report.py` summarizes results and writes JSON.
- `main.py` connects the pieces.

This separation makes it possible to test the evaluation logic with a fake answer function, without spending API credits.

## 5. Run it
```bash
python -m app
```

The result is written to `reports/latest-evaluation.json`. The report includes a timestamp, model name, summary metrics, and each individual response.

## 6. Run the tests
```bash
pytest
```

Tests use temporary files and a fake model function. They do not need an API key or network access.

## 7. Extend carefully
Try adding a new question, an additional accepted answer, or a new deterministic check. Add a test for every new rule. For reproducible comparisons, record model name, prompt, dataset version, temperature, and timestamp.

## Known limitations
- No semantic judge or embedding similarity is included.
- API calls are sequential and a network failure stops the run.
- The sample dataset is tiny and is only a teaching example.
- A model can change behind a provider's model alias, so save run metadata when comparing results.
