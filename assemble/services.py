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
        return {"service": self.form, "version": self.version, "standing": "lab", "experimental": True,
                "operations": ["describe", "capture", "list", "inspect"],
                "bridge": "assemble-lab/capture-v2",
                "material_states": {"observed": ["present-verified", "missing", "corrupt", "unavailable"],
                                    "declared_unmapped": ["withheld", "deleted", "pending"]},
                "limitations": ["synthetic board", "pinned lab kernel",
                                "caller is a local identity label, not authentication",
                                "act encoding is pinned reference JSON, not a Stream wire claim",
                                "no adopted application kind or full bridge conformance"]}

    def capture(self, *, caller: str, request_key: str, source: str, original: bytes,
                sensitivity="unknown", rights="unknown", target_owner=None):
        if not isinstance(source, str) or not source.strip():
            raise ValueError("source attribution must be explicit")
        if not isinstance(caller, str) or not caller:
            raise ValueError("caller must be explicit")
        if not isinstance(original, bytes):
            raise ValueError("original must be bytes")
        digest = hashlib.sha256(original).hexdigest()
        candidate = {"actor": self.writer.stream_principal, "source": source, "digest": digest,
                     "form": self.form, "request_key": request_key}
        return self.writer.submit(caller=caller, request_key=request_key,
                                  payload=candidate, artifact=original, sensitivity=sensitivity,
                                  rights=rights, target_owner=target_owner)

    def list(self, *, caller: str):
        return self.writer.records(caller=caller, form=self.form)

    def inspect(self, *, caller: str, record: str):
        listing = self.list(caller=caller)
        found = next((r for r in listing["records"] if r["record"] == record), None)
        if found is None:
            raise FileNotFoundError("record unavailable in this scope")
        state = self.writer.material_state(caller=caller, record=record)
        result = {"record": found, "material": state, "experimental": True}
        if state["state"] == "present-verified":
            result["original"] = self.writer.artifact(caller=caller, reference=found["artifact"])
        return result


class Logger(Service):
    form = "activity"


class Questions(Service):
    form = "question"
