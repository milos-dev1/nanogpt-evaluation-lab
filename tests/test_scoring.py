import pytest
from app.scoring import score_answer

def test_contains_ignores_case_and_punctuation():
    assert score_answer("The answer is PARIS!", "Paris", "contains")

def test_exact_normalizes_punctuation():
    assert score_answer("Hello, World!", "hello world", "exact")

def test_contains_does_not_match_partial_word():
    assert not score_answer("The capital is Parish.", "Paris", "contains")

def test_unknown_rule_is_rejected():
    with pytest.raises(ValueError):
        score_answer("a", "a", "semantic")
