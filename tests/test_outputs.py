from pathlib import Path
import json


def test_report_exists():
    """The agent produced a report file."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_nonempty():
    """The report file is not empty."""
    assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"


def test_report_content():
    """The report file has the correct JSON structure."""
    report_path = Path("/app/report.json")
    try:
        with open(report_path, "r") as f:
            data = json.load(f)
    except json.JSONDecodeError:
        assert False, "report.json does not contain valid JSON"

    assert isinstance(data, dict), "report.json content is not a JSON object"
    assert "total_requests" in data, "report.json is missing 'total_requests' key"
    assert "client_requests" in data, "report.json is missing 'client_requests' key"
    assert "popular_pages" in data, "report.json is missing 'popular_pages' key"
