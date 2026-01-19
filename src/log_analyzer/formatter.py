def format_analysis(report: dict) -> str:
    lines = []

    def header(title):
        lines.append("")
        lines.append(title)
        lines.append("-" * len(title))

    lines.append("=" * 30)
    lines.append("📊 FINANCIAL LOG ANALYSIS")
    lines.append("=" * 30)

    # Total
    lines.append(f"\nTotal log entries: {report['total_logs']}")

    # Levels
    header("Log Levels")
    for level, count in report["levels"].items():
        lines.append(f"{level:<8}: {count}")

    # Events
    header("Event Types")
    for event, count in report["events"].items():
        lines.append(f"{event:<25}: {count}")

    # Financial
    fin = report["financial"]
    header("Financial Summary")
    lines.append(f"Total revenue       : €{fin['total_revenue']:.2f}")
    lines.append(f"Transactions        : {fin['transaction_count']}")
    lines.append(f"Average transaction : €{fin['average_transaction']:.2f}")
    lines.append(f"Max transaction     : €{fin['max_transaction']:.2f}")

    lines.append("\nRevenue per currency:")
    for currency, amount in fin["revenue_per_currency"].items():
        lines.append(f"  {currency} : €{amount:.2f}")

    # Users
    users = report["users"]
    header("User Insights")
    lines.append("Top users by revenue:")
    for user_id, revenue in users["top_users_by_revenue"]:
        lines.append(f"  User {user_id} → €{revenue:.2f}")

    lines.append("\nUsers with most errors:")
    for user_id, count in users["users_with_most_errors"]:
        lines.append(f"  User {user_id} → {count} errors")

    # Time
    time = report["time"]
    header("Time Distribution")
    lines.append("Logs per hour:")
    for hour, count in sorted(time["logs_per_hour"].items()):
        lines.append(f"  {hour:02d}:00 → {count}")

    if time["busiest_hour"]:
        hour, count = time["busiest_hour"]
        lines.append(f"\nBusiest hour: {hour:02d}:00 ({count} logs)")

    # Fraud
    fraud = report["fraud"]
    header("Fraud Detection")
    lines.append(f"Fraud events        : {fraud['fraud_events']}")
    lines.append(f"Average risk score  : {fraud['average_risk_score']}")
    lines.append(f"Highest risk score  : {fraud['highest_risk_score']}")

    if fraud["most_flagged_users"]:
        lines.append("\nMost flagged users:")
        for user_id, count in fraud["most_flagged_users"]:
            lines.append(f"  User {user_id} → {count} flags")

    return "\n".join(lines)

def format_csv_analysis(report: dict) -> str:
    lines = []

    lines.append("\n=== EVENTS PER USER ===")
    for user, count in sorted(report["events_per_user"].items()):
        lines.append(f"{user:10} : {count}")

    lines.append("\n=== AVG DURATION PER SERVICE (ms) ===")
    for service, avg in sorted(report["avg_duration_per_service"].items()):
        lines.append(f"{service:15} : {avg}")

    lines.append("\n=== ERRORS PER DAY ===")
    for day, count in sorted(report["errors_per_day"].items()):
        lines.append(f"{day} : {count}")

    return "\n".join(lines)