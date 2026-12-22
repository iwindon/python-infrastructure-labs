def longest_server(servers):
    if not servers:
        return []
    max_length = 0
    longest_server = []
    for server in servers:
        if len(server) > max_length:
            longest_server = []
            longest_server.append(server)
            max_length = len(server)

        elif len(server) == max_length:
            longest_server.append(server)
    return longest_server

servers = ["saturn", "tethys", "pandora", "neptune", "tethys"]

print(longest_server(servers))

servers = ["a", "bb", "ccc", "dd", "eee", "f"]

print(longest_server(servers))
