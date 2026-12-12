"""Date validation for provider ISO timestamps. No network or import side effects."""
from datetime import datetime, timezone, timedelta
VN = timezone(timedelta(hours=7))
def thuoc_ngay_vn(value, day):
    if not isinstance(value, str): return False
    try:
        stamp = datetime.fromisoformat(value.replace('Z', '+00:00'))
        if stamp.tzinfo is None: return False  # Unknown timezone must not be guessed.
        return stamp.astimezone(VN).date().isoformat() == str(day)
    except ValueError:
        return False
