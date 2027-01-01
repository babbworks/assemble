"""Records service: create, name and merge the things work is about."""
import re
from datetime import date

from core.identity import verify_record
from core.ids import origin_id
from core.outcomes import Stop, refused
from core.service import Service
from records.fold import (ACTIONS, SCREEN_FIELDS, Things,
                          valid_screen)

BOARD_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
KINDS = ("company", "customer", "place", "person", "device", "project",
         "profile", "agent", "outside", "asset", "service", "contract")
MAX_NAME_BYTES = 200
REPLACED = {"replaced_viewer_envelope"}  # reads the board being replaced
FIELDS = {  # action -> (required, optional)
    "create": ({"kind", "name"}, {"origin", "signature"}),
    "pair": ({"thing", "holder", "public_key"}, {"after_sync"}),
    "unpair": ({"pairing"}, {"last_counter"}),
    "open_board": ({"name", "purpose"}, {"replaces"}),
    "close_board": ({"successor"}, set()),
    "include": ({"profile", "thing"}, set()),
    "exclude": ({"profile", "thing"}, set()),
    "period": ({"days", "anchor"}, {"thing"}),
    "screen": ({"width", "height"}, {"fields", "thing"}),
    "rename": ({"thing", "name"}, set()),
    "alias": ({"thing", "name"}, set()),
    "same": ({"thing", "into"}, set()),
    "unsame": ({"same"}, set()),
    "list": (set(), {"kind"}),
    "get": ({"thing"}, set()),
}
ROUTES = {f"/api/records/{action}": action for action in FIELDS}


class Records(Service):
    name, act_kind, actions, fields, state = \
        "records", "record", ACTIONS, FIELDS, Things

    def text(self, op, body):
        name = body["name"].strip() if isinstance(body["name"], str) else ""
        if not name or len(name.encode()) > MAX_NAME_BYTES:
            self.refuse(op, "name",
                        f"a name is 1 to {MAX_NAME_BYTES} bytes of text")
        return name

    def known(self, op, things, ident):
        if ident not in things.things:
            self.refuse(op, "thing-unknown", f"no thing {ident}")
        return things.things[ident]

    def plan(self, op, action, things, body):
        """(text, cites, data, check) for the act this request would write."""
        if action == "create":
            if body["kind"] not in KINDS:
                self.refuse(op, "kind-unknown", f"kinds are {list(KINDS)}")
            name, data = self.text(op, body), {"kind": body["kind"]}
            ident = None
            if body.get("origin") is not None:
                try:
                    ident = origin_id(body["origin"])
                except ValueError as exc:
                    self.refuse(op, "origin", str(exc))
                data["origin"] = body["origin"]
                # what is recorded must be what the device recorded
                if body["origin"].get("action", "create") != "create" or \
                        body["origin"].get("kind") != body["kind"] or \
                        body["origin"].get("name") != name:
                    self.refuse(op, "origin-mismatch", "kind and name must "
                                "be those in the device record")
            if body.get("signature") is not None:
                data["signature"] = body["signature"]

            def check():
                if "signature" in data:
                    if not ident or not things.signed_pairing(
                            data["origin"], data["signature"]):
                        self.refuse(op, "signature",
                                "not signed by a device paired for this record")
                if ident not in things.things and "signature" in data and \
                        things.used(data["origin"], data["signature"]):
                    self.refuse(op, "counter-used",
                                "that device has already used this counter")
                if ident in things.things:
                    self.refuse(op, "already-recorded",
                            f"that device record is already {ident}")
            return name, [], data, check
        if action in ("include", "exclude"):
            profile = self.known(op, things, body["profile"])
            item = self.known(op, things, body["thing"])

            def check():
                held = body["thing"] in things.groups.get(body["profile"], [])
                if profile["kind"] != "profile" or item["kind"] == "profile" \
                        or held == (action == "include"):
                    self.refuse(op, "member", "a profile type takes a thing "
                                "once, and only gives back what it holds")
            return (action, [profile["created"], item["created"]],
                    {"profile": body["profile"], "thing": body["thing"]},
                    check)
        if action == "period":
            days, anchor = body["days"], body["anchor"]
            try:
                valid = type(days) is int and 0 < days <= 366 \
                    and len(anchor) == 10 and date.fromisoformat(anchor)
            except (TypeError, ValueError):
                valid = False
            device = body.get("thing")
            if not valid or (device is not None and self.known(
                    op, things, device)["kind"] != "device"):
                self.refuse(op, "period", "give 1 to 366 days and a date "
                            "one period starts on, for the board or a device")
            data, cites = {"days": days, "anchor": anchor}, []
            if device is not None:
                data["thing"] = device
                cites = [things.things[device]["created"]]
            return f"{days} days from {anchor}", cites, data, lambda: None
        if action == "screen":
            data = {"width": body["width"], "height": body["height"],
                    "fields": body.get("fields", SCREEN_FIELDS)}
            device = body.get("thing")
            if not valid_screen(**data) or (device is not None and self.known(
                    op, things, device)["kind"] != "device"):
                self.refuse(op, "screen", "8 to 80 wide, 1 to 40 high, "
                            f"showing some of {SCREEN_FIELDS}, for the board "
                            "or a device")
            cites = []
            if device is not None:
                data["thing"] = device
                cites = [things.things[device]["created"]]
            text = f"{data['width']} by {data['height']}"
            return text, cites, data, lambda: None
        if action == "close_board":
            return (body["successor"], [], {}, lambda: None)
        if action == "open_board":
            name = self.text(op, body)

            def check():
                if any(t["kind"] == "board" and t["name"] == name
                       for t in things.things.values()):
                    self.refuse(op, "board", f"{name} is already open")
            return name, [], {"purpose": body["purpose"]}, check
        if action == "unsame":
            return "not the same", [body["same"]], {}, lambda: (
                body["same"] in things.links or
                self.refuse(op, "not-joined", "no such joining in force"))
        if action == "unpair":
            # without last_counter nothing further is accepted from the key
            last = body.get("last_counter", -1)
            if type(last) is not int or last < -1:
                self.refuse(op, "pairing",
                            "last_counter is the last record still accepted")

            def check():
                held = things.pairings.get(body["pairing"])
                if held is None or held["last_counter"] is not None:
                    self.refuse(op, "pairing", "no such pairing in force")
            return ("unpair", [body["pairing"]],
                    {"pairing": body["pairing"],
                     "last_counter": last}, check)
        thing = self.known(op, things, body["thing"])
        if action == "pair":
            holder = self.known(op, things, body["holder"])
            key = body["public_key"]
            if thing["kind"] != "device" or holder["kind"] != "person" or \
                    not isinstance(key, str) or len(key) != 64 or \
                    any(c not in "0123456789abcdef" for c in key):
                self.refuse(op, "pairing",
                        "pair a device with a person, giving its public key")

            after = body.get("after_sync", "keep")
            if after not in ("keep", "clear"):
                self.refuse(op, "pairing", "after_sync is keep or clear")

            def check():
                if not things.may_pair(body["thing"], key):
                    self.refuse(op, "pairing", "the device already has a key "
                                "in force, or this key was withdrawn")
            return ("paired", [thing["created"], holder["created"]],
                    {"thing": body["thing"], "holder": body["holder"],
                     "public_key": key, "after_sync": after}, check)
        if action in ("rename", "alias"):
            return (self.text(op, body), [thing["created"]],
                    {"thing": body["thing"]}, lambda: None)
        into = self.known(op, things, body["into"])

        def check():
            if things.root(body["thing"]) == things.root(body["into"]):
                self.refuse(op, "same-loop", "they are already the same")
        return ("same as", [thing["created"], into["created"]],
                {"thing": body["thing"], "into": body["into"]}, check)

    def result(self, action, state, body, main, data):
        if action != "create":
            return {}
        return {"thing": origin_id(body["origin"]) if body.get("origin")
                else main["act_digest"]}

    def read(self, op, action, things, body):
        if action == "list":
            return {"status": "read", "operation": op,
                    "items": things.views(body.get("kind"))}
        self.known(op, things, body["thing"])
        item = things.view(body["thing"])
        return {"status": "read", "operation": op, "item": item}

    def check_fields(self, op, action, body):
        if action == "open_board":
            body = {k: v for k, v in body.items() if k not in REPLACED}
        super().check_fields(op, action, body)

    def run(self, action, body):
        if action == "open_board":
            return self.open_board("records." + action, body)
        return super().run(action, body)

    def open_board(self, op, body):
        """Provision the child, record it on the root, close what it
        replaces."""
        name, old = body["name"].strip(), body.get("replaces")
        if not BOARD_RE.match(name) or (old and not BOARD_RE.match(old)):
            self.refuse(op, "board", "board names use letters, digits . _ -")
        root = self.load(op, body)
        self.authorize(op, "open_board", root, body)
        if old and not any(t["kind"] == "board" and t["name"] == old
                           for t in root.things.values()):
            self.refuse(op, "board", f"{old} is not a board opened from here")
        reply = self.call("/api/writer/provision",
                          {"board": name, "owner": root.owner})
        if reply.get("status") != "accepted":
            raise Stop(refused(op, "backend-access",
                               reply.get("error", "board was not provisioned"),
                               rule="records.board"))
        made = self.write(op, "open_board",
                          {k: v for k, v in body.items()
                           if k not in REPLACED | {"replaces"}})
        if made["status"] != "accepted" or not old:
            return made
        closing = {"board": old, "principal": body["principal"],
                   "request_key": body["request_key"], "successor": name,
                   "declare_kinds": body.get("declare_kinds")}
        if body.get("replaced_viewer_envelope"):
            closing["viewer_envelope"] = body["replaced_viewer_envelope"]
        closed = self.write("records.close_board", "close_board", closing)
        if closed["status"] != "accepted":
            return {**made, "status": "partial", "close": closed}
        return made


def route(path, body, call):
    return Records(call).route(ROUTES[path], body)
