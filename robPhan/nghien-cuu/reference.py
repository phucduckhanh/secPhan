"""Offline reference for the robPhan prototype. MT5 parity remains unverified."""
import math


def bars45(rows, server_offset_minutes):
    """Aggregate chronological, closed M15 server timestamps to UTC-aligned bars."""
    if server_offset_minutes % 15 or abs(server_offset_minutes) > 840:
        raise ValueError("invalid server offset")
    offset = server_offset_minutes * 60
    groups = {}
    previous = None
    for row in rows:
        t, o, h, l, c = row
        if previous is not None and t <= previous:
            raise ValueError("timestamps must increase")
        previous = t
        if not all(math.isfinite(v) for v in (o, h, l, c)) or not 0 < l <= min(o, c) <= max(o, c) <= h:
            raise ValueError("invalid OHLC")
        utc = t - offset
        if utc < 0 or utc % 900:
            raise ValueError("unaligned M15")
        start = utc // 2700 * 2700
        groups.setdefault(start, []).append((utc, o, h, l, c))
    result = []
    for start, group in groups.items():
        if [r[0] for r in group] != [start, start+900, start+1800]:
            continue
        result.append((start+offset, group[0][1], max(r[2] for r in group),
                       min(r[3] for r in group), group[-1][4]))
    return result


def directions(bars, length=10, factor=3.0):
    if length < 2 or factor <= 0:
        raise ValueError("invalid Supertrend parameters")
    atr = upper = lower = previous = None
    direction = -1
    out = []
    seed = []
    for _, _, high, low, close in bars:
        tr = high-low if previous is None else max(high-low, abs(high-previous), abs(low-previous))
        if atr is None:
            seed.append(tr)
            if len(seed) < length:
                out.append(None)
                previous = close
                continue
            atr = sum(seed)/length
        else:
            atr = (atr*(length-1)+tr)/length
        mid = (high+low)/2
        bu, bl = mid+factor*atr, mid-factor*atr
        if upper is None:
            upper, lower = bu, bl
        else:
            upper = bu if bu < upper or previous > upper else upper
            lower = bl if bl > lower or previous < lower else lower
            if direction == -1 and close > upper:
                direction = 1
            elif direction == 1 and close < lower:
                direction = -1
        out.append((direction, lower if direction == 1 else upper))
        previous = close
    return out


def risk_volume(budget, loss_per_min_lot, minimum, maximum, step):
    """Round down to the broker step and reject an oversized minimum lot."""
    if not all(math.isfinite(v) and v > 0 for v in
               (budget, loss_per_min_lot, minimum, maximum, step)) or maximum < minimum:
        return 0.0
    raw = min(budget / loss_per_min_lot * minimum, maximum)
    volume = math.floor(raw / step + 1e-9) * step
    if volume < minimum-1e-9 or volume/minimum * loss_per_min_lot > budget+0.01:
        return 0.0
    return round(volume, 8)
