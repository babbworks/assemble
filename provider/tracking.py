"""Tracking service: derived work/decision state, decision acts only.

Bridge docs/bridges/tracking.md. State folds from dispatch/genero/
publishing/filing acts in the log, labelled derived, nothing stored.
Only tracking.decide writes: ATTEST c10 enacted kind `decision`
citing subject (traps ACCEPT c6 book act not consent, DECIDE/APPROVE
not verbs, GRADE c42 reviews work). Private items redacted in list
unless owner viewer; export refuses private.
"""
import hashlib, json

ROUTES = {"/api/tracking/decide": "decide", "/api/tracking/list": "list_items",
          "/api/tracking/item": "item", "/api/tracking/awaiting": "awaiting",
          "/api/tracking/export": "export"}
STATES = {"genero.route": "routed", "genero.sent": "sent",
          "genero.received": "received", "genero.accepted": "accepted",
          "genero.refused": "refused", "genero.withdrawn": "withdrawn",
          "genero.unknown": "unknown", "genero.failed": "failed",
          # the earlier router's records, still in existing logs
          "genero.accept": "accepted-by-lane",
          "genero.return": "returned", "genero.review": "reviewed",
          "genero.join": "joined", "publishing.publish": "published",
          "publishing.retract": "retracted", "filing.file": "filed",
          "filing.move": "filed", "tracking.decide": "decided"}

def _fp(b): return hashlib.sha256(json.dumps(b, sort_keys=True).encode()).hexdigest()

# Transport/authorization fields for one call, never permanent-log
# content: a signed viewer_envelope, an identity claim, or a plan
# preview flag must not be spread into the stored act.
_TRANSPORT_ONLY = ("viewer_envelope", "identity", "plan")

class MemoryLog:
    """Synthetic seam, labelled; real seam is writer_log.WriterLog."""
    def __init__(self): self._acts = []
    def seed_act(self, digest, act): self._acts.append((digest, act))
    def has(self, d): return any(a[0] == d for a in self._acts)
    def append(self, act):
        d = "sha256:" + _fp(act); self._acts.append((d, act)); return d
    def acts(self): return list(self._acts)

class Tracking:
    def __init__(self, log): self.log = log; self.seen = {}
    def _receipt(self, body, status, **kw):
        return {"op": "tracking.decide", "status": status,
                "request_key": body.get("request_key"), **kw}
    def decide(self, body):
        body = {**body, "op": "tracking.decide"}
        key = (body.get("principal"), body.get("request_key"))
        if not body.get("request_key") or not body.get("principal"):
            return self._receipt(body, "refused", rule="request-key-required", layer="service")
        if key in self.seen:
            f, r = self.seen[key]
            return r if f == _fp(body) else self._receipt(
                body, "refused", rule="idempotency-conflict", layer="service")
        def store(r): self.seen[key] = (_fp(body), r); return r
        if body.get("verdict") not in ("adopt", "reject", "park"):
            return store(self._receipt(body, "refused", rule="undeclared-verdict", layer="service"))
        if not self.log.has(body.get("subject_digest", "")):
            return store(self._receipt(body, "refused", rule="ghost-subject", layer="service"))
        # sensitivity: caller may raise only; fold if log supports it
        sens = body.get("sensitivity") or "private"
        fold = getattr(self.log, "sensitivity_of", None)
        if fold:
            try:
                effective = fold(body["subject_digest"])
                order = {"public": 0, "internal": 1, "private": 2}
                if order.get(effective, 2) > order.get(sens, 2): sens = effective
            except Exception: sens = "private"
        act = {k: v for k, v in body.items() if k not in _TRANSPORT_ONLY}
        act["sensitivity"] = sens
        try: digest = self.log.append(act)
        except Exception as e:
            rec = getattr(e, "receipt", None)
            if rec: return store(self._receipt(body, "refused", rule="writer",
                        layer="writer", code=rec.get("code"), reason=rec.get("reason")))
            if "Conflict" in type(e).__name__ or "changed payload" in str(e):
                return store(self._receipt(body, "refused",
                            rule="idempotency-conflict", layer="service"))
            raise
        pos = (getattr(self.log, "last_receipt", None) or {}).get("position")
        return store(self._receipt(body, "accepted", act_digest=digest,
                     position=pos, verdict=body["verdict"], sensitivity=sens))
    def _fold(self):
        items = {}
        order = {"public": 0, "internal": 1, "private": 2}
        for digest, act in self.log.acts():
            # a malformed field is dropped, never allowed to stop the board
            act = {k: v for k, v in act.items()
                   if k == "position" or isinstance(v, str)}
            op = act.get("op")
            subject = act.get("subject_digest") or act.get("source_digest") \
                or act.get("route_digest") or digest
            sens = act.get("sensitivity")
            sens = sens if sens in order else "private"
            item = items.setdefault(subject, {
                "subject_digest": subject, "state": "captured",
                "derived": True, "events": [], "decisions": [],
                "sensitivity": sens, "title": act.get("title")})
            item["events"].append({"op": op, "act_digest": digest,
                                   "position": act.get("position")})
            if op in STATES: item["state"] = STATES[op]
            if act.get("lane"): item["lane"] = act["lane"]
            if act.get("title"): item["title"] = act["title"]
            # sensitivity only raises in fold (fail-closed)
            if order[sens] > order[item["sensitivity"]]:
                item["sensitivity"] = sens
            if op == "tracking.decide":
                item["decisions"].append({"verdict": act.get("verdict"),
                    "act_digest": digest, "principal": act.get("principal")})
                item["decision"] = act.get("verdict")
        return items
    def _view(self, item, owner=False):
        v = dict(item)
        if v["sensitivity"] == "private" and not owner:
            v["title"] = None; v["redacted"] = True
        return v
    @staticmethod
    def _viewer_is_owner(body):
        # viewer_is_owner never comes from the caller's say-so: this
        # provider is a one-shot subprocess with no local key
        # material (the real seam, writer_log.WriterLog, forwards a
        # presented viewer_envelope to the Stream Writer backend for
        # reads, but that gate only engages when Stream's own
        # board-level sensitivity already marks the board private --
        # it cannot verify ownership of this service's own locally
        # tracked per-item sensitivity). Reveal-to-owner is not
        # implemented here yet (same stance as act_views.
        # reveal_decision on the Stream side); fail closed rather
        # than trust an unverifiable flag.
        return False
    def list_items(self, body=None):
        body = body or {}; owner = self._viewer_is_owner(body)
        items = [self._view(i, owner) for i in self._fold().values()]
        if body.get("state"): items = [i for i in items if i["state"] == body["state"]]
        return {"status": "accepted", "derived": True, "items": items,
                "count": len(items)}
    def item(self, body):
        it = self._fold().get(body.get("subject_digest", ""))
        if not it: return {"status": "refused", "rule": "ghost-subject", "layer": "service"}
        return {"status": "accepted", "derived": True,
                "item": self._view(it, self._viewer_is_owner(body))}
    def awaiting(self, body=None):
        body = body or {}
        owner = self._viewer_is_owner(body)
        items = [self._view(i, owner)
                 for i in self._fold().values()
                 if i["state"] in ("routed", "sent", "received", "accepted",
                                   "accepted-by-lane", "returned", "reviewed")
                 and "decision" not in i]
        return {"status": "accepted", "derived": True, "items": items,
                "count": len(items)}
    def export(self, body):
        it = self._fold().get(body.get("subject_digest", ""))
        if not it: return {"status": "refused", "rule": "ghost-subject", "layer": "service"}
        if it["sensitivity"] != "public":
            return {"status": "refused", "rule": "sensitivity", "layer": "service",
                    "reason": "export requires public; private/internal never export"}
        return {"status": "accepted", "derived": True, "item": self._view(it, True)}

def handle(path, body, svc):
    method = ROUTES.get(path)
    if not method: return {"status": "refused", "reason": f"unmapped path {path}"}
    return getattr(svc, method)(body)
