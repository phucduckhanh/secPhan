"""Canonical sensitivity policy shared by research/backtest tooling."""

MODE_POLICY = {
    "Bắt nhịp mạnh": {"breakout_length": 10, "require_activity": False},
    "Cân bằng": {"breakout_length": 20, "require_activity": True},
    "Bảo toàn": {"breakout_length": 30, "require_activity": True},
}


def policy_for(mode: str) -> dict:
    try:
        return dict(MODE_POLICY[mode])
    except KeyError:
        raise ValueError("unknown forPhan mode: " + mode)

