def count_log_levels(log_levels):
    if not log_levels:
        return {}
    severity = {}
    for level in log_levels:
        level = level.upper()
        if level in severity:
            severity[level] += 1
        else:
            severity[level] = 1
    return severity


log_levels = ["INFO", "ERROR", "INFO", "info"]

print(count_log_levels(log_levels))