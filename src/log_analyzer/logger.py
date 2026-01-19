# log_analyzer/logger.py
import csv
import os

LOG_FILE = "financial_history.csv"


def log_to_csv(parsed_logs: list[dict]) -> None:
    """
    Append parsed log entries to a CSV file.
    Supports heterogeneous log entries by creating
    a unified set of CSV columns.
    """

    if not parsed_logs:
        return

    # 1. Bepaal alle mogelijke kolommen (unie van keys)
    fieldnames = set()
    for entry in parsed_logs:
        fieldnames.update(entry.keys())

    fieldnames = sorted(fieldnames)

    file_exists = os.path.isfile(LOG_FILE)

    with open(LOG_FILE, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=fieldnames,
            extrasaction="ignore"
        )

        # 2. Schrijf header alleen bij eerste keer
        if not file_exists:
            writer.writeheader()

        # 3. Zorg dat elke rij alle kolommen heeft
        for entry in parsed_logs:
            row = {key: entry.get(key, "") for key in fieldnames}
            writer.writerow(row)