def check_cpu(servers, threshold=80):
    high_cpu = []
    for name, cpu in servers.items():
        if cpu >= threshold:
            high_cpu.append(name)
    return high_cpu

servers = {
    "saturn": 45,
    "tethys": 82,
    "pandora": 67,
    "dns-primary": 91
}

print (check_cpu(servers))
print (check_cpu(servers, 90))
