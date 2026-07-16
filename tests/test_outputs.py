import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    return json.loads(REPORT_PATH.read_text(encoding="utf-8"))


def test_report_json_schema():
    """Success criterion 1: the output is a JSON object with exactly the required keys."""
    report = load_report()
    assert isinstance(report, dict)
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Success criterion 2: total_requests is the integer count of request records."""
    total_requests = load_report()["total_requests"]
    assert type(total_requests) is int
    assert total_requests == 6


def test_unique_ips():
    """Success criterion 3: unique_ips is the integer count of distinct client IPs."""
    unique_ips = load_report()["unique_ips"]
    assert type(unique_ips) is int
    assert unique_ips == 3


def test_top_path():
    """Success criterion 4: top_path is the most frequently requested path."""
    top_path = load_report()["top_path"]
    assert type(top_path) is str
    assert top_path == "/index.html"
