"""JSON activity history for local prototype use."""
import json
from pathlib import Path
from datetime import datetime, timezone

DEFAULT_HISTORY_FILE = Path(__file__).resolve().parent.parent / "data" / "activity_history.json"

def save_activity(activity: str, status: str, details: str = "",
                  history_file: Path = DEFAULT_HISTORY_FILE) -> dict:
    history_file = Path(history_file)
    history_file.parent.mkdir(parents=True, exist_ok=True)
    records = get_history(history_file)
    record = {
        "activity": activity,
        "status": status,
        "details": details,
        "time": datetime.now(timezone.utc).isoformat(),
    }
    records.append(record)
    history_file.write_text(json.dumps(records, indent=2), encoding="utf-8")
    return record

def get_history(history_file: Path = DEFAULT_HISTORY_FILE) -> list:
    history_file = Path(history_file)
    if not history_file.exists():
        return []
    try:
        data = json.loads(history_file.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []
