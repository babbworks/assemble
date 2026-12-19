"""JSON batch frame planner; facet Stream bridges remain unimplemented.

The frame is a transport envelope, not an act and not an atomic transaction.
"""
from __future__ import annotations

import copy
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
    return doc["facets"], pin


MAX_FACETS = 32


def expand_facets(facets, capture_digest, *, allowed_assertors, vocabulary=None, context=None):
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
        vocabulary, _ = _load_vocabulary()
    if context is not None:
        expected = {'board', 'sector_profile_hash', 'ingress_caller', 'source',
                    'capture_request_key', 'vocabulary_hash', 'sensitivity', 'rights',
                    'capture_target_owner', 'ingress'}
        if not isinstance(context, dict) or set(context) != expected:
            raise ValueError('invalid facet planning context')
        if any(not isinstance(context[k], str) or not context[k] for k in expected - {'capture_target_owner', 'ingress'}):
            raise ValueError('facet planning context must be explicit')
        sector_hash = context['sector_profile_hash']
        vocab_hash = context['vocabulary_hash']
        if (len(sector_hash) != 64 or any(c not in '0123456789abcdef' for c in sector_hash)
                or len(vocab_hash) != 71 or not vocab_hash.startswith('sha256:')
                or any(c not in '0123456789abcdef' for c in vocab_hash[7:])):
            raise ValueError('invalid facet planning pins')
        from .bridge import label, validate_ingress
        for name in ('board', 'ingress_caller', 'source', 'capture_request_key'):
            label(context[name], name)
        owner = context['capture_target_owner']
        if not isinstance(owner, dict):
            raise ValueError('capture target owner must be explicitly typed')
        if owner == {'state': 'configured_board_owner'}:
            pass
        elif set(owner) == {'state', 'value'} and owner['state'] == 'explicit':
            label(owner['value'], 'capture_target_owner')
        else:
            raise ValueError('invalid capture target owner')
        if context['sensitivity'] not in {'public', 'private', 'unknown'} or context['rights'] not in {'self', 'third-party', 'unknown'}:
            raise ValueError('invalid facet planning policy')
        ingress = context['ingress']
        if ingress == {'state': 'not_supplied'}:
            pass
        elif isinstance(ingress, dict) and set(ingress) == {'state', 'value'} and ingress['state'] == 'declared_label':
            validate_ingress(ingress['value'], context['board'])
        else:
            raise ValueError('ingress context must be explicitly typed')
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
                         "proposal": {"format": "assemble-lab/facet-plan-v1",
                                      "citation": capture_digest, "kind": facet["kind"],
                                      "value": facet["value"], "assertor": facet["assertor"],
                                      "proposed_roles": {"s": facet["assertor"], "o": capture_digest,
                                                         "k": facet["kind"], "m": {"type": "text", "value": facet["value"]}},
                                      "coordinate": None, "phase": "instant", "stratum": "reported",
                                      "cites": [capture_digest],
                                      "context": copy.deepcopy(context) if context is not None else None,
                                      "bridge": "unmapped", "grant": "unmapped",
                                      "facet_request_key": "unmapped", "effect_owner": "unresolved",
                                      "submission": "not_submitted"}})
    return outcomes

FRAME_FORMAT = 'assemble-json-frame/1'
MAX_FRAME_BYTES = 2 * 1024 * 1024


def _unique_members(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate JSON member')
        result[key] = value
    return result


def _reject_nonfinite(_value):
    raise ValueError('invalid JSON constant')


def decode_frame(raw):
    """Decode the transport envelope, without assigning it Stream identity."""
    import base64
    import binascii
    if not isinstance(raw, bytes) or not raw or len(raw) > MAX_FRAME_BYTES:
        raise ValueError('JSON frame must be bounded nonempty bytes')
    try:
        frame = json.loads(raw.decode('utf-8'), object_pairs_hook=_unique_members,
                           parse_constant=_reject_nonfinite)
    except (UnicodeError, json.JSONDecodeError, RecursionError) as exc:
        raise ValueError('invalid frame JSON') from exc
    if not isinstance(frame, dict) or set(frame) != {'format', 'atomic', 'capture', 'facets'}:
        raise ValueError('missing or undeclared frame fields')
    if frame['format'] != FRAME_FORMAT or frame['atomic'] is not False:
        raise ValueError('unknown frame format or unsupported atomic mode')
    capture = frame['capture']
    required = {'caller', 'request_key', 'source', 'original_base64'}
    optional = {'sensitivity', 'rights', 'target_owner', 'ingress'}
    if not isinstance(capture, dict) or not required <= set(capture) or set(capture) - required - optional:
        raise ValueError('missing or undeclared capture fields')
    if not isinstance(frame['facets'], list) or len(frame['facets']) > MAX_FACETS:
        raise ValueError('facets must be a bounded array')
    try:
        encoded = capture['original_base64']
        if not isinstance(encoded, str):
            raise ValueError('base64 must be text')
        body = base64.b64decode(encoded, validate=True)
        if base64.b64encode(body).decode('ascii') != encoded:
            raise ValueError('noncanonical base64')
    except (ValueError, UnicodeError, binascii.Error) as exc:
        raise ValueError('invalid original base64') from exc
    from .bridge import MAX_BODY
    if not body or len(body) > MAX_BODY:
        raise ValueError('original must be nonempty bytes up to 1 MiB')
    fields = {k: v for k, v in capture.items() if k != 'original_base64'}
    fields.update(original=body, facets=frame['facets'], atomic=False)
    if 'ingress' in fields and fields['ingress'] is not None:
        from .identity import Ingress
        if not isinstance(fields['ingress'], dict):
            raise ValueError('ingress must be an object or null')
        try:
            fields['ingress'] = Ingress(**fields['ingress'])
        except TypeError as exc:
            raise ValueError('invalid ingress fields') from exc
    return fields
