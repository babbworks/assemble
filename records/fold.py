"""What the log says exists. Nothing here is stored."""
import json
from functools import lru_cache

from core.identity import verify_record
from core.ids import origin_id
from core.submit import canonical
from core.journal import genesis, typed

BRIDGE = "bridge/records-{}/1"
ACTIONS = ("create", "rename", "alias", "same", "unsame", "pair", "unpair",
           "open_board", "close_board")
BRIDGES = {BRIDGE.format(a): a for a in ACTIONS}


@lru_cache(maxsize=65536)
def _checked(public_key, signed, signature):
    """Verifying costs milliseconds; the answer for given bytes never
    changes."""
    return verify_record(public_key, json.loads(signed), signature)


class Things:
    def __init__(self, records):
        self.records = records
        self.owner, self.members, self.kinds = genesis(records)
        self.things = {}  # id -> {kind, name, aliases, created (act digest)}
        self.links = {}  # "same as" act digest -> (from id, into id)
        self.pairings = {}  # act digest -> {device, holder, public_key, ...}
        self.closed = None  # the board that replaced this one
        for rec in records:
            self._apply(rec)

    def _apply(self, rec):
        env, act = rec["env"], rec["act"]
        action = BRIDGES.get((env.get("bridge") or {}).get("id"))
        data = (act.get("data") or {}).get("record")
        if action is None or act.get("kind") != "act" or \
                not isinstance(data, dict) or \
                env.get("principal") != self.owner:
            return
        value = ((act.get("roles") or {}).get("m") or {}).get("value")
        if action == "create":
            try:
                ident = origin_id(data["origin"]) if data.get("origin") \
                    else rec["digest"]
            except ValueError:
                return
            signed_by, holder = None, None
            if data.get("signature") and isinstance(data.get("origin"), dict):
                signed_by = self.pairing_for(data["origin"])
                if signed_by:
                    holder = self.pairings[signed_by]["holder"]
            self.things.setdefault(ident, {
                "kind": data.get("kind"), "name": value, "aliases": [],
                "created": rec["digest"], "signed_by": signed_by,
                "holder": holder, "origin": data.get("origin"),
                "signature": data.get("signature")})
        elif action in ("rename", "alias"):
            thing = self.things.get(data.get("thing"))
            if thing is None:
                return
            if action == "rename":
                thing["name"] = value
            elif value not in thing["aliases"]:
                thing["aliases"].append(value)
        elif action == "pair":
            if data.get("thing") in self.things and \
                    data.get("holder") in self.things:
                self.pairings[rec["digest"]] = {
                    "device": data["thing"], "holder": data["holder"],
                    "public_key": data.get("public_key"),
                    "last_counter": None}
        elif action == "open_board":
            self.things.setdefault(rec["digest"], {
                "kind": "board", "name": value, "aliases": [],
                "created": rec["digest"], "signed_by": None, "holder": None,
                "origin": None, "signature": None,
                "purpose": data.get("purpose")})
        elif action == "close_board":
            self.closed = self.closed or value
        elif action == "unpair":
            pairing = self.pairings.get(data.get("pairing"))
            if pairing is not None and pairing["last_counter"] is None:
                pairing["last_counter"] = data.get("last_counter")
        elif action == "same":
            a, b = data.get("thing"), data.get("into")
            if a in self.things and b in self.things \
                    and self.root(a) != self.root(b):
                self.links[rec["digest"]] = (self.root(a), self.root(b))
        elif action == "unsame":
            cited = [typed(c) for c in act.get("cites") or []]
            if cited:
                self.links.pop(cited[0], None)

    def counter_used(self, origin):
        """The id of a signed thing already holding this device counter."""
        key = (origin.get("device"), origin.get("counter"))
        for ident, thing in self.things.items():
            held = thing["origin"]
            if thing["signed_by"] and \
                    (held.get("device"), held.get("counter")) == key:
                return ident
        return None

    def proven(self, ident):
        """Whether the device record behind a thing really is signed by the
        key it claims. Checked from the log, not taken from the writer."""
        thing = self.things[ident]
        if not thing["signed_by"]:
            return False
        origin = thing["origin"]
        return (origin_id(origin) == ident
                and origin.get("kind") == thing["kind"]
                and self.counter_used(origin) == ident
                and _checked(
                    self.pairings[thing["signed_by"]]["public_key"],
                    canonical(origin), thing["signature"]))

    def pairing_for(self, origin):
        """The newest pairing that covers this device record, or None."""
        device, counter = origin.get("device"), origin.get("counter")
        found = None
        for digest, pairing in self.pairings.items():
            last = pairing["last_counter"]
            if pairing["device"] == device and \
                    (last is None or (type(counter) is int and counter <= last)):
                found = digest
        return found

    def root(self, ident):
        """The id used from now on for this one."""
        parent = dict(self.links.values())
        seen = set()
        while ident in parent and ident not in seen:
            seen.add(ident)
            ident = parent[ident]
        return ident

    def view(self, ident):
        ident = self.root(ident)
        thing = self.things[ident]
        merged = sorted(i for i in self.things
                        if i != ident and self.root(i) == ident)
        aliases = list(thing["aliases"])
        for other in merged:
            for name in [self.things[other]["name"],
                         *self.things[other]["aliases"]]:
                if name != thing["name"] and name not in aliases:
                    aliases.append(name)
        extra = {"purpose": thing["purpose"]} if "purpose" in thing else {}
        proven = self.proven(ident)
        return {**extra, "proven": proven,
                "id": ident, "kind": thing["kind"], "name": thing["name"],
                "aliases": aliases, "merged": merged,
                "signed_by": thing["signed_by"] if proven else None,
                "holder": thing["holder"] if proven else None,
                **({"signed": {k: thing["origin"].get(k)
                               for k in ("kind", "name")}} if proven else {})}

    def views(self, kind=None):
        items = [self.view(i) for i in self.things if self.root(i) == i]
        return [t for t in items if kind in (None, t["kind"])]
