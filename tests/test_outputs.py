import json
from pathlib import Path


def test_report_exists():
    """The agent produced a report file."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_nonempty():
    """The report file is not empty."""
    assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"


def test_report_valid_json():
    """The report file contains valid JSON."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert isinstance(data, dict), "report.json must be a JSON object"


def test_total_requests():
    """The total request count is correct."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("total_requests") == 6, f"expected 6 total requests, got {data.get('total_requests')}"


def test_unique_ips():
    """The unique IP count is correct."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("unique_ips") == 3, f"expected 3 unique IPs, got {data.get('unique_ips')}"


def test_top_path():
    """The most visited path is identified correctly."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("top_path") == "/index.html", f"expected /index.html as top path, got {data.get('top_path')}"
