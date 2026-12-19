"""Narrow, closed-schema bridge into the pinned experimental kernel."""
from __future__ import annotations

import hashlib
import unicodedata

from .material import reference

BRIDGE_ID = "assemble-lab/capture-v3"
MAX_BODY = 1024 * 1024
MAX_INLINE = 1024
MAX_LABEL = 200
FORMS = frozenset({"question", "activity"})
BUCKET_FIELDS = {
    "kernel_checked": frozenset(),
    "bridge_envelope": frozenset({"bridge", "application_form", "request_key", "request_fingerprint",
                                  "ingress_caller", "storage", "artifact_algorithm", "artifact_digest", "target_owner"}),
    "provenance_policy": frozenset({"sensitivity", "rights", "ingress"}),
}


def flatten_data(data):
    """Reject undeclared buckets and fields before interpreting the envelope."""
    if not isinstance(data, dict) or set(data) != set(BUCKET_FIELDS):
        raise ValueError("undeclared or missing data bucket")
    if any(not isinstance(data[name], dict) or set(data[name]) != fields
           for name, fields in BUCKET_FIELDS.items()):
        raise ValueError("undeclared or missing bucket field")
    return {key: value for bucket in data.values() for key, value in bucket.items()}



def label(value, name):
    if (not isinstance(value, str) or not value.strip() or len(value) > MAX_LABEL
            or any(ord(c) < 32 or ord(c) == 127 for c in value)):
        raise ValueError(f"{name} must be a nonempty bounded single-line string")
    return value


def canonical_text(body: bytes) -> str | None:
    """Conservative byte-exact UTF-8/NFC subset; no CR, NUL or truncation."""
    if len(body) > MAX_INLINE:
        return None
    try:
        value = body.decode("utf-8", "strict")
    except UnicodeDecodeError:
        return None
    if (not value or value.encode("utf-8") != body or unicodedata.normalize("NFC", value) != value
            or any(ord(c) < 32 and c not in "\n\t" for c in value)
            or any(0x7f <= ord(c) <= 0x9f for c in value)):
        return None
    return value


def plan(*, actor, ingress_caller, source, request_key, form, body, board, profile_hash,
         sensitivity="unknown", rights="unknown",
         target_owner=None, ingress=None):
    label(actor, "actor")
    label(ingress_caller, "ingress_caller")
    label(source, "source")
    label(request_key, "request_key")
    label(board, "board")
    if (not isinstance(profile_hash, str) or len(profile_hash) != 64
            or any(c not in "0123456789abcdef" for c in profile_hash)):
        raise ValueError("profile hash must be explicit lowercase hex")
    if form not in FORMS:
        raise ValueError("unknown application form")
    if sensitivity not in ("public", "private", "unknown"):
        raise ValueError("unknown sensitivity")
    if rights not in ("self", "third-party", "unknown"):
        raise ValueError("unknown rights")
    if target_owner is not None:
        label(target_owner, "target_owner")
    if ingress is not None:
        from .identity import Ingress
        if not isinstance(ingress, Ingress):
            raise ValueError("ingress must be a declared identity interface")
        if ingress.scope_pin != board:
            raise ValueError("ingress scope pin differs from board")
        ingress = ingress.describe()
    if not isinstance(body, bytes) or not body or len(body) > MAX_BODY:
        raise ValueError("original must be nonempty bytes up to 1 MiB")
    value = canonical_text(body)
    inline = sensitivity == "public" and rights == "self" and value is not None
    return {"actor": actor, "ingress_caller": ingress_caller, "source": source, "request_key": request_key, "form": form,
            "board": board, "profile_hash": profile_hash,
            "digest": reference(body), "storage": "inline" if inline else "external",
            "text": value if inline else None, "sensitivity": sensitivity, "rights": rights,
            "target_owner": target_owner, "ingress": ingress}


def fingerprint(kmod, plan_value):
    return hashlib.sha256(kmod.canonical_bytes(plan_value)).hexdigest()


def compile_capture(kmod, *, board, owner, plan_value, request_fingerprint):
    """Compile only the declared record-only scenario; owner is not inferred from actor."""
    if set(plan_value) != {"actor", "ingress_caller", "source", "request_key", "form", "digest", "storage", "text", "board", "profile_hash",
                           "sensitivity", "rights", "target_owner", "ingress"}:
        raise ValueError("undeclared bridge input")
    if plan_value["board"] != board:
        raise ValueError("bridge board does not match declared scope")
    actual_owner = plan_value["target_owner"] or owner  # explicit configured board-owner target
    other = actual_owner != owner
    verb = "NOTE" if other else "JOURNAL"
    c = kmod.lookup_verb(verb)
    coord = kmod.coord_of(c)
    if (coord.f, coord.s, coord.m, coord.o, coord.r, coord.d) != (1, 0, 0, int(other), 1, 0):
        raise ValueError("pinned coordinate shape does not match declared bridge")
    digest = plan_value["digest"]
    typed = ({"type": "text", "value": plan_value["text"]} if plan_value["storage"] == "inline"
             else {"type": "digest", "value": digest})
    data = {"bridge": BRIDGE_ID, "application_form": plan_value["form"], "ingress_caller": plan_value["ingress_caller"],
            "request_key": plan_value["request_key"], "request_fingerprint": request_fingerprint,
            "storage": plan_value["storage"], "artifact_algorithm": "sha256", "artifact_digest": digest,
            "sensitivity": plan_value["sensitivity"], "rights": plan_value["rights"],
            "target_owner": plan_value["target_owner"], "ingress": plan_value["ingress"]}
    data = {"kernel_checked": {},
            "bridge_envelope": {k: v for k, v in data.items() if k in BUCKET_FIELDS["bridge_envelope"]},
            "provenance_policy": {k: v for k, v in data.items() if k in BUCKET_FIELDS["provenance_policy"]}}
    flatten_data(data)
    roles = {"s": plan_value["actor"], "o": digest, "owner": actual_owner,
             "src": plan_value["source"], "m": typed}
    if other:
        roles["noted_owner"] = actual_owner
    return kmod.Act("act", plan_value["actor"], board, verb=verb,
                    phase=kmod.Phase.INSTANT, stratum=kmod.Stratum.REPORTED,
                    declared_o=int(other), roles=roles, data=data)


def validate_act_schema(act):
    data = flatten_data(act.data)
    if (act.kind != "act"
            or data.get("bridge") != BRIDGE_ID or data.get("application_form") not in FORMS
            or data.get("storage") not in {"inline", "external"}
            or data.get("artifact_algorithm") != "sha256"):
        raise ValueError("unsupported or undeclared bridge act data")
    validate_ingress(data["ingress"], act.board)
    label(act.actor, "actor")
    label(data.get("ingress_caller"), "ingress_caller")
    label(act.roles.get("owner"), "owner")
    label(data.get("request_key"), "request_key")
    label(act.roles.get("src"), "source")
    expected_roles = {"s", "o", "owner", "src", "m"}
    if act.verb == "NOTE":
        expected_roles.add("noted_owner")
    if set(act.roles) != expected_roles or act.roles.get("s") != act.actor:
        raise ValueError("undeclared roles or actor mismatch")
    fingerprint_value = data.get("request_fingerprint")
    if (not isinstance(fingerprint_value, str) or len(fingerprint_value) != 64
            or any(c not in "0123456789abcdef" for c in fingerprint_value)):
        raise ValueError("invalid request fingerprint")
    digest = data.get("artifact_digest")
    if (not isinstance(digest, str) or len(digest) != 71 or not digest.startswith("sha256:")
            or any(c not in "0123456789abcdef" for c in digest[7:])):
        raise ValueError("invalid tagged artifact digest")
    if act.roles.get("o") != digest:
        raise ValueError("artifact role mismatch")
    m = act.roles.get("m")
    if data["storage"] == "inline":
        if data["sensitivity"] != "public" or data["rights"] != "self":
            raise ValueError("inline content requires declared public/self policy")
        if not isinstance(m, dict) or set(m) != {"type", "value"} or m.get("type") != "text":
            raise ValueError("invalid inline typed value")
        if not isinstance(m.get("value"), str):
            raise ValueError("invalid inline text")
        raw = m["value"].encode("utf-8")
        if canonical_text(raw) != m["value"] or reference(raw) != digest:
            raise ValueError("inline bytes do not match digest")
    elif m != {"type": "digest", "value": digest}:
        raise ValueError("invalid external digest typed value")
    if data["sensitivity"] not in ("public", "private", "unknown"):
        raise ValueError("invalid sensitivity")
    if data["rights"] not in ("self", "third-party", "unknown"):
        raise ValueError("invalid rights")
    if data["target_owner"] is not None:
        label(data["target_owner"], "target_owner")


def validate_ingress(value, board):
    if value is None:
        return
    fields = {"claimant", "recorder", "operator_stance", "sector_profile", "scope_pin",
              "authenticated_principal", "authentication", "authority"}
    if not isinstance(value, dict) or set(value) != fields:
        raise ValueError("invalid ingress declaration")
    for name in ("claimant", "recorder", "operator_stance", "sector_profile", "scope_pin"):
        label(value[name], name)
    if (value["scope_pin"] != board or value["authenticated_principal"] is not None
            or value["authentication"] != "label-only" or value["authority"] != "none"):
        raise ValueError("ingress authentication or scope claim unsupported")
