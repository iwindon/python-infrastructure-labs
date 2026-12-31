import json

from health import get_cpu_status

with open("servers.json", "r", encoding="utf-8") as file:
    servers = json.load(file)

data = []
for server in servers:
    data.append({"name": server.get("name"), "cpu": server.get("cpu"), "status": get_cpu_status(server)})

with open("server_report.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)
