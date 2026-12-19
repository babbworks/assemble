"""Versioned local framing for accepted pinned-kernel acts and attempt receipts.

This framing is an Assemble lab format, not a Stream wire format or a seal.
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
from pathlib import Path

FORMAT = "assemble-lab-framed-log-v1"
ZERO = "0" * 64


class JournalError(RuntimeError):
    pass


class IncompleteTail(JournalError):
    pass


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                      allow_nan=False).encode("utf-8")


def act_bytes(kmod, act):
    return kmod.canonical_bytes(act.canonical())


def encoded_act(raw):
    return base64.b64encode(raw).decode("ascii")


def decoded_act(value):
    try:
        raw = base64.b64decode(value, validate=True)
        if base64.b64encode(raw).decode("ascii") != value:
            raise ValueError("noncanonical base64")
        return raw
    except (TypeError, ValueError) as exc:
        raise JournalError("invalid act encoding") from exc


def _write_all(fd, value):
    view = memoryview(value)
    while view:
        written = os.write(fd, view)
        if written <= 0:
            raise OSError("short journal write")
        view = view[written:]


class FramedJournal:
    def __init__(self, path):
        self.path = Path(path)

    def read(self):
        """Verify framing, ordering, chain and commit markers; never repair silently."""
        raw = self.path.read_bytes()
        if raw and not raw.endswith(b"\n"):
            raise IncompleteTail("journal has an uncommitted or damaged tail")
        records, prev = [], ZERO
        for number, line in enumerate(raw.splitlines(), 1):
            try:
                body, marker, commit = line.rsplit(b"\t", 2)
                if marker != b"COMMIT" or hashlib.sha256(body).hexdigest().encode("ascii") != commit:
                    raise ValueError("commit marker mismatch")
                entry = json.loads(body.decode("utf-8"))
                if encode(entry) != body or not isinstance(entry, dict):
                    raise ValueError("noncanonical frame")
                if (entry.get("format") != FORMAT or type(entry.get("sequence")) is not int
                        or entry.get("sequence") != number - 1):
                    raise ValueError("frame format or sequence mismatch")
                if entry.get("previous_frame") != prev:
                    raise ValueError("frame predecessor mismatch")
            except (ValueError, TypeError, UnicodeError, json.JSONDecodeError) as exc:
                raise JournalError(f"invalid committed frame at sequence {number - 1}") from exc
            prev = hashlib.sha256(body).hexdigest()
            records.append(entry)
        return records

    def sync(self):
        """Re-establish durability before trusting a frame after an unknown write."""
        fd = os.open(self.path, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)

    def append(self, entry, prior):
        """Caller holds the single-writer lock; fsync before reporting completion."""
        previous = hashlib.sha256(encode(prior[-1])).hexdigest() if prior else ZERO
        entry = {**entry, "format": FORMAT, "sequence": len(prior), "previous_frame": previous}
        body = encode(entry)
        frame = body + b"\tCOMMIT\t" + hashlib.sha256(body).hexdigest().encode("ascii") + b"\n"
        fd = os.open(self.path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
        try:
            _write_all(fd, frame)
            os.fsync(fd)
        finally:
            os.close(fd)
        return entry
