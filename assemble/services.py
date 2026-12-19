"""Minimal Logger and Questions over the same experimental Writer."""
from __future__ import annotations

import hashlib
from .writer import ReferenceWriter


class Service:
    version = "0.1-lab"
    form = ""

    def __init__(self, writer: ReferenceWriter):
        self.writer = writer

    def describe(self):
        return {"service": self.form, "version": self.version, "experimental": True,
                "operations": ["describe", "capture", "list", "inspect"],
                "bridge": "assemble-lab/reported-digest-v1",
                "limitations": ["synthetic board", "pinned lab kernel",
                                "caller is a local identity label, not authentication",
                                "not Stream conformance"]}

    def capture(self, *, caller: str, request_key: str, source: str, original: bytes):
        if not isinstance(source, str) or not source.strip():
            raise ValueError("source attribution must be explicit")
        if not isinstance(caller, str) or not caller:
            raise ValueError("caller must be explicit")
        if not isinstance(original, bytes):
            raise ValueError("original must be bytes")
        digest = hashlib.sha256(original).hexdigest()
        candidate = {"actor": caller, "source": source, "digest": digest,
                     "form": self.form, "request_key": request_key}
        return self.writer.submit(caller=caller, request_key=request_key,
                                  payload=candidate, artifact=original)

    def list(self, *, caller: str):
        return self.writer.records(caller=caller, form=self.form)

    def inspect(self, *, caller: str, record: str):
        listing = self.list(caller=caller)
        found = next((r for r in listing["records"] if r["record"] == record), None)
        if found is None:
            raise FileNotFoundError("record unavailable in this scope")
        original = self.writer.artifact(caller=caller, reference=found["artifact"])
        return {"record": found, "original": original, "experimental": True}


class Logger(Service):
    form = "activity"


class Questions(Service):
    form = "question"
