#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Lower-cost historical probe. Production Pine and registered probes stay unchanged."""
import argparse
import hashlib
from pathlib import Path
import re

import native_settings_probe as original
from tv_audit_capture import SOURCES, read_capture, sha


def generate(tag):
    text, _ = original.generate(tag)
    marker = '\nif barstate.islastconfirmedhistory\n    log.info("FPSET1|'
    if text.count(marker) != 1:
        raise ValueError("Unexpected settings receipt structure")
    prefix = text.split(marker)[0]
    if prefix.count('bool fpDefaultsMatch = true\n') != 1:
        raise ValueError("Unexpected input check structure")
    prefix = prefix.replace('bool fpDefaultsMatch = true\n',
                            'bool fpDefaultsMatch = true\nif barstate.islastconfirmedhistory\n')
    prefix = re.sub(r'^(fpDefaultsMatch := .+)$', r'    \1', prefix, flags=re.M)
    if prefix.count('    fpDefaultsMatch := ') != len(original.defaults(tag)):
        raise ValueError("Incomplete input checks")
    if prefix.count('bar_index >= last_bar_index - 1199') != 1:
        raise ValueError("Unexpected capture window")
    # Logging fewer bars reduces probe overhead. Signal calculation history is unchanged.
    prefix = prefix.replace('bar_index >= last_bar_index - 1199', 'bar_index >= last_bar_index - 599')
    digest = hashlib.sha256(prefix.encode()).hexdigest()
    receipt = (f'\nif barstate.islastconfirmedhistory\n'
               f'    log.info("FPSET2|{tag}|{sha(SOURCES[tag])}|{digest}|" + '
               'str.tostring(time) + "|" + (fpDefaultsMatch ? "1" : "0") + "|END")\n')
    return prefix + receipt, digest


def verify(path, tag):
    text = path.read_text(errors="replace")
    if "FPSET2|" not in text:
        return original.verify(path, tag)
    matches = re.findall(r"FPSET2\|[^\s]*?\|END", text)
    _, digest = generate(tag)
    if len(matches) != 1:
        raise ValueError("Exactly one fast settings receipt required")
    fields = matches[0].split("|")
    if (len(fields) != 7 or fields[:4] != ["FPSET2", tag, sha(SOURCES[tag]), digest]
            or fields[5:] != ["1", "END"]):
        raise ValueError("Invalid fast settings receipt")
    rows = read_capture(path, tag)
    if int(fields[4]) not in {r["time"] for r in rows}:
        raise ValueError("Settings receipt is outside captured bars")
    return dict(probe_prefix_sha256=digest, checked_inputs=len(original.defaults(tag)),
                capture_sha256=sha(path), probe="fast_600")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("tag", choices=SOURCES)
    p.add_argument("out", type=Path)
    args = p.parse_args()
    if args.out.resolve() in {p.resolve() for p in SOURCES.values()}:
        p.error("Refusing to overwrite production Pine")
    args.out.write_text(generate(args.tag)[0])


if __name__ == "__main__":
    main()
