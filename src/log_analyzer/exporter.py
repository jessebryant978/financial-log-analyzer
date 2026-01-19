import json
from datetime import datetime
from typing import Any


def _json_serializer(obj: Any):
    """
    Custom serializer for non-JSON types (e.g. datetime).
    """
    if isinstance(obj, datetime):
        return obj.isoformat()
    raise TypeError(f"Type {type(obj)} not serializable")


def export_to_json(report: dict, path: str):
    """
    Export analysis report to a JSON file.
    """
    with open(path, "w", encoding="utf-8") as f:
        json.dump(
            report,
            f,
            indent=2,
            default=_json_serializer
        )