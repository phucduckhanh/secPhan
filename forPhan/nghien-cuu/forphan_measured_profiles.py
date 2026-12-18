"""Danh mục hồ sơ đã khảo sát dùng làm whitelist cho forPhan.

Các hồ sơ này chỉ xác nhận bối cảnh đã đo; không tuyên bố tối ưu ngoài mẫu.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class MeasuredProfile:
    provider: str
    ticker: str
    timeframe: str
    atr_length: int
    atr_factor: float
    exit_rule: int  # 0 = khung xem; 1 = nhỏ hơn một bậc
    status: str = "surveyed"


MEASURED_PROFILES = (
    MeasuredProfile("OANDA", "XAUUSD", "45", 14, 2.0, 0),
    MeasuredProfile("OANDA", "XAGUSD", "45", 7, 3.0, 0),
    MeasuredProfile("BINANCE", "ETHUSDT", "45", 14, 2.0, 0),
    MeasuredProfile("BATS", "COST", "D", 14, 2.0, 0),
)


def find_profile(provider: str, ticker: str, timeframe: str):
    key = (provider.upper(), ticker.upper(), timeframe.upper())
    return next(
        (
            profile
            for profile in MEASURED_PROFILES
            if (profile.provider.upper(), profile.ticker.upper(), profile.timeframe.upper()) == key
        ),
        None,
    )

