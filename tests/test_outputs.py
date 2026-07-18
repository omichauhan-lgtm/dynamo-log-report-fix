import json
from pathlib import Path


def test_success_criterion_1():
    """Verifies Success Criterion 1: The output file `/app/report.json` exists and is a valid JSON document."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "The report file does not exist."
    try:
        with open(report_path) as f:
            json.load(f)
    except json.JSONDecodeError as e:
        assert False, f"The report file is not a valid JSON document: {e}"


def test_success_criterion_2():
    """Verifies Success Criterion 2: The JSON document contains the keys `total_requests`, `unique_ips`, and `top_path`."""
    with open("/app/report.json") as f:
        data = json.load(f)
    for key in ["total_requests", "unique_ips", "top_path"]:
        assert key in data, f"The JSON document is missing key: {key}"


def test_success_criterion_3():
    """Verifies Success Criterion 3: The parsed values are correct: `total_requests` is `6`, `unique_ips` is `3`, and `top_path` is `\"/index.html\"`."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("total_requests") == 6, f"Incorrect total_requests: {data.get('total_requests')}"
    assert data.get("unique_ips") == 3, f"Incorrect unique_ips: {data.get('unique_ips')}"
    assert data.get("top_path") == "/index.html", f"Incorrect top_path: {data.get('top_path')}"


