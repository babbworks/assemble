"""What the log says exists. Nothing here is stored."""
import json
from datetime import date, timedelta
from functools import lru_cache

from core.identity import verify_record
from core.ids import origin_id
from core.submit import canonical, tagged_digest
from core.journal import genesis, typed

BRIDGE = "bridge/records-{}/1"
ACTIONS = ("create", "rename", "alias", "same", "unsame", "pair", "unpair",
           "open_board", "close_board",
           "include", "exclude", "period",
           "screen")
BRIDGES = {BRIDGE.format(a): a for a in ACTIONS}


@lru_cache(maxsize=65536)
def _checked(public_key, signed, signature):
    """Verifying costs milliseconds; the answer for given bytes never
    changes."""
    return verify_record(public_key, json.loads(signed), signature)


def _slot(public_key, origin):
    # per key: an erased device with a new key counts from the start again
    return public_key, str(origin.get("device")), str(origin.get("counter"))


# what `bonjour send` writes: the slot its own record travels in
BONJOUR = {"bridge/bonjour-new/1": "birth",
           "bridge/bonjour-naming/1": "naming",
           "bridge/bonjour-same/1": "same"}
BONJOUR_FORMS = {"birth": "bonjour-birth/1", "naming": "bonjour-name/1",
                 "same": "bonjour-same/1"}


SCREEN_FIELDS = ["instruction", "place", "customer", "due"]
DEFAULT_SCREEN = {"width": 16, "height": 8, "fields": SCREEN_FIELDS}


def valid_screen(width, height, fields):
    return type(width) is int and 8 <= width <= 80 \
        and type(height) is int and 1 <= height <= 40 \
        and isinstance(fields, list) and bool(fields) \
        and all(f in SCREEN_FIELDS for f in fields) \
        and len(set(fields)) == len(fields)


class Things:
    def __init__(self, records):
        self.records = records
        self.owner, self.members, self.kinds = genesis(records)
        self.things = {}  # id -> {kind, name, aliases, created (act digest)}
        self.links = {}  # "same as" act digest -> (from id, into id)
        self.pairings = {}  # act digest -> {device, holder, public_key, ...}
        self.closed = None  # the board that replaced this one
        self.groups = {}  # profile id -> [thing ids], in order added
        self.periods = {}  # device id, or None for the board -> (days, anchor)
        self.screens = {}  # device id, or None -> {width, height, fields}
        self.counters = {}  # (key, device, counter) -> signed record digest
        self.signed = {}  # act digest -> (holder, device) that signed it
        for rec in records:
            self._apply(rec)

    def _apply(self, rec):
        """A record the fold cannot make sense of changes nothing; one bad
        entry must not stop the board being read."""
        try:
            self._verify(rec)
            self._fold(rec)
        except (TypeError, ValueError, KeyError, AttributeError):
            pass

    def _verify(self, rec):
        """Signatures are checked here, once, against the pairings in force
        when the record was written. Only a verified one uses a counter."""
        env, act = rec["env"], rec["act"]
        if env.get("principal") != self.owner:
            return
        for data in (act.get("data") or {}).values():
            if not isinstance(data, dict):
                continue
            origin, signature = data.get("origin"), data.get("signature")
            pairing = self.signed_pairing(origin, signature)
            if pairing:
                held = self.pairings[pairing]
                slot = _slot(held["public_key"], origin)
                if slot in self.counters:
                    continue
                self.counters[slot] = tagged_digest(canonical(origin))
                self.signed[rec["digest"]] = (held["holder"], held["device"],
                                              pairing)

    def _join_bonjour(self, rec, slot):
        """A thing made by Bonjour keeps its Bonjour id here."""
        data = rec["act"].get("data") or {}
        record = data.get(slot) or (data.get("kernel") or {}).get(slot)
        if rec["env"].get("principal") != self.owner \
                or rec["act"].get("kind") != "act" \
                or not isinstance(record, dict) \
                or record.get("form") != BONJOUR_FORMS[slot]:
            return
        if slot == "birth":
            # unnamed things are known by the number Bonjour sent as text
            name = record.get("name") or (
                (rec["act"].get("roles") or {}).get("m") or {}).get("value")
            if record.get("kind") != "board" and isinstance(name, str):
                self.things.setdefault(origin_id(record), {
                    "kind": record["kind"], "name": name, "aliases": [],
                    "created": rec["digest"], "signed_by": None,
                    "holder": None, "origin": record, "signature": None})
        elif slot == "naming":
            thing = self.things.get(record.get("of"))
            if thing and record.get("name"):
                thing["name"] = record["name"]
                thing.setdefault("named_by", []).append(rec["digest"])
        else:
            a, b = record.get("of"), record.get("into")
            if a in self.things and b in self.things \
                    and self.things[a]["kind"] == self.things[b]["kind"] \
                    and self.root(a) != self.root(b):
                self.links[rec["digest"]] = (self.root(a), self.root(b))

    def _fold(self, rec):
        env, act = rec["env"], rec["act"]
        slot = BONJOUR.get((env.get("bridge") or {}).get("id"))
        if slot:
            return self._join_bonjour(rec, slot)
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
            origin = data.get("origin")
            # signed only if the device signed this kind and this name
            if rec["digest"] in self.signed and \
                    origin.get("kind") == data.get("kind") and \
                    origin.get("name") == value:
                holder, _device, signed_by = self.signed[rec["digest"]]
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
                thing.setdefault("named_by", []).append(rec["digest"])
            elif value not in thing["aliases"]:
                thing["aliases"].append(value)
        elif action == "pair":
            if data.get("thing") in self.things and \
                    data.get("holder") in self.things and \
                    self.may_pair(data["thing"], data.get("public_key")):
                self.pairings[rec["digest"]] = {
                    "device": data["thing"], "holder": data["holder"],
                    "public_key": data.get("public_key"),
                    "after_sync": data.get("after_sync", "keep"),
                    "last_counter": None}
        elif action == "open_board":
            self.things.setdefault(rec["digest"], {
                "kind": "board", "name": value, "aliases": [],
                "created": rec["digest"], "signed_by": None, "holder": None,
                "origin": None, "signature": None,
                "purpose": data.get("purpose")})
        elif action in ("include", "exclude"):
            profile, thing = data.get("profile"), data.get("thing")
            if profile in self.things and thing in self.things \
                    and self.things[profile]["kind"] == "profile":
                held = self.groups.setdefault(profile, [])
                if action == "include" and thing not in held:
                    held.append(thing)
                elif action == "exclude" and thing in held:
                    held.remove(thing)
        elif action == "period":
            days, anchor = data.get("days"), data.get("anchor")
            if type(days) is int and 0 < days <= 366:
                self.periods[data.get("thing")] = (
                    days, date.fromisoformat(anchor))
        elif action == "screen":
            if valid_screen(data.get("width"), data.get("height"),
                            data.get("fields")):
                self.screens[data.get("thing")] = {
                    k: data[k] for k in ("width", "height", "fields")}
        elif action == "close_board":
            self.closed = self.closed or value
        elif action == "unpair":
            pairing = self.pairings.get(data.get("pairing"))
            last = data.get("last_counter")
            if pairing is not None and pairing["last_counter"] is None \
                    and type(last) is int:
                pairing["last_counter"] = last
        elif action == "same":
            a, b = data.get("thing"), data.get("into")
            if a in self.things and b in self.things \
                    and self.root(a) != self.root(b):
                self.links[rec["digest"]] = (self.root(a), self.root(b))
        elif action == "unsame":
            cited = [typed(c) for c in act.get("cites") or []]
            if cited:
                self.links.pop(cited[0], None)

    def used(self, origin, signature):
        """Whether the key that signed this has already used its counter."""
        pairing = self.signed_pairing(origin, signature)
        return bool(pairing) and _slot(
            self.pairings[pairing]["public_key"], origin) in self.counters

    def holds(self, origin):
        """Whether this signed device record is in the log."""
        return tagged_digest(canonical(origin)) in self.counters.values()

    def period(self, on, device=None):
        """(first, last) day of the period holding `on`: the device's own
        setting, else the board's, else a week from Monday."""
        days, anchor = self.periods.get(device) or self.periods.get(None) \
            or (7, date(2026, 1, 5))
        first = on - timedelta(days=(on - anchor).days % days)
        return first, first + timedelta(days=days - 1)

    def screen_setup(self, device=None):
        """The device's own setup, else the board's, else the unmeasured
        assumption."""
        return dict(self.screens.get(device) or self.screens.get(None)
                    or DEFAULT_SCREEN)

    def may_pair(self, device, public_key):
        """A device has one key in force, and a key is used once: never on a
        second device, and never again after it is withdrawn."""
        if not isinstance(public_key, str):
            return False
        return not any(
            p["public_key"] == public_key
            or p["device"] == device and p["last_counter"] is None
            for p in self.pairings.values())

    def signed_pairing(self, origin, signature):
        """The pairing whose key signed this device record and still covers
        its counter, or None."""
        if not isinstance(origin, dict) or not isinstance(signature, str):
            return None
        device, counter = origin.get("device"), origin.get("counter")
        if type(counter) is not int:
            return None
        for digest, pairing in reversed(list(self.pairings.items())):
            last = pairing["last_counter"]
            if pairing["device"] == device and \
                    (last is None or counter <= last) and \
                    _checked(pairing["public_key"], canonical(origin),
                             signature):
                return digest
        return None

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
        proven = thing["signed_by"] is not None
        if thing["kind"] == "device":
            extra.update(paired_to=None, after_sync=None, pairing=None)
            for digest, pairing in self.pairings.items():
                if pairing["device"] == ident and \
                        pairing["last_counter"] is None:
                    extra.update(paired_to=pairing["holder"],
                                 after_sync=pairing["after_sync"],
                                 pairing=digest)
        if thing["kind"] == "profile":
            extra["members"] = list(self.groups.get(ident, []))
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
