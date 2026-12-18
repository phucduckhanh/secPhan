"""Release gate: prevents calling forPhan v1.0.0 validated too early."""


REQUIRED = ("native_compile", "raw_ohlc", "comparison", "walk_forward")


def release_status(receipts):
    status = {key: bool(receipts.get(key, False)) for key in REQUIRED}
    status["ready"] = all(status.values())
    status["blocked_by"] = tuple(key for key in REQUIRED if not status[key])
    return status

