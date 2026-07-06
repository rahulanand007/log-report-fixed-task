import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "Criterion 1 failed: /app/report.json was not created"
    try:
        return json.loads(REPORT_PATH.read_text())
    except json.JSONDecodeError as exc:
        raise AssertionError("Criterion 1 failed: /app/report.json is not valid JSON") from exc


def test_report_schema():
    """Verifies success criterion 1: create /app/report.json as a JSON object with exactly total_requests, unique_ips, and top_path."""
    report = load_report()
    assert isinstance(report, dict), "report must be a JSON object"
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Verifies success criterion 2: total_requests is 6."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Verifies success criterion 3: unique_ips is 3."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Verifies success criterion 4: top_path is /index.html."""
    report = load_report()
    assert report["top_path"] == "/index.html"
