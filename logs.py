def count_logs(log_level):
    if not log_level:
        return {}

    info_count = 0
    error_count = 0
    warning_count = 0
    for level in log_level:
        if level.upper() == "WARNING":
            warning_count += 1
        elif level.upper() == "INFO":
            info_count += 1
        elif level.upper() == "ERROR":
            error_count += 1

    return {"INFO": info_count, "ERROR": error_count, "WARNING": warning_count}

print(count_logs([]))

logs = ["INFO", "ERROR", "WARNING", "INFO", "ERROR", "ERROR", "WARNING"]
print(count_logs(logs))

logs = ["CRITICAL"]
print(count_logs(logs))

