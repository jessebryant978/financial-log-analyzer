from datetime import datetime


def parse_log_line(line: str) -> dict | None:
    """
    Parse a single log line into a dictionary.
    Returns None if the line is invalid.
    """
    line = line.strip()
    if not line:
        return None

    parts = line.split()
    if len(parts) < 4:
        return None

    # fixed positions
    timestamp_str = f"{parts[0]} {parts[1]}"
    level = parts[2]
    event = parts[3]

    try:
        timestamp = datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return None

    data = {
        "timestamp": timestamp,
        "level": level,
        "event": event,
    }

    # key=value pairs
    for item in parts[4:]:
        if "=" not in item:
            continue

        key, value = item.split("=", 1)

        # try to cast value
        if value.isdigit():
            value = int(value)
        else:
            try:
                value = float(value)
            except ValueError:
                pass

        data[key] = value

    return data