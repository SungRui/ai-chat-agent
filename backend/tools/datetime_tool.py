from datetime import datetime, timezone


def get_current_datetime():
    now = datetime.now(timezone.utc)

    return {
        "iso": now.isoformat(),
        "date": now.date().isoformat(),
        "time": now.strftime("%H:%M:%S"),
        "timezone": "UTC",
    }
