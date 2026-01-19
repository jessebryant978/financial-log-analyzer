from collections import defaultdict
from datetime import datetime


def analyze_csv_history(rows: list[dict]) -> dict:
    """
    Analyze historical CSV log data.
    Returns:
    - events per user
    - average duration per service
    - errors per day
    """

    events_per_user = defaultdict(int)
    duration_per_service = defaultdict(list)
    errors_per_day = defaultdict(int)

    for row in rows:
        user = row.get("user_id")
        service = row.get("service")
        duration = row.get("duration_ms")
        level = row.get("level")
        timestamp = row.get("timestamp")

        # 1. Trends per user
        if user:
            events_per_user[user] += 1

        # 2. Gemiddelde duration per service
        if service and duration:
            try:
                duration_per_service[service].append(float(duration))
            except ValueError:
                pass

        # 3. Errors per dag
        if level == "ERROR" and timestamp:
            try:
                date = datetime.fromisoformat(timestamp).date().isoformat()
                errors_per_day[date] += 1
            except ValueError:
                pass

    avg_duration_per_service = {
        service: round(sum(values) / len(values), 2)
        for service, values in duration_per_service.items()
        if values
    }

    return {
        "events_per_user": dict(events_per_user),
        "avg_duration_per_service": avg_duration_per_service,
        "errors_per_day": dict(errors_per_day),
    }