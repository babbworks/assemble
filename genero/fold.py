"""What the log says about routing. Nothing here is stored."""
from core.journal import typed
from genero import core
from jobs.fold import Jobs

BRIDGE = "bridge/genero-{}/1"
ACTIONS = ("include", "exclude", "rules", "route", "sent", "ack",
           "withdraw")
BRIDGES = {BRIDGE.format(a): a for a in ACTIONS}
PARTICIPANT_KINDS = ("person", "device", "agent", "outside")


class Routing(Jobs):
    def __init__(self, records):
        self.participants = {}  # thing id -> settings, only while included
        self.rules, self.rules_id = [], None
        self.routes = {}  # route act digest -> route
        self.seen = set()  # every record's digest: what may be cited
        self.classified = {}  # record digest -> recorded sensitivities
        super().__init__(records)

    def _fold(self, rec):
        self.seen.add(rec["digest"])
        pairings = len(self.pairings)
        super()._fold(rec)
        self.note_sensitivity(rec)
        if len(self.pairings) > pairings:
            self.bind_waiting_routes()
        env, act = rec["env"], rec["act"]
        action = BRIDGES.get((env.get("bridge") or {}).get("id"))
        data = (act.get("data") or {}).get("genero")
        if action is None or act.get("kind") != "act" or \
                not isinstance(data, dict) or \
                env.get("principal") != self.owner:
            return
        text = ((act.get("roles") or {}).get("m") or {}).get("value")
        if action == "include":
            self.participants[data["thing"]] = {
                k: data.get(k) for k in (
                    "inside", "detail", "max_items", "max_bytes")}
        elif action == "exclude":
            self.participants.pop(data.get("thing"), None)
        elif action == "rules":
            if core.rules_problem(data.get("rules")) is None:
                self.rules, self.rules_id = data["rules"], rec["digest"]
        elif action == "route":
            self.routes[rec["digest"]] = {
                "id": rec["digest"], "state": "routed", "proven": False,
                "reason": None, "on_behalf": False, "answered": None,
                "text": text if data.get("kind") == "note" else None,
                **{k: data.get(k) for k in (
                    "kind", "item", "to", "for", "holder", "detail",
                    "public", "rules")}}
        else:
            route = self.routes.get(data.get("route"))
            event = {"sent": data.get("state", "sent"),
                     "ack": data.get("state"),
                     "withdraw": "withdrawn"}[action]
            state = route and core.step(route["state"], event)
            if not state:
                return
            route["state"] = state
            route["reason"] = data.get("reason")
            if action == "ack":
                route["on_behalf"] = bool(data.get("on_behalf"))
                route["proven"] = self.answered_by_device(rec, route, data)
                if route["proven"]:  # the device's own clock, as it said
                    route["answered"] = data["origin"].get("time")

    def answered_by_device(self, rec, route, data):
        """The destination device itself signed this answer."""
        origin = data.get("origin")
        return rec["digest"] in self.signed \
            and origin.get("route") == route["id"] \
            and origin.get("state") == data.get("state") \
            and self.root(self.signed[rec["digest"]][1]) \
            == self.root(route["to"])

    def note_sensitivity(self, rec):
        """Anyone's word may keep a record in; only the owner's "public"
        may open it."""
        env, data = rec["env"], rec["act"].get("data") or {}
        # the exported journal puts it directly in data; a submitted
        # envelope wraps it in "kernel"
        said = data.get("facet_assertion") \
            or (data.get("kernel") or {}).get("facet_assertion") or {}
        own = (env.get("facets") or {}).get("sensitivity")
        for target, value in (
                (rec["digest"], own),
                (said.get("target_digest"), said.get("value")
                 if said.get("facet") == "sensitivity" else None)):
            if target and value and (value != "public"
                                     or env.get("principal") == self.owner):
                self.classified.setdefault(typed(target), set()).add(value)

    def bind_waiting_routes(self):
        """A route made to a device nobody held belongs to whoever is
        given it first."""
        for route in self.routes.values():
            if not route["holder"]:
                route["holder"] = self.holder_of(route["to"])

    # -- what may leave, and to whom -----------------------------------
    def releasable(self, kind, item):
        """Restrict-only: anything recorded as other than public stays in,
        whatever a caller says. A captured task must be recorded public."""
        recorded = self.recorded(item)
        return recorded <= {"public"} and (kind != "task" or bool(recorded))

    def recorded(self, ident):
        """Every classification filed under this id. A thing is also filed
        under the record that made it, and so are those merged into it."""
        names = {ident}
        if ident in self.things:
            root = self.root(ident)
            for other, thing in self.things.items():
                if self.root(other) == root:
                    names |= {other, thing["created"]}
                    # every record that ever named it: restrict-only
                    names.update(thing.get("named_by", ()))
        return set().union(*(self.classified.get(n, set()) for n in names))

    def holder_of(self, device):
        for pairing in self.pairings.values():
            if self.root(pairing["device"]) == self.root(device) \
                    and pairing["last_counter"] is None:
                return self.root(pairing["holder"])
        return None

    def held(self, route):
        """Why a route may not be delivered or answered now, or None."""
        settings = self.participants.get(route["to"])
        if settings is None:
            return "not included"
        if not settings["inside"] and not (core.may_go(False, route["public"])
                                          and self.releasable(route["kind"],
                                                              route["item"])):
            return "not public"
        if route["holder"] and self.holder_of(route["to"]) != route["holder"]:
            return "the device changed hands"
        return None

    def level(self, route):
        settings = self.participants.get(route["to"]) or {}
        return route["detail"] or settings.get("detail") or core.DEFAULT_LEVEL

    # -- views ---------------------------------------------------------
    def name_of(self, ident):
        thing = self.things.get(self.root(ident)) if ident else None
        return thing["name"] if thing else None

    def participant_views(self):
        out = []
        for ident, thing in self.things.items():
            if thing["kind"] not in PARTICIPANT_KINDS \
                    or self.root(ident) != ident:
                continue
            settings = self.participants.get(ident)
            out.append({"id": ident, "code": core.code_of(ident),
                        "name": thing["name"], "kind": thing["kind"],
                        "included": settings is not None, **(settings or {})})
        return out

    def route_view(self, route):
        live = route["state"] not in ("accepted", "refused", "withdrawn")
        return {**route, "name": self.name_of(route["to"]),
                "held": self.held(route) if live else None,
                "code": core.code_of(route["to"]),
                "item_code": core.code_of(route["item"] or route["id"])}

    def routed(self, item, target):
        """Whether this item already has a live route to this target."""
        return any(r["item"] == item and r["to"] == target
                   and r["state"] != "withdrawn"
                   for r in self.routes.values())

    def devices_of(self, person):
        return [self.root(p["device"]) for p in self.pairings.values()
                if p["last_counter"] is None
                and self.root(p["holder"]) == self.root(person)]

    def facts(self, kind, item):
        """What rules may match on."""
        if kind == "job":
            found = self.jobs.get(item) or {}
        elif kind == "return":
            report = self.reports.get(item) or {}
            job = self.jobs.get(report.get("job")) or {}
            found = {k: report.get(k) or job.get(k) for k in (
                "assignee", "customer", "place", "project")}
        else:
            found = {}
        out = {k: found.get(k) for k in core.MATCH_ON[1:]}
        named = {self.root(v) for v in out.values() if v}
        out["profile"] = [group for group, members in self.groups.items()
                          if named & {self.root(m) for m in members}]
        return out

    def item_view(self, route):
        """The routed thing, with the names it cites. A destination outside
        is not told the name of anything recorded as other than public."""
        kind, item = route["kind"], route["item"]
        settings = self.participants.get(route["to"]) or {}

        def named(ident):
            if not settings.get("inside") \
                    and not self.recorded(ident) <= {"public"}:
                return None
            return self.name_of(ident)
        out = {"id": item or route["id"]}
        if kind == "note":
            out.update(id=route["id"], text=route["text"])
        elif kind == "job":
            job = self.jobs[item]
            out.update(due=job["due"], instruction=job["instruction"],
                       **{k: named(job[k]) for k in (
                           "customer", "place", "project")})
        elif kind == "return":
            out.update(text=self.reports[item]["text"])
        elif kind == "list":
            members = [named(m) for m in self.groups.get(item, [])]
            out.update(name=named(item), members=[m for m in members if m])
        return out

    def slips_for(self, target):
        """What a destination should hold now, fitted to its capacity."""
        settings = self.participants.get(target)
        if settings is None:
            return [], []
        slips = []
        for route in self.routes.values():
            if route["to"] != target or route["state"] in (
                    "withdrawn", "refused") or self.held(route):
                continue
            job = self.jobs.get(route["item"])
            if route["kind"] == "job" and (
                    job is None or self.job_view(job)["status"] == "done"):
                continue
            slips.append({**core.slip(route["kind"], self.item_view(route),
                                      self.level(route)),
                          "route": route["id"],
                          "sender": self.owner})
        return core.fit(slips, settings["max_items"], settings["max_bytes"])
