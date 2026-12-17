"""Transparent baseline scoring rules; these are intentionally not an AI judge."""

import re


def normalize(text: str) -> str:
    """Lowercase and collapse punctuation/whitespace for fairer string checks."""
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def score_answer(actual: str, expected: str, check: str = "contains") -> bool:
    """Apply one deterministic check to an actual and expected answer.

    Empty expected text is rejected because every string contains an empty
    phrase. Treating it as a pass would make the evaluation metric misleading.
    """
    actual_norm = normalize(actual)
    expected_norm = normalize(expected)

    if not expected_norm:
        raise ValueError("Expected answer must contain at least one letter or number.")

    if check == "exact":
        return actual_norm == expected_norm

    if check == "contains":
        # Word/phrase boundaries prevent "Paris" from matching "Parish".
        return f" {expected_norm} " in f" {actual_norm} "

    raise ValueError(f"Unsupported check type: {check}")
