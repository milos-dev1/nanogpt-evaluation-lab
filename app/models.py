"""Small data structures used by the evaluation pipeline."""

from dataclasses import asdict, dataclass
from typing import Any

@dataclass
class Example:
    id: str
    question: str
    expected: str
    check: str = "contains"

@dataclass
class Result:
    id: str
    question: str
    expected: str
    actual: str
    passed: bool
    check: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
