# NanoGPT Evaluation Lab

A beginner-friendly project for measuring how well an LLM answers a fixed set of questions. It sends prompts to NanoGPT, checks answers against documented expected-answer rules, and writes a JSON report.

## What you will learn

- Why AI applications need repeatable evaluations.
- How to build a small representative dataset.
- How to separate model execution from scoring.
- How exact and contains checks work—and where they fail.
- Why individual failures matter more than one aggregate percentage.
- How to test the evaluation pipeline without paid model calls.

## Architecture

    questions.json -> dataset validation
                         |
                         v
                  NanoGPT client
                         |
                         v
                  model responses
                         |
                         v
                   scoring rules
                         |
                         v
              per-example result objects
                         |
                         v
                  JSON evaluation report

## Quick start

    git clone https://github.com/milos-dev1/nanogpt-evaluation-lab.git
    cd nanogpt-evaluation-lab
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -e ".[dev]"
    cp .env.example .env

Set your NanoGPT key and model in .env, then run:

    python -m app

The report is written under reports/. A live evaluation uses API credits.

## Run tests without an API key

    pytest -q

The tests use fake answer functions and temporary files.

## Learning chapters

- [Chapter 1 — Understanding LLM Evaluation](docs/01-concepts.md)
- [Chapter 2 — Build the Evaluation Lab](docs/02-build-guide.md)

## Important limitations

The starter uses simple string-based scoring. It cannot reliably judge paraphrases, reasoning quality, or factual correctness. A small dataset is a teaching example, not proof of general model quality. Record model ID, prompt version, dataset version, settings, and timestamp when comparing runs.
