"""Minimal Logger and Questions over the same experimental Writer."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from .registry import resolve
from .frames import expand_facets, _load_vocabulary, decode_frame
from .writer import ReferenceWriter


class Service:
    version = "0.1-lab"
    form = ""

    def __init__(self, writer: ReferenceWriter):
        self.writer = writer

    def describe(self):
        registry_dir = Path(__file__).resolve().parent.parent / "registry"
        name = "questions" if self.form == "question" else "logger"
        if self.writer.pin["stream_revision"].startswith("f43a4b4"):
            name += "-f43a4b4"
        pins = json.loads((registry_dir / "pins.json").read_text())
        declaration = resolve(registry_dir / (name + ".json"), pins[name])
        return {"declaration": declaration, "service": self.form, "version": self.version, "standing": "lab", "experimental": True,
                "operations": ["describe", "capture", "capture_frame", "capture_json_frame", "list", "inspect"],
                "bridge": "assemble-lab/capture-v3",
                "material_states": {"observed": ["present-verified", "missing", "corrupt", "unavailable"],
                                    "declared_unmapped": ["withheld", "deleted", "pending"]},
                "limitations": ["synthetic board", "pinned lab kernel",
                                "caller is a local identity label, not authentication",
                                "act encoding is pinned reference JSON, not a Stream wire claim",
                                "no adopted application kind or full bridge conformance"]}

    def capture(self, *, caller: str, request_key: str, source: str, original: bytes,
                sensitivity="unknown", rights="unknown", target_owner=None, ingress=None):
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
                                  rights=rights, target_owner=target_owner, ingress=ingress)

    def capture_frame(self, *, caller, request_key, source, original, facets,
                      sensitivity="unknown", rights="unknown", target_owner=None, atomic=False, ingress=None):
        if atomic is not False:
            raise ValueError("atomic frame execution is not implemented")
        # Validate the frame shell before capture; individual facet failures are partial outcomes.
        if not isinstance(facets, list) or len(facets) > 32:
            raise ValueError("facets must be a bounded array")
        vocabulary, vocabulary_hash = _load_vocabulary()  # fail before capture if missing or stale
        # A contradictory sensitivity assertion must not permit inline disclosure.
        for facet in facets:
            if (isinstance(facet, dict) and facet.get("kind") == "sensitivity"
                    and facet.get("value") in vocabulary["sensitivity"]["values"]
                    and facet["value"] != sensitivity):
                raise ValueError("sensitivity facet conflicts with envelope policy")
        capture = self.capture(caller=caller, request_key=request_key, source=source, original=original,
                               sensitivity=sensitivity, rights=rights, target_owner=target_owner, ingress=ingress)
        # The receipt states which evidence survives a restart. A frame is not an act.
        capture_status = capture["status"]
        durability = {"accepted_record_only": "durable_act_log", "refused": "durable_refusal_log",
                      "request_conflict": "reconstructible_from_prior_request", "unknown": "unknown"}
        receipt = {"format": "assemble-lab/frame-receipt-v1", "capture_evidence": durability[capture_status],
                   "facet_evidence": "derived_not_durable", "facet_acts_submitted": 0,
                   "vocabulary": {"id": "assemble.facet-vocabulary", "version": "1-lab",
                                  "hash": vocabulary_hash, "authority": "none"},
                   "recovery": ("inspect durable journals before retry" if capture_status == "unknown"
                                else "recover capture by request key; facet outcomes require original frame and vocabulary")}
        if capture_status != "accepted_record_only":
            return {"status": "partial", "capture": capture,
                    "facets": [{"index": i, "status": "not_attempted", "reason": "capture_not_accepted"}
                               for i in range(len(facets))], "atomic": False, "receipt": receipt}
        context = {"board": self.writer.board, "sector_profile_hash": self.writer.profile_hash,
                   "ingress_caller": caller, "source": source, "capture_request_key": request_key,
                   "vocabulary_hash": vocabulary_hash, "sensitivity": sensitivity, "rights": rights,
                   "capture_target_owner": ({"state": "configured_board_owner"} if target_owner is None
                                            else {"state": "explicit", "value": target_owner}),
                   "ingress": ({"state": "declared_label", "value": ingress.describe()} if ingress
                               else {"state": "not_supplied"})}
        outcomes = expand_facets(facets, capture["record"], allowed_assertors={self.writer.stream_principal},
                                 vocabulary=vocabulary, context=context)
        return {"status": "partial" if outcomes else "complete", "capture": capture,
                "facets": outcomes, "atomic": False, "receipt": receipt}

    def capture_json_frame(self, raw):
        """Decode a transport frame before any capture or material write."""
        return self.capture_frame(**decode_frame(raw))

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
