"""Build and save a portable evaluation report."""

import json
from datetime import datetime, timezone
from pathlib import Path
from app.models import Result

def build_report(results: list[Result], model: str) -> dict:
    total = len(results)
    passed = sum(result.passed for result in results)
    return {
        "created_at": datetime.now(timezone.utc).isoformat(),
        "model": model,
        "summary": {"total": total, "passed": passed, "failed": total - passed,
                    "accuracy": round(passed / total, 4) if total else 0.0},
        "results": [result.to_dict() for result in results],
    }

def save_report(report: dict, directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / "latest-evaluation.json"
    path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\\n", encoding="utf-8")
    return path
