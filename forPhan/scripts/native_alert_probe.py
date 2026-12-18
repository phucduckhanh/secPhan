#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Generate a disposable TradingView delivery probe without trading messages."""
import argparse
from pathlib import Path

from tv_audit_capture import SOURCES, sha

MARKER = 'string prefix = "forPhan 1.0.1'
CONDITION = 'if barstate.isrealtime and not sentAlerts.includes(key)'


def generate():
    source = SOURCES["for"].read_text()
    if source.count(MARKER) != 1 or source.count(CONDITION) != 1:
        raise ValueError("Alert implementation changed; review probe before generating")
    source = source.replace('indicator("forPhan v1.0.1", shorttitle = "forPhan v1.0.1"',
                            'indicator("forPhan alert TEST", shorttitle = "FP alert test"', 1)
    if 'indicator("forPhan alert TEST"' not in source:
        raise ValueError("Unexpected indicator identity")
    # Suppress all normal notifications in this temporary probe.
    source = source.replace(CONDITION, 'if str.startswith(key, "forPhan:DELIVERY_TEST:") and barstate.isrealtime and not sentAlerts.includes(key)', 1)
    test = ('// Temporary delivery test. Never sends trading messages.\n'
            'varip bool deliveryTestSent = false\n'
            'if barstate.isrealtime and not deliveryTestSent\n'
            f'    f_notify("forPhan:DELIVERY_TEST:" + str.tostring(time), "TEST forPhan delivery only | {sha(SOURCES["for"])} | " + syminfo.tickerid + " | " + timeframe.period + " | " + str.tostring(time))\n'
            '    deliveryTestSent := true\n')
    return source.replace(MARKER, test + MARKER, 1)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("out", type=Path)
    args = p.parse_args()
    if args.out.resolve() in {p.resolve() for p in SOURCES.values()}:
        p.error("Refusing to overwrite production Pine")
    args.out.write_text(generate())


if __name__ == "__main__":
    main()
