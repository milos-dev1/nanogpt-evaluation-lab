"""Transparent baseline scoring rules; these are intentionally not an AI judge."""

import re

def normalize(text: str) -> str:
    """Lowercase and collapse punctuation/whitespace for fairer string checks."""
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()

def score_answer(actual: str, expected: str, check: str = "contains") -> bool:
    actual_norm = normalize(actual)
    expected_norm = normalize(expected)
    if check == "exact":
        return actual_norm == expected_norm
    if check == "contains":
        # Add boundaries so 'Paris' does not incorrectly match 'Parish'.
        return f" {expected_norm} " in f" {actual_norm} "
    raise ValueError(f"Unsupported check type: {check}")
