import pytest
from app import calculate_metrics


def test_calculate_metrics_counts_log_lines():
    logs = """INFO Application started
ERROR Database connection failed
WARNING High memory usage"""

    result = calculate_metrics(logs)

    assert result["total"] == 3


def test_calculate_metrics_counts_errors():
    logs = """ERROR Database unavailable
Exception: Connection timeout
FATAL Application crashed"""

    result = calculate_metrics(logs)

    assert result["errors"] == 3


def test_calculate_metrics_counts_warnings():
    logs = """WARNING High memory usage
WARN Disk usage above threshold
INFO Application started"""

    result = calculate_metrics(logs)

    assert result["warnings"] == 2


def test_calculate_metrics_critical_severity():
    logs = "Kubernetes pod entered CrashLoopBackOff"

    result = calculate_metrics(logs)

    assert result["severity"] == "Critical"


def test_calculate_metrics_high_severity():
    logs = """ERROR Database unavailable
ERROR Connection timeout
ERROR Request failed"""

    result = calculate_metrics(logs)

    assert result["severity"] == "High"


def test_calculate_metrics_medium_severity():
    logs = "ERROR Database connection failed"

    result = calculate_metrics(logs)

    assert result["severity"] == "Medium"


def test_calculate_metrics_low_severity():
    logs = """INFO Application started
INFO Health check successful"""

    result = calculate_metrics(logs)

    assert result["severity"] == "Low"
