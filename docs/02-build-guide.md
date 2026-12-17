# Chapter 2 — Build the NanoGPT Evaluation Lab

This chapter maps the evaluation concepts to the source code and shows how to run controlled experiments without making unnecessary paid API calls.

## 1. Install the project

Use Python 3.10 or newer.

    git clone https://github.com/milos-dev1/nanogpt-evaluation-lab.git
    cd nanogpt-evaluation-lab
    python3 -m venv .venv
    source .venv/bin/activate
    # Windows PowerShell: .venv\Scripts\Activate.ps1
    python -m pip install --upgrade pip
    pip install -e ".[dev]"
    cp .env.example .env

Add your NanoGPT API key to .env. The base URL and model are configurable because account availability and model identifiers can change.

## 2. Understand the architecture

    data/questions.json
          |
          v
    load_dataset()  ---> Example objects
          |
          v
    run_evaluation() ---> answer_fn(question)
          |                     |
          |                     v
          |                NanoGPT client
          |                     |
          |                     v
          |                chat completions
          v
    score_answer()
          |
          v
    Result objects ---> build_report() ---> JSON report

Each component has one job. The client communicates with NanoGPT. The evaluator coordinates examples. The scorer applies deterministic rules. The report summarizes the results.

## 3. Milestone A — Define the dataset

File: data/questions.json.

Each entry contains an ID, question, expected answer, and check type. The ID is important because it lets you compare the same example across different model runs.

Try adding a new question that represents a real user need. Include at least one edge case. Do not add only easy questions.

The dataset loader validates that the file is a JSON array and that every example has the required fields and a supported check type.

## 4. Milestone B — Configure the provider

Files: app/config.py and .env.example.

The configuration keeps secrets and model settings outside the source code. The API key should never be committed or exposed in the browser.

## 5. Milestone C — Build the NanoGPT client

File: app/client.py.

The client sends a chat-completions request containing the model ID, a user message, and deterministic generation settings. It extracts the assistant's response from the provider payload.

The client does not know about evaluation scores. Keeping provider communication separate makes it possible to replace the real client with a fake function during tests.

## 6. Milestone D — Load and evaluate examples

File: app/evaluator.py.

The evaluator performs two operations:
- load_dataset reads JSON and validates each example.
- run_evaluation calls a supplied answer function for each question, scores the returned answer, and stores a Result object.

The answer function is passed in rather than hard-coded. This is a small but important design decision: the evaluator can be tested with a fake function that returns known responses.

The current run is sequential. This is easy to follow and avoids introducing concurrency before the basic workflow is understood.

## 7. Milestone E — Implement scoring

File: app/scoring.py.

The normalize function lowercases text and removes punctuation differences. The contains rule checks for a complete normalized phrase; the exact rule compares the complete normalized strings.

Try these examples:
- Expected: Paris; actual: "The answer is Paris." — contains passes.
- Expected: Paris; actual: "The answer is Parish." — contains fails.
- Expected: 42; actual: "42!" — exact passes after normalization.
- Expected: 42; actual: "The answer is 42." — exact fails.

These rules are intentionally simple. Do not describe the resulting pass rate as a semantic correctness score.

## 8. Milestone F — Build the report

File: app/report.py.

The report combines run metadata, summary metrics, and individual example results. Keeping individual responses is essential: aggregate numbers tell you whether a run changed, while the examples help explain why.

Reports are written to a local reports directory. Do not commit real API responses if they contain private user data or confidential prompts.

## 9. Run an evaluation

Configure .env, then run:

    python -m app

The application sends each question to NanoGPT and writes a JSON report under reports/. A live run uses API credits and depends on provider availability.

## 10. Run tests without a provider key

    pytest -q

The tests use fake answer functions and temporary files. They verify dataset loading, scoring rules, report generation, and the evaluator's coordination logic without making paid model calls.

## 11. Design a useful experiment

A simple experiment:

1. Keep the dataset unchanged.
2. Run the baseline prompt and save the report.
3. Change only the system prompt or model setting.
4. Run the same dataset again.
5. Compare pass rate and each individual failure.
6. Decide whether the change improved the target behavior or merely changed the wording.

Do not change the prompt, model, dataset, and scoring rule at the same time. If several variables change, you will not know what caused the result.

## 12. Suggested Git commit learning sequence

Study the repository history in conceptual order:
1. Project scaffold and configuration.
2. Example and result data models.
3. Dataset loading and validation.
4. Deterministic scoring.
5. NanoGPT client.
6. Evaluation orchestration.
7. Report generation and CLI.
8. Tests, documentation, and cleanup.

For each commit, identify the new behavior and the test that protects it.

## 13. Improvements to try

- Add multiple accepted answers for one question.
- Add a JSON-schema validation check.
- Group results by question category.
- Add retry handling for transient provider errors.
- Record prompt and dataset hashes in the report.
- Add a human-review field for borderline answers.
- Add retrieval metrics for a RAG dataset.

For each new scoring rule, write tests for positive, negative, and boundary cases before using it in a benchmark.

## 14. Known limitations

- The sample dataset is intentionally tiny.
- The string-based scorer does not understand meaning.
- API calls are sequential and a network failure can stop the run.
- Provider model aliases can change over time.
- The project does not automatically determine factual correctness.

You have completed the starter when you can add an evaluation example, run the evaluator, inspect a report, explain what the scoring rule means, and run the test suite without a live NanoGPT request.
