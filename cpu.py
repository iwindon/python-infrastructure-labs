def highest_cpu(servers):
    highest_cpu = None
    highest_server = None

    for name, cpu in servers.items():
        if highest_cpu is None:
            highest_cpu = cpu
            highest_server = name
        elif cpu > highest_cpu:
            highest_cpu = cpu
            highest_server = name

    if highest_cpu is None:
        return None
    else:
        return {highest_server: highest_cpu}

servers = {
    "saturn": 45,
    "tethys": 82,
    "pandora": 67,
    "dns-primary": 91
}

print(highest_cpu(servers))
print(highest_cpu({}))
print(highest_cpu({"saturn": 45}))