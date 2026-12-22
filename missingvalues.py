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
        "disk": 59
    }
}

def get_memory(servers):
    mem = {}
    for server, metric in servers.items():
        mem[server] = metric.get("memory") 
    return mem

#print(get_memory(servers))

servers = {
    "saturn": {"cpu": 45, "memory": 62},
    "tethys": {"cpu": 92},
    "pandora": {"cpu": 67, "memory": 0},
    "dns-primary": {"cpu": 12, "memory": None}
}

def missing_memory(servers):
    server = []
    for name, metric in servers.items():
        if metric.get("memory") is None:
            server.append(name)
    return server

print (missing_memory(servers))