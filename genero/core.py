"""Genero's rules and formats, as pure functions.

Standard library only: no files, network, clock or other Assemble code, so
that a device or another program can copy it or match vectors.json.
"""
import hashlib
import json

KINDS = ("job", "list", "return", "task", "note")
LEVELS = ("code", "names", "full")
DEFAULT_LEVEL = "full"
SLIP_FORM = "genero-slip/1"
ACK_FORM = "genero-ack/1"
ACK_STATES = ("received", "accepted", "refused")
MATCH_ON = ("kind", "assignee", "customer", "place", "project", "profile")
# Crockford base 32, as Bonjour writes its codes
ALPHABET = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"
# event -> the states it may follow
AFTER = {"sent": ("routed", "unknown", "failed"),
         "unknown": ("routed",),
         "failed": ("routed", "unknown"),
         "received": ("routed", "sent", "unknown"),
         "accepted": ("sent", "received"),
         "refused": ("sent", "received"),
         "withdrawn": ("routed", "sent", "received", "unknown", "failed")}


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode()


def fingerprint(value):
    return "sha256:" + hashlib.sha256(canonical(value)).hexdigest()


def code_of(thing_id):
    """The written form of an id: its first 50 bits."""
    bits = int(thing_id.removeprefix("sha256:")[:13], 16) >> 2
    code = "".join(ALPHABET[(bits >> shift) & 31]
                   for shift in range(45, -1, -5))
    return f"{code[:5]}-{code[5:]}"


def rules_problem(rules):
    """What is wrong with these rules, or None."""
    if not isinstance(rules, list) or len(rules) > 200:
        return "rules are a list of at most 200"
    for number, rule in enumerate(rules, 1):
        if not isinstance(rule, dict) or set(rule) - {"when", "to", "detail"}:
            return f"rule {number}: only when, to and detail"
        when = rule.get("when")
        if not isinstance(when, dict) or set(when) - set(MATCH_ON) \
                or when.get("kind") not in KINDS \
                or not all(isinstance(v, str) and v for v in when.values()):
            return f"rule {number}: when needs a kind of {list(KINDS)}, " \
                f"and may name {list(MATCH_ON[1:])}"
        if not isinstance(rule.get("to"), str) or not rule["to"]:
            return f"rule {number}: to names a participant, a batch or " \
                "assignee"
        if rule.get("detail", DEFAULT_LEVEL) not in LEVELS:
            return f"rule {number}: detail is one of {list(LEVELS)}"
    return None


def match(rules, kind, facts):
    """The first rule that fits, or None."""
    for rule in rules:
        when = rule["when"]
        # "profile" holds when anything the item names is in that type
        if when["kind"] == kind and all(
                v in facts.get(k, ()) if k == "profile" else facts.get(k) == v
                for k, v in when.items() if k != "kind"):
            return rule
    return None


def step(state, event):
    """The state after an event, or None when it cannot follow."""
    return event if state in AFTER.get(event, ()) else None


def may_go(inside, public):
    return bool(inside or public)


def slip(kind, item, level):
    """How one routed item is written for its destination."""
    out = {"form": SLIP_FORM, "kind": kind, "id": item["id"],
           "code": code_of(item["id"]), "due": item.get("due")}
    if level in ("names", "full"):
        for name in ("name", "customer", "place", "project"):
            if item.get(name):
                out[name] = item[name]
    if level == "full":
        if item.get("instruction") or item.get("text"):
            out["text"] = item.get("instruction") or item.get("text")
        if item.get("members"):
            out["members"] = item["members"]
    return out


def ack(route, state, time):
    """A destination's answer; a device adds itself, a counter, and signs."""
    return {"form": ACK_FORM, "route": route, "state": state, "time": time}


def fit(slips, max_items=None, max_bytes=None):
    """(what goes now, what waits): earliest due first, none cut."""
    order = sorted(slips, key=lambda s: (s.get("due") is None,
                                         s.get("due") or "", s["id"]))
    now, waiting, used = [], [], 0
    for one in order:
        size = len(canonical(one))
        if (max_items is not None and len(now) >= max_items) or \
                (max_bytes is not None and used + size > max_bytes):
            waiting.append(one)
        else:
            now.append(one)
            used += size
    return now, waiting
