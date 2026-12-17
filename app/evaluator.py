"""Load a dataset, ask the model, and score each answer."""

import json
from pathlib import Path
from typing import Callable

from app.models import Example, Result
from app.scoring import score_answer


def load_dataset(path: Path) -> list[Example]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, list):
        raise ValueError("Dataset must be a JSON array.")
    examples = []
    for item in raw:
        example = Example(**item)
        if not example.id or not example.question.strip() or not example.expected.strip():
            raise ValueError("Every example needs an id, question, and expected answer.")
        if example.check not in {"exact", "contains"}:
            raise ValueError(f"Unknown check type: {example.check}")
        examples.append(example)
    return examples


def run_evaluation(examples: list[Example], answer_fn: Callable[[str], str]) -> list[Result]:
    results = []
    for example in examples:
        actual = answer_fn(example.question)
        results.append(Result(
            id=example.id, question=example.question, expected=example.expected,
            actual=actual, passed=score_answer(actual, example.expected, example.check),
            check=example.check,
        ))
    return results
