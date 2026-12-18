# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Pin historical report tests to the exact source used for their captures.

Production gates continue to use the current Pine files.
"""
import hashlib
from pathlib import Path
import sys
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "forPhan/scripts"))
from tv_audit_capture import SOURCES

SNAPSHOT = ROOT / "forPhan/kiem-thu/fixtures/forPhan-v1.0.1-historical.pine"
SHA256 = "a962fd7dfcc2dfa1a4f2fb49719f7176e11699a103a8ec37f759bdb30096ee2a"
_patch = None


def setUpModule():
    global _patch
    if hashlib.sha256(SNAPSHOT.read_bytes()).hexdigest() != SHA256:
        raise ValueError("Historical Pine fixture hash mismatch")
    _patch = patch.dict(SOURCES, {"for": SNAPSHOT})
    _patch.start()


def tearDownModule():
    if _patch:
        _patch.stop()
