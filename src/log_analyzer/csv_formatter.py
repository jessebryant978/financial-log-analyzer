def format_csv_rows(rows: list[dict], limit: int = 20) -> str:
    """
    Formats CSV rows into a readable table for terminal output.
    """

    if not rows:
        return "No log entries found."

    # Normaliseer headers (None → "")
    raw_headers = list(rows[0].keys())
    headers = [h if isinstance(h, str) and h.strip() else "<empty>" for h in raw_headers]

    # Bepaal kolombreedtes
    col_widths = {}
    for h in headers:
        col_widths[h] = max(
            len(h),
            max(len(str(row.get(h, ""))) for row in rows)
        )

    def format_row(row: dict) -> str:
        return " | ".join(
            str(row.get(h if h != "<empty>" else None, "")).ljust(col_widths[h])
            for h in headers
        )

    lines = []

    # Header
    header_row = {h: h.upper() for h in headers}
    lines.append(format_row(header_row))
    lines.append("-" * (sum(col_widths.values()) + 3 * (len(headers) - 1)))

    # Data
    for row in rows[:limit]:
        lines.append(format_row(row))

    if len(rows) > limit:
        lines.append(f"\n... showing first {limit} of {len(rows)} rows")

    return "\n".join(lines)