# Chapter 1 — Understanding LLM Evaluation

## Why evaluation matters
A language model can produce a fluent answer that is incomplete, incorrect, or inconsistent. A few manual tests are useful while exploring, but they are difficult to repeat and compare. An evaluation set turns important questions into repeatable experiments.

## The evaluation loop
1. Write representative questions.
2. Record what a successful answer should contain.
3. Send each question to the model with fixed settings.
4. Score the response with a documented rule.
5. Inspect failures and compare runs.

## Dataset design
A dataset is a collection of examples. Each example in this project has an ID, question, expected answer, and scoring rule. IDs make failures easy to discuss. Include normal cases, edge cases, and questions that reflect real user needs. Keep the dataset small while learning, then expand it based on observed failures.

## Metrics
Accuracy here means passed examples divided by all examples. It is easy to explain, but it hides important detail: one critical failure can matter more than several trivial successes. Always read individual results, not just the percentage.

## Scoring rules
- `contains`: checks whether the normalized expected text appears in the answer.
- `exact`: compares normalized complete strings.

Normalization ignores case and punctuation. These rules are deterministic, cheap, and understandable. They do not understand meaning. A valid paraphrase can fail, while a misleading answer that happens to contain the expected word can pass.

## Better evaluation later
Possible next steps include multiple accepted answers, structured JSON checks, retrieval-grounding checks, human review, and model-based judging. Model judges can help with nuanced criteria but can also make mistakes and should be calibrated against human judgments.
