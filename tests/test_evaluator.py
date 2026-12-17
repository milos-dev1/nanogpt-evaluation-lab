import json
import pytest
from app.evaluator import load_dataset, run_evaluation
from app.models import Example

def test_load_dataset(tmp_path):
    path = tmp_path / "data.json"
    path.write_text(json.dumps([{"id":"one","question":"Q?","expected":"A"}]))
    assert load_dataset(path)[0].id == "one"

def test_invalid_rule_is_rejected(tmp_path):
    path = tmp_path / "data.json"
    path.write_text(json.dumps([{"id":"one","question":"Q?","expected":"A","check":"semantic"}]))
    with pytest.raises(ValueError):
        load_dataset(path)

def test_run_evaluation_uses_injected_model_function():
    examples = [Example("x", "question", "answer", "contains")]
    result = run_evaluation(examples, lambda _: "An answer")
    assert result[0].passed
