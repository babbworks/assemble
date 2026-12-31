"""Simulated device: signs what it records and clears only what is proven."""
from core import identity
from core.ids import origin_id
from core.submit import canonical, tagged_digest
from genero import core


class Device:
    def __init__(self, ident, secret):
        self.ident, self.secret = ident, secret
        self.public_key = identity.public_key_hex(secret)
        self.counter = 0
        self.history = []  # signed records still on the device

    def record(self, action, **fields):
        self.counter += 1
        origin = {"device": self.ident, "counter": self.counter,
                  "action": action, **fields}
        self.history.append({
            "origin": origin,
            "signature": identity.sign_record(self.secret, origin)})
        return origin_id(origin)

    def create(self, kind, name):
        return self.record("create", kind=kind, name=name)

    def genero_ack(self, route, state, time="2026-12-31T12:00"):
        """Answer a routed item: received, accepted or refused."""
        return self.record("genero-ack", **core.ack(route, state, time))

    def outbox(self):
        return list(self.history)

    def accept(self, receipt, station_public_key):
        """Clear what a genuine receipt proves; returns how many."""
        body = receipt.get("body") or {}
        if body.get("device") != self.ident or \
                body.get("station") != station_public_key or \
                not identity.verify_record(station_public_key, body,
                                           receipt.get("signature")):
            return 0
        if body.get("after_sync") != "clear":
            return 0
        proven = set(body.get("verified") or [])
        before = len(self.history)
        self.history = [r for r in self.history
                        if tagged_digest(canonical(r["origin"])) not in proven]
        return before - len(self.history)
