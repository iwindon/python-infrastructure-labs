import pytest

def classify_server(server):
    cpu = server.get("cpu")
    memory = server.get("memory")

    if cpu is None or memory is None:
        return "UNKNOWN"
    elif cpu >= 90 or memory >= 90:
        return "CRITICAL"
    elif cpu >= 80 or memory >= 80:
        return "WARNING"
    else:
        return "HEALTHY"

@pytest.mark.parametrize("server, expected", [
    ({"cpu": 45, "memory": 62}, "HEALTHY"),
    ({"cpu": 85, "memory": 65}, "WARNING"),
    ({"cpu": 50, "memory": 92}, "CRITICAL"),
    ({"cpu": 90, "memory": 90}, "CRITICAL"),
    ({"cpu": 75}, "UNKNOWN"),
    ({"memory": 50}, "UNKNOWN")
])

def test_classify_server(server, expected):
    result = classify_server(server)
    assert result == expected