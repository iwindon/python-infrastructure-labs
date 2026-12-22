servers = {
    "saturn": {
        "cpu": 45,
        "memory": 62,
        "disk": 71
    },
    "tethys": {
        "cpu": 92,
        "memory": 88,
        "disk": 85
    },
    "pandora": {
        "cpu": 67,
        "memory": 81,
        "disk": 59
    }
}

health = {
    "saturn": "HEALTHY",
    "tethys": "CRITICAL",
    "pandora": "WARNING",
    "dns-primary": "CRITICAL",
    "dns-secondary": "HEALTHY"
}

def check_health(servers, warning_threshold=80, critical_threshold=90):
    health = {}
    for name, server in servers.items():
        if server["memory"] >= critical_threshold or server["cpu"] >= critical_threshold:
            health[name] = "CRITICAL"
        elif server["memory"] >= warning_threshold or server["cpu"] >= warning_threshold:
            health[name] = "WARNING"
        else:
            health[name] = "HEALTHY"
    return health

#print(check_health(servers))

def count_health(health):
    counts = {}
    for name, level in health.items():
        if level in counts:
            counts[level] += 1
        else:
            counts[level] = 1
    return counts

#print(count_health(health))

def check_health_summary(servers):
    names = check_health(servers)
    results = count_health(names)
    return {"servers": names, "summary": results}

print (check_health_summary(servers))