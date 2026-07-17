import json
from pathlib import Path

REPORT = Path("/app/report.json")


def test_report_contents():
    """
    Success criterion 1 and 2: Create /app/report.json containing a valid JSON
    summary report with the correct access log statistics.
    """

    assert REPORT.exists(), "report.json was not created"

    data = json.loads(REPORT.read_text())

    assert data == {
        "total_requests": 6,
        "unique_ips": 3,
        "top_path": "/index.html",
    }