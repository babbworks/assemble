"""Genero, Assemble's router: where should this go, may it go there, and did
it arrive? It does not do, review or complete the work."""
import os

from core.outcomes import Stop
from core.service import Service
from core.submit import canonical, tagged_digest
from genero import core
from genero.fold import ACTIONS, PARTICIPANT_KINDS, Routing
from genero.folder import Folder

# outside targets are delivered by whatever a deployment puts here:
# .send(route, slip) and .lookup(route) -> whether it already arrived
ADAPTERS = {}
FIELDS = {
    "include": ({"thing"}, {"inside", "detail", "max_items", "max_bytes"}),
    "exclude": ({"thing"}, set()),
    "rules": (set(), {"rules"}),  # [] clears them
    "route": ({"kind"}, {"item", "to", "detail", "public", "text"}),
    "sent": ({"route"}, {"state", "reason"}),
    "ack": ({"route", "state"}, {"by", "on_behalf", "reason", "origin",
                                 "signature", "form", "time"}),
    "withdraw": ({"route"}, {"reason"}),
    "run": (set(), set()),
    "deliver": ({"to"}, {"by_hand"}),
    "list": (set(), {"to", "state"}),
    "participants": (set(), set()),
    "outbox": ({"device"}, set()),
}
# run and deliver write several records, so they need a writer's fields
WRITES = ACTIONS + ("run", "deliver")
ROUTES = {f"/api/genero/{action}": action for action in FIELDS}
MAX_NOTE_BYTES = 800


def short(*parts):
    """A request key that is the same whenever these are."""
    return "g" + tagged_digest(canonical(list(parts)))[7:30]


class Genero(Service):
    name, act_kind, fields, state = "genero", "genero", FIELDS, Routing
    actions = WRITES

    def __init__(self, call, dispatch=None):
        super().__init__(call)
        self.dispatch = dispatch  # body -> dispatch.assign's answer

    def run(self, action, body):
        if action in ("run", "deliver", "route"):
            op = f"genero.{action}"
            state = self.load(op, body)
            self.authorize(op, action, state, body)
            return getattr(self, "_" + action)(op, state, body)
        return super().run(action, body)

    # -- one record each -----------------------------------------------
    def participant(self, op, state, ident):
        if ident not in state.participants:
            self.refuse(op, "not-included",
                        "only named and included things take part")
        return state.participants[ident]

    def known_route(self, op, state, ident):
        if ident not in state.routes:
            self.refuse(op, "route-unknown", "no such route")
        return state.routes[ident]

    def follow(self, op, route, event):
        if not core.step(route["state"], event):
            self.refuse(op, "state", f"{route['state']} cannot become {event}")

    def plan(self, op, action, state, body):
        nothing = lambda: None
        if action == "include":
            thing = state.things.get(body["thing"])
            if thing is None or thing["kind"] not in PARTICIPANT_KINDS:
                self.refuse(op, "kind", "a participant is a "
                            f"{', '.join(PARTICIPANT_KINDS)} already named")
            # included again, what is not said is kept: a change to one
            # setting never widens another; null clears a capacity
            held = state.participants.get(body["thing"]) or {}
            said = {k: body[k] if k in body else held.get(k) for k in (
                "inside", "detail", "max_items", "max_bytes")}
            inside = said["inside"]
            if inside is None and (
                    thing["kind"] == "person" or thing["kind"] == "device"
                    and state.view(body["thing"])["paired_to"]):
                inside = True
            if type(inside) is not bool:
                self.refuse(op, "inside", "say whether it is inside the "
                            "station or outside it")
            detail = said["detail"]
            limits = {k: said[k] for k in ("max_items", "max_bytes")}
            if detail not in (None, *core.LEVELS) or any(
                    v is not None and (type(v) is not int or v < 1)
                    for v in limits.values()):
                self.refuse(op, "settings", "detail is one of "
                            f"{list(core.LEVELS)}; capacities are whole "
                            "numbers above 0")
            return ("include", [thing["created"]],
                    {"thing": body["thing"], "inside": inside,
                     "detail": detail, **limits}, nothing)
        if action == "exclude":
            self.participant(op, state, body["thing"])
            return ("exclude", [state.things[body["thing"]]["created"]],
                    {"thing": body["thing"]}, nothing)
        if action == "rules":
            problem = core.rules_problem(body.get("rules"))
            if problem:
                self.refuse(op, "rules", problem)
            return "rules", [], {"rules": body["rules"]}, nothing
        if action == "route":
            data = {k: body.get(k) for k in (
                "kind", "item", "to", "for", "holder", "detail", "public",
                "rules")}
            item = body.get("item")
            # a thing's id need not be a record; its making record is
            if body["kind"] == "list":
                item = state.things[item]["created"]
            cites = [item] if item else []
            text = body["text"] if body["kind"] == "note" else body["kind"]
            return text, cites, data, nothing
        route = self.known_route(op, state, body["route"])
        data = {"route": body["route"]}
        if body.get("reason"):
            data["reason"] = str(body["reason"])[:MAX_NOTE_BYTES]
        if action == "withdraw":
            return ("withdrawn", [body["route"]], data,
                    lambda: self.follow(op, route, "withdrawn"))
        data["state"] = body.get("state", "sent")
        if action == "sent":
            if data["state"] not in ("sent", "unknown", "failed"):
                self.refuse(op, "state", "sent, unknown or failed")
            return (data["state"], [body["route"]], data,
                    lambda: self.follow(op, route, data["state"]))
        return self.plan_ack(op, state, body, route, data)

    def plan_ack(self, op, state, body, route, data):
        said, origin = data["state"], body.get("origin")
        if said not in core.ACK_STATES:
            self.refuse(op, "state", f"one of {list(core.ACK_STATES)}")
        if origin is not None:
            signer = state.signer(origin, body.get("signature"))
            if not signer or signer[1] != state.root(route["to"]) \
                    or origin.get("route") != body["route"] \
                    or origin.get("state") != said \
                    or origin.get("form") != core.ACK_FORM:
                self.refuse(op, "signature",
                            "not signed by the device it was sent to")
            data.update(origin=origin, signature=body["signature"])
        elif body.get("on_behalf"):
            data["on_behalf"] = True
        else:
            mine = {route["to"], route["for"]}
            mine |= {p["holder"] for p in state.pairings.values()
                     if p["device"] == route["to"]
                     and p["last_counter"] is None}
            if body.get("by") not in mine - {None}:
                self.refuse(op, "not-yours", "only the destination, or the "
                            "Operator on its behalf, may answer")
            data["by"] = body["by"]
        why = state.held(route)
        if why:
            self.refuse(op, "held", why)

        def check():
            if origin is not None and state.used(origin, body["signature"]):
                self.refuse(op, "counter-used",
                            "that device has already used this counter")
            self.follow(op, route, said)
        return said, [body["route"]], data, check

    def result(self, action, state, body, main, data):
        return {"route": main["act_digest"]} if action == "route" else {}

    # -- routing -------------------------------------------------------
    def targets(self, op, state, to, facts):
        """The participants a destination means: (target, for whom)."""
        if to == "assignee":
            to = facts.get("assignee")
            if not to:
                self.refuse(op, "no-destination", "this has no assignee")
        to = state.root(to)
        thing = state.things.get(to)
        if thing and thing["kind"] == "profile":
            members = state.groups.get(to, [])
            if not members:
                self.refuse(op, "no-destination", "that batch is empty")
            return [found for member in members
                    for found in self.targets(op, state, member, facts)]
        if thing and thing["kind"] == "person":
            devices = state.devices_of(to)
            if len(devices) == 1 and devices[0] in state.participants:
                return [(devices[0], to)]
        self.participant(op, state, to)
        return [(to, None)]

    def check_item(self, op, state, body):
        kind, item = body["kind"], body.get("item")
        if kind not in core.KINDS:
            self.refuse(op, "kind", f"one of {list(core.KINDS)}")
        if kind == "note":
            text = body.get("text")
            if item or not isinstance(text, str) or not text.strip() \
                    or len(text.encode()) > MAX_NOTE_BYTES:
                self.refuse(op, "item", "a note is its own text, 1 to "
                            f"{MAX_NOTE_BYTES} bytes")
            return
        held = {"job": state.jobs, "return": state.reports,
                "task": state.seen,
                "list": {i for i, t in state.things.items()
                         if t["kind"] == "profile"}}[kind]
        if item not in held or "text" in body:
            self.refuse(op, "item", f"no {kind} {item}")

    def _route(self, op, state, body):
        self.check_item(op, state, body)
        rule, to, detail = None, body.get("to"), body.get("detail")
        facts = state.facts(body["kind"], body.get("item"))
        if detail not in (None, *core.LEVELS):
            self.refuse(op, "settings", f"detail is one of {list(core.LEVELS)}")
        if to is None:
            rule = core.match(state.rules, body["kind"], facts)
            if rule is None:
                self.refuse(op, "no-rule", "no rule says where this goes")
            to, detail = rule["to"], detail or rule.get("detail")
        targets = self.targets(op, state, to, facts)
        public = body.get("public") is True
        releasable = state.releasable(body["kind"], body.get("item"))
        for target, _ in targets:
            # all or nothing, before any record is written
            if not core.may_go(state.participants[target]["inside"],
                               public and releasable):
                self.refuse(op, "private", "only what is marked public "
                            "goes outside the station")
        made, last = [], None
        for target, person in targets:
            one = {k: v for k, v in body.items() if k != "text" or v}
            one.update(to=target, public=public, detail=detail,
                       request_key=body["request_key"] if len(targets) == 1
                       else short(body["request_key"], target))
            one["for"] = person
            one["holder"] = state.holder_of(target)
            one["rules"] = state.rules_id if rule else None
            last = self.write(op, "route", one)
            if last["status"] != "accepted":
                return {**last, "routes": made}
            made.append(last["route"])
        return {"status": "accepted", "operation": op, "routes": made,
                "request_key": body["request_key"]}

    def _run(self, op, state, body):
        made, unrouted = [], []
        waiting = [("job", i) for i, j in state.jobs.items()
                   if state.job_view(j)["status"] != "done"]
        waiting += [("return", i) for i, r in state.reports.items()
                    if r["review"] is None and not r["auto"]]
        live = {r["item"] for r in state.routes.values()}
        for kind, item in waiting:
            if item in live:
                continue
            one = {k: v for k, v in body.items() if k != "request_key"}
            one.update(kind=kind, item=item,
                       request_key=short("run", item, state.rules_id))
            try:
                outcome = self._route(op, state, one)
            except Stop as stop:
                unrouted.append({"kind": kind, "item": item,
                                 "rule": stop.outcome.get("rule")})
                continue
            if outcome["status"] != "accepted":
                return {**outcome, "routes": made, "unrouted": unrouted}
            made += outcome["routes"]
        return {"status": "accepted", "operation": op, "routes": made,
                "unrouted": unrouted}

    # -- delivery ------------------------------------------------------
    def mark(self, op, body, route, state_now, reason=None):
        one = {k: v for k, v in body.items() if k not in ("to", "by_hand")}
        one.update(route=route["id"], state=state_now,
                   request_key=short(body["request_key"], route["id"],
                                     state_now))
        if reason:
            one["reason"] = reason
        return self.write(op, "sent", one)

    def _deliver(self, op, state, body):
        to = state.root(body["to"])
        self.participant(op, state, to)
        kind = state.things[to]["kind"]
        waiting = [r for r in state.routes.values() if r["to"] == to
                   and r["state"] in ("routed", "unknown", "failed")
                   and not state.held(r)]
        if kind == "device":
            self.refuse(op, "by-sync", "a device gets its items in its next "
                        "sync")
        if kind == "person" and not body.get("by_hand"):
            self.refuse(op, "by-hand", "no device: pass it on, then say "
                        "by_hand")
        done, status = [], "accepted"
        for route in waiting:
            if kind == "person":
                outcome, reason = "sent", None
            elif kind == "agent":
                outcome, reason = self.to_agent(op, state, body, route)
            else:
                outcome, reason = self.to_outside(op, state, route)
            if outcome is None:
                continue  # it reads its own list
            written = self.mark(op, body, route, outcome, reason)
            if written["status"] != "accepted":
                return {**written, "delivered": done}
            done.append({"route": route["id"], "state": outcome,
                         "reason": reason})
            if outcome != "sent":
                status = "unknown" if outcome == "unknown" else "partial"
        return {"status": status, "operation": op, "delivered": done}

    def to_agent(self, op, state, body, route):
        """Through dispatch when it can; a retry repeats its request key."""
        if route["kind"] != "task" or self.dispatch is None:
            return None, None
        request = {k: body[k] for k in ("board", "principal",
                                        "viewer_envelope", "declare_kinds")
                   if body.get(k) is not None}
        request.update(capture_digest=route["item"],
                       agent=state.name_of(route["to"]),
                       request_key="g" + route["id"][7:27])
        answer = self.dispatch(request)
        if answer.get("status") in ("accepted", "partial"):
            return "sent", None
        if answer.get("rule") == "svc.agent-unnamed":
            return None, None
        if answer.get("status") == "unknown":
            return "unknown", answer.get("reason")
        return "failed", answer.get("reason")

    def to_outside(self, op, state, route):
        adapter = ADAPTERS.get(state.name_of(route["to"])) \
            or ADAPTERS.get("outside")
        if adapter is None and os.environ.get("ASSEMBLE_OUTSIDE_DIR"):
            adapter = Folder(os.environ["ASSEMBLE_OUTSIDE_DIR"],
                             core.code_of(route["to"]))
        if adapter is None:
            self.refuse(op, "no-adapter", "this deployment has no connection "
                        "to that target")
        slip = core.slip(route["kind"], state.item_view(route),
                         state.level(route))
        try:
            if not adapter.lookup(route["id"]):  # never send twice
                adapter.send(route["id"], slip)
        except Exception as exc:
            return "unknown", f"{type(exc).__name__}: {exc}"
        return "sent", None

    # -- reading -------------------------------------------------------
    def read(self, op, action, state, body):
        if action == "participants":
            items = state.participant_views()
            return {"status": "read", "operation": op, "items": items}
        if action == "outbox":
            device = state.root(body["device"])
            now, waiting = state.slips_for(device)
            return {"status": "read", "operation": op, "slips": now,
                    "held": len(waiting),
                    "withdrawn": [r["id"] for r in state.routes.values()
                                  if r["to"] == device
                                  and r["state"] == "withdrawn"],
                    "unsent": [s["route"] for s in now
                               if state.routes[s["route"]]["state"]
                               == "routed"],
                    "rules": state.rules_id,
                    "routed": any(r["to"] == device
                                  for r in state.routes.values())}
        routes = [state.route_view(r) for r in state.routes.values()
                  if body.get("to") in (None, r["to"])
                  and body.get("state") in (None, r["state"])]
        return {"status": "read", "operation": op, "routes": routes,
                "rules": state.rules}


def route(path, body, call, dispatch=None):
    return Genero(call, dispatch).route(ROUTES[path], body)
