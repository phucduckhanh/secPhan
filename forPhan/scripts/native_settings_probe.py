#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Generate Pine probes that attest to default signal settings in the same log."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import tempfile

from tv_audit_capture import SOURCES, probe, read_capture, sha
from native_holdout_gate import evaluate

INPUT = re.compile(r'^(\w+)\s*=\s*input\.(\w+)\(("(?:[^"\\]|\\.)*"|true|false|#[0-9a-fA-F]{6}(?:[0-9a-fA-F]{2})?|-?\d+(?:\.\d+)?)\s*[,)]', re.M)


def defaults(tag):
    source = SOURCES[tag].read_text()
    matches = list(INPUT.finditer(source))
    count = len(re.findall(r'\binput\.', source))
    if not matches or len(matches) != count:
        raise ValueError("Unrecognized signal input declaration")
    values = []
    for m in matches:
        name, kind, literal = m.groups()
        if kind != "color":
            json.loads(literal)
        if kind not in ("bool", "int", "float", "string", "timeframe", "color"):
            raise ValueError("Unsupported input type: " + kind)
        values.append((name, literal))
    if len({name for name, _ in values}) != len(values):
        raise ValueError("Duplicate input")
    return values


def generate(tag):
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / "probe.pine"
        probe(tag, path)
        base = path.read_text()
    checks = "\nbool fpDefaultsMatch = true\n"
    for name, literal in defaults(tag):
        checks += f"fpDefaultsMatch := fpDefaultsMatch and {name} == {literal}\n"
    prefix = base + checks
    digest = hashlib.sha256(prefix.encode()).hexdigest()
    receipt = (f'if barstate.islastconfirmedhistory\n'
               f'    log.info("FPSET1|{tag}|{sha(SOURCES[tag])}|{digest}|" + '
               'str.tostring(time) + "|" + (fpDefaultsMatch ? "1" : "0") + "|END")\n')
    return prefix + receipt, digest


def verify(path, tag):
    _, digest = generate(tag)
    text = path.read_text(errors="replace")
    matches = re.findall(r"FPSET1\|[^\s]*?\|END", text)
    if len(matches) != 1:
        raise ValueError("Exactly one settings receipt is required")
    fields = matches[0].split("|")
    if (len(fields) != 7 or fields[:4] != ["FPSET1", tag, sha(SOURCES[tag]), digest]
            or fields[5:] != ["1", "END"]):
        raise ValueError("Invalid receipt or nondefault signal settings")
    rows = read_capture(path, tag)
    if int(fields[4]) not in {r["time"] for r in rows}:
        raise ValueError("Settings receipt is outside captured bars")
    return dict(probe_prefix_sha256=digest, checked_inputs=len(defaults(tag)), capture_sha256=sha(path))


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="command", required=True)
    gen = sub.add_parser("probe")
    gen.add_argument("tag", choices=SOURCES)
    gen.add_argument("out", type=Path)
    run = sub.add_parser("evaluate")
    run.add_argument("--plan", type=Path, required=True)
    run.add_argument("--symbol", required=True)
    run.add_argument("--timeframe", required=True)
    run.add_argument("--pair", nargs=2, type=Path, action="append", required=True)
    run.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    if args.command == "probe":
        if args.out.resolve() in {p.resolve() for p in SOURCES.values()}:
            p.error("Refusing to overwrite production Pine")
        args.out.write_text(generate(args.tag)[0])
    else:
        receipts = [dict(sec=verify(s, "sec"), **{"for": verify(f, "for")}) for s, f in args.pair]
        result = evaluate(json.loads(args.plan.read_text()), args.pair, args.symbol, args.timeframe)
        result.update(plan_sha256=sha(args.plan), settings_receipts=receipts)
        args.out.write_text(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
