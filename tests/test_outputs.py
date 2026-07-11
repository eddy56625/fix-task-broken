import json
from pathlib import Path


def test_report_saved():
    """Criterion 1: Output is saved as /app/report.json in valid JSON."""
    path = Path("/app/report.json")
    assert path.exists(), "report.json not found"
    with open(path) as f:
        data = json.load(f)
    assert isinstance(data, dict), "report.json must be a JSON object"


def test_total_requests():
    """Criterion 2: total_requests equals the number of log entries."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("total_requests") == 6, f"expected 6, got {data.get('total_requests')}"


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("unique_ips") == 3, f"expected 3, got {data.get('unique_ips')}"


def test_top_path():
    """Criterion 4: top_path is the most frequently requested path."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("top_path") == "/index.html", f"expected /index.html, got {data.get('top_path')}"
