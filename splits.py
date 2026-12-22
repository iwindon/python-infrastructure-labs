#message = "WARNING: High memory usage"

#parts = message.split(":")
#logs = {parts[0].upper(): parts[1].strip()}
#logs = parts[0].strip().upper()
#print (logs)

def log_data(logs):
    normalized = {}
    nologs = {}

    for name, message in logs.items():
        severity = message.split(":")[0].strip().upper()
        if severity:
            normalized[name] = severity
        else:
            nologs[name] = "No logs available"
    return normalized, nologs


logs = {
    "saturn": " error: disk full ",
    "tethys": " warning: high cpu ",
    "pandora": " info: backup completed "
}

logs = {
    "saturn": " error: disk full ",
    "tethys": "",
    "pandora": " info: backup completed "
}

print(log_data(logs))

def check_server_health(servers, threshold=80):
    high_cpu = {}
    for name, cpu in servers.items():
        if cpu >= threshold:
            high_cpu[name] = cpu
    return high_cpu

servers = {
    "saturn": 45,
    "tethys": 92,
    "pandora": 67,
    "dns-primary": 88,
    "dns-secondary": 23
}

print(check_server_health(servers))