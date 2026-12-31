import json

json_data = '''
[
    {"name": "saturn", "cpu": 45},
    {"name": "plex-nas", "cpu": 85},
    {"name": "k3s-control", "cpu": 95}
]
'''

servers = json.loads(json_data)

for server in servers:
    print(server.get("name"),": ", server.get("cpu"), "%", sep="")