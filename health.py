memory_values = {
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

def convert_memory(memory_values):
    memory = {}
    for name, value in memory_values.items():
        try:
            if 0 <= float(value) <= 100:
                memory[name] = float(value)
            else:
                memory[name] = None
        except (ValueError, TypeError):
            memory[name] = None
    return memory

#print(convert_memory(memory_values))

def classify_memory(memory_values):
    memory = {}

    for name, value in memory_values.items():
        try:
            memory_float = float(value)
            if 0.0 <= memory_float <= 100.0:
                if memory_float >= 90.0:
                    memory[name] = "CRITICAL"
                elif 80.0 <= memory_float < 90.0:
                    memory[name] = "WARNING"
                else:
                    memory[name] = "HEALTHY"
            else:
                memory[name] = "UNKNOWN"
        except (ValueError, TypeError):
            memory[name] = "UNKNOWN"
    return memory

results = classify_memory(memory_values)

def classify_cpu(cpu):
    result = "INVALID"
    if type(cpu) == float or type(cpu) == int:
        if 0 <= cpu <= 100:
            if cpu >= 90:
                result = "CRITICAL"
            elif cpu >= 80:
                result = "WARNING"
            else:
                result = "HEALTHY"
    return result

server = {
    "hostname": "saturn",
    "cpu": 85,
    "memory": 72
}

def get_cpu_status(server):
    try:
        stats = classify_cpu(server["cpu"])
    except (TypeError, KeyError):
        stats = "INVALID"
    return stats

servers = [
    {"name": "saturn", "cpu": 45},
    {"name": "plex-nas", "cpu": 85},
    {"name": "k3s-control", "cpu": 95}
]

# non optimal code created during testing
#def check_servers(servers):
#    data = []
#    output = []
#    i = 0
#    while i < len(servers):
#         data.append(servers[i].get("cpu"))
#         output.append(get_cpu_status({"cpu":data[i]}))
#         i += 1
#    return output

#refactored function
def check_servers(servers):
    data = []
    for server in servers:
        data.append(get_cpu_status(server))
    return data


def find_problem_servers(servers):
    status = []
    for server in servers:
        cpu_status = get_cpu_status(server)
        if cpu_status in ("CRITICAL", "WARNING"):
            status.append(server.get("name"))
    return status

print (find_problem_servers(servers))
