from health import classify_memory
from health import classify_cpu
from health import get_cpu_status
from health import check_servers
import pytest


data = {
"saturn": "79.9",
"tethys": "80.0",
"pandora": "89.9",
"dns-primary": "90.0",
"dns-secondary": "100.0",
"media-server": "100.1",
"backup-server": "unknown",
"panther": "-0.1",
"test1": 0,
"test2": 100,
"test3": None,
"test4": ""
}

results = classify_memory(data)

@pytest.mark.parametrize("value, expected", [
    (79.9, "HEALTHY"),
    (80.0, "WARNING"),
    (89.9, "WARNING"),
    (90.0, "CRITICAL"),
    (100.1, "UNKNOWN"),
    (None, "UNKNOWN")
])

def test_memory_classification(value, expected):
    data = {"test-server": value}
    results = classify_memory(data)
    assert results["test-server"] == expected


def test_healthy_memory():

    assert results["saturn"] == "HEALTHY"
    assert results["test1"] == "HEALTHY"

def test_warning_memory():
    assert results["tethys"] == "WARNING"
    assert results["pandora"] == "WARNING"

def test_critical_memory():
    assert results["dns-primary"] == "CRITICAL"
    assert results["dns-secondary"] == "CRITICAL"
    assert results["test2"] == "CRITICAL"

def test_unknown_memory():
    assert results["media-server"] == "UNKNOWN"
    assert results["backup-server"] == "UNKNOWN"
    assert results["panther"] == "UNKNOWN"
    assert results["test3"] == "UNKNOWN"
    assert results["test4"] == "UNKNOWN"

@pytest.mark.parametrize("value, expected", [
    (45, "HEALTHY"),
    (80, "WARNING"),
    (89, "WARNING"),
    (90, "CRITICAL"),
    (100, "CRITICAL"),
    (-1, "INVALID"),
    (101, "INVALID"),
    ("hello", "INVALID"),
    (None, "INVALID"),
    (True, "INVALID"),
    (float("nan"), "INVALID"),
    (float("inf"), "INVALID"),
    (float("-inf"), "INVALID")
])

def test_classify_cpu(value, expected):
    data = classify_cpu(value)
    assert data == expected

@pytest.mark.parametrize("value, expected", [
    ({"cpu": 85}, "WARNING"),
    ({"cpu": 95}, "CRITICAL"),
    ({"memory": 70}, "INVALID"),
    (None, "INVALID"),
    (42, "INVALID")
])

def test_get_cpu_status(value, expected):
    result = get_cpu_status(value)
    assert result == expected

@pytest.mark.parametrize("value, expected", [
    ([{"name": "saturn", "cpu": 45}, {"name": "plex-nas", "cpu": 85}, {"name": "k3s-control", "cpu": 95},], ["HEALTHY", "WARNING", "CRITICAL"])
])

def test_check_servers_multiple(value, expected):
    result = check_servers(value)
    assert result == expected

@pytest.mark.parametrize("value, expected", [
    ([], [])
])

def test_check_servers_empty(value, expected):
    result = check_servers(value)
    assert result == expected
