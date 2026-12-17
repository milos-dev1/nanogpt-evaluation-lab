"""Command-line entry point for the evaluation lab."""

from app.client import NanoGPTClient
from app.config import settings
from app.evaluator import load_dataset, run_evaluation
from app.report import build_report, save_report

def main() -> None:
    client = NanoGPTClient(settings.api_key, settings.base_url, settings.model)
    examples = load_dataset(settings.dataset_path)
    results = run_evaluation(examples, client.answer)
    report = build_report(results, settings.model)
    path = save_report(report, settings.report_dir)
    summary = report["summary"]
    print(f"Model: {settings.model}")
    print(f"Passed: {summary['passed']}/{summary['total']} ({summary['accuracy']:.0%})")
    print(f"Report: {path}")

if __name__ == "__main__":
    main()
