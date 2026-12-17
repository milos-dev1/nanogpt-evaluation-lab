# Chapter 1 — Understanding LLM Evaluation

This chapter explains why language-model applications need systematic evaluation, how to design a small test dataset, and what the metrics in this starter can—and cannot—tell you.

## 1. Why evaluation matters

A language model can produce a fluent answer that is incomplete, incorrect, inconsistent, or unrelated to the question. A few manual tests are useful during exploration, but they are difficult to repeat and compare.

Evaluation turns important questions into repeatable experiments. Instead of asking "does this model seem good?", you can ask "how often does this version pass the same 30 representative examples under the same scoring rules?"

Evaluation does not make a model correct. It gives you evidence about its behavior.

## 2. The evaluation loop

1. Define the task and what a successful answer means.
2. Write representative questions.
3. Record expected answers or acceptance criteria.
4. Send each question to the model with recorded settings.
5. Score each response with a documented rule.
6. Inspect failures and compare runs.
7. Improve the prompt, model, retrieval, or application code.
8. Repeat the same evaluation to see whether the change helped.

The key is to keep the test set stable while you compare one change at a time.

## 3. Dataset design

A dataset is a collection of examples. Each example in this project has:
- A stable ID.
- A question sent to the model.
- An expected answer.
- A check type such as exact or contains.

IDs make failures easy to discuss and reproduce. A useful dataset should include:
- Common questions users actually ask.
- Edge cases and boundary conditions.
- Questions with short and long answers.
- Ambiguous questions, if ambiguity is part of the task.
- Negative cases where the correct behavior is to say "I don't know."

Avoid building a dataset that only contains examples the current model already handles well. That creates a misleading impression of quality.

## 4. What does a pass mean?

A passing example means only that the answer satisfied the configured scoring rule. It does not necessarily mean the answer is factually correct, safe, complete, or useful.

For example, a contains check for the word "Paris" may pass an answer that includes Paris but gives the wrong population. The metric is doing exactly what you asked it to do; the problem is that the check is too weak for the task.

Write the scoring rule before looking at model output. Otherwise it is tempting to change the rules until the current model appears successful.

## 5. The starter's scoring rules

### Contains

The contains check normalizes the answer and expected phrase by lowercasing and replacing punctuation with spaces. It then checks whether the complete expected phrase appears as a phrase in the answer.

This is stronger than a raw substring check because "Paris" should not match "Parish". It is still a lexical check, not a semantic one.

### Exact

The exact check compares the normalized full answer with the normalized expected answer. It is appropriate for tasks where a specific short output is required, but too strict for open-ended responses.

### Normalization

Normalization makes comparisons less sensitive to capitalization and punctuation. It does not understand synonyms, grammar, factual correctness, or context.

## 6. Metrics and interpretation

The simplest summary metric is pass rate:

    pass rate = number of passing examples / number of evaluated examples

For example, if 18 of 20 examples pass, the pass rate is 90%.

A percentage hides important information:
- Which questions failed?
- Are failures concentrated in one category?
- Did a critical safety example fail?
- Did the model produce a correct paraphrase that the scorer rejected?
- Did it pass by mentioning the expected phrase while giving an incorrect explanation?

Always inspect individual results and failure patterns, not only the summary percentage.

## 7. Why reproducibility matters

A model evaluation is an experiment. Record at least:
- Model ID and provider.
- Prompt and system instructions.
- Dataset version.
- Temperature and other generation settings.
- Date/time of the run.
- Scoring implementation version.
- Any retrieval or tool configuration.

A provider may update a model behind an alias. Two runs with the same model name can therefore differ over time. Store the full response and metadata so you can investigate changes.

## 8. Deterministic checks versus model judges

| Approach | Advantages | Limitations |
|---|---|---|
| Exact/contains rules | Cheap, repeatable, easy to debug | Cannot judge meaning |
| Structured schema validation | Good for JSON and typed output | Does not prove factual correctness |
| Retrieval/source checks | Measures evidence selection | Does not prove the answer uses evidence correctly |
| Human review | Can judge nuance and usefulness | Takes time and needs clear criteria |
| Model-based judge | Can assess flexible natural language | Judge can be biased, inconsistent, or wrong |

This starter intentionally uses deterministic string checks. A model judge is a future experiment, not a replacement for carefully designed tests and human review.

## 9. Evaluation is not one metric

Different application types need different tests:
- A RAG system needs retrieval quality, groundedness, and answer relevance.
- A tool-using agent needs tool-selection accuracy, argument validity, and successful task completion.
- A multimodal system needs image-question coverage and visual fact checking.
- A voice assistant needs transcription quality, response quality, latency, and speech usability.

Do not use a single pass-rate number to claim that an entire AI system is reliable.

## Check your understanding

1. What does a passing contains check actually prove?
2. Why should you inspect individual failures?
3. What information should be recorded to compare two runs?
4. When is exact matching appropriate?
5. Why can a model-based judge also be wrong?

**Next:** Chapter 2 walks through the dataset, client, evaluator, scorer, report, and tests.
