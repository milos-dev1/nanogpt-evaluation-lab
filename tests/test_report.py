from app.models import Result
from app.report import build_report, save_report

def test_report_summary_and_file(tmp_path):
    results = [Result("1", "q", "a", "a", True, "exact"), Result("2", "q2", "b", "x", False, "exact")]
    report = build_report(results, "test-model")
    assert report["summary"]["accuracy"] == 0.5
    path = save_report(report, tmp_path)
    assert path.exists()
