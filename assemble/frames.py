"""JSON batch frame planner; facet Stream bridges remain unimplemented.

The frame is a transport envelope, not an act and not an atomic transaction.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

def _load_vocabulary():
    directory = Path(__file__).resolve().parent.parent / "registry"
    raw = (directory / "facets.json").read_bytes()
    pin = json.loads((directory / "pins.json").read_text())["facets"]
    if "sha256:" + hashlib.sha256(raw).hexdigest() != pin:
        raise ValueError("facet vocabulary pin mismatch")
    doc = json.loads(raw)
    if (set(doc) != {"id", "version", "standing", "facets", "assertors", "authority"}
            or doc["id"] != "assemble.facet-vocabulary" or doc["version"] != "1-lab"
            or doc["standing"] != "lab" or doc["authority"] != "none"
            or doc["assertors"] != "explicit-configured-stream-principal-only"
            or set(doc["facets"]) != {"topic", "service", "sensitivity"}):
        raise ValueError("invalid facet vocabulary declaration")
    for entry in doc["facets"].values():
        if (set(entry) != {"values", "cardinality"} or entry["cardinality"] not in {"one", "many"}
                or not isinstance(entry["values"], list) or not entry["values"]
                or any(not isinstance(v, str) or not v for v in entry["values"])
                or len(set(entry["values"])) != len(entry["values"])):
            raise ValueError("invalid facet values or cardinality")
    return doc["facets"]


MAX_FACETS = 32


def expand_facets(facets, capture_digest, *, allowed_assertors, vocabulary=None):
    """Produce ordered, individually evaluated proposals with citation.

    Candidate proposals are not committed acts; a mapping and declared Stream
    kinds are still required. Authority never reads these values.
    """
    if not isinstance(facets, list) or len(facets) > MAX_FACETS:
        raise ValueError("facets must be a bounded array")
    if not isinstance(capture_digest, str) or len(capture_digest) != 64 or any(c not in "0123456789abcdef" for c in capture_digest):
        raise ValueError("capture act digest required")
    if not isinstance(allowed_assertors, (set, frozenset)) or not allowed_assertors:
        raise ValueError("declared allowed assertors required")
    if vocabulary is None:
        vocabulary = _load_vocabulary()
    outcomes, seen = [], set()
    for index, facet in enumerate(facets):
        reason = None
        if not isinstance(facet, dict) or set(facet) != {"kind", "value", "assertor"}:
            reason = "facet_shape"
        elif not all(isinstance(facet[k], str) for k in ("kind", "value", "assertor")):
            reason = "facet_shape"
        elif facet["kind"] not in vocabulary:
            reason = "undeclared_kind"
        elif facet["value"] not in vocabulary[facet["kind"]]["values"]:
            reason = "undeclared_value"
        elif facet["assertor"] not in allowed_assertors:
            reason = "undeclared_assertor"
        elif (facet["kind"], facet["value"]) in seen:
            reason = "duplicate_facet"
        elif vocabulary[facet["kind"]]["cardinality"] == "one" and any(k == facet["kind"] for k, _ in seen):
            reason = "sensitivity_cardinality"
        if reason:
            outcomes.append({"index": index, "status": "refused", "reason": reason})
            continue
        seen.add((facet["kind"], facet["value"]))
        outcomes.append({"index": index, "status": "unmapped", "reason": "facet_bridge_not_declared",
                         "proposal": {"citation": capture_digest, "kind": facet["kind"],
                                      "value": facet["value"], "assertor": facet["assertor"],
                                      "proposed_roles": {"s": facet["assertor"], "o": capture_digest,
                                                         "k": facet["kind"], "m": {"type": "text", "value": facet["value"]}},
                                      "coordinate": None, "phase": "instant", "stratum": "reported"}})
    return outcomes
