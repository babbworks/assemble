"""Sync service: send a device its work, take its records, prove receipt."""
import os
import textwrap

from core.identity import public_key_hex, sign_record
from core.journal import parse_journal
from core.outcomes import Stop
from core.submit import canonical, tagged_digest
from genero import core
from genero import service as genero_service
from jobs import service as jobs_service
from jobs.fold import Jobs
from records import service as records_service
from records.fold import SCREEN_FIELDS, valid_screen
from records.service import Records

FIELDS = {
    "send": ({"device", "start", "end"}, {"width", "height", "fields"}),
    "preview": ({"device", "start", "end"}, {"width", "height", "fields"}),
    "receive": ({"device", "records"}, set()),
}
ROUTES = {f"/api/sync/{action}": action for action in FIELDS}
MAX_RECORDS = 500
TAKES = ("create", "ack", "report", "genero-ack")


def station_secret():
    """The station's signing seed, made on first use and readable by us only."""
    path = os.environ.get("ASSEMBLE_STATION_KEY")
    if not path:
        return None
    try:
        handle = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError:
        pass
    else:
        with os.fdopen(handle, "wb") as out:
            out.write(os.urandom(32))
    with open(path, "rb") as saved:
        secret = saved.read()
    return secret if len(secret) == 32 else None


def screen(job, names, width, height, fields):
    """How one job reads on the device, and whether anything was cut off."""
    # what the station chose not to send is simply not on the screen
    values = {"instruction": job.get("instruction", ""), "due": job["due"],
              "place": names.get(job.get("place"), ""),
              "customer": names.get(job.get("customer"), "")}
    parts = [values[field] for field in fields]
    lines = [line for part in parts for line in textwrap.wrap(part, width)]
    return {"job": job["id"], "lines": lines[:height],
            "cut": len(lines) > height}


class Sync(Records):
    name, act_kind, actions, fields, state = \
        "sync", "sync", ("send", "receive"), FIELDS, Jobs

    def pairing(self, op, state, device):
        for pairing in state.pairings.values():
            if pairing["device"] == device and pairing["last_counter"] is None:
                return pairing
        self.refuse(op, "not-paired", "that device has no key in force")

    # -- sending -------------------------------------------------------
    def gather(self, op, state, body):
        """What would be sent, and the screen it would be read on."""
        holder = self.pairing(op, state, body["device"])["holder"]
        mine = {state.root(holder), state.root(body["device"])}
        jobs = []
        for job in state.jobs.values():
            seen = state.job_view(job)
            if seen["status"] != "done" \
                    and state.root(job["assignee"]) in mine \
                    and body["start"] <= job["due"] <= body["end"]:
                jobs.append({k: job[k] for k in (
                    "id", "instruction", "due", "ack_required", "customer",
                    "place", "project") if job[k] is not None})
        jobs, extra = self.routed(op, state, body, jobs)
        things = sorted({job[k] for job in jobs
                         for k in ("customer", "place", "project") if k in job})
        names = {i: state.things[state.root(i)]["name"] for i in things}
        self.payload = {"device": body["device"], "person": holder,
                        "start": body["start"], "end": body["end"],
                        "jobs": jobs, "names": names, **extra}
        saved = state.screen_setup(body["device"])
        self.setup = {k: body.get(k, saved[k]) for k in saved}
        if not valid_screen(**self.setup):
            self.refuse(op, "size", "8 to 80 wide, 1 to 40 high, showing "
                        f"some of {SCREEN_FIELDS}")
        return jobs, things

    def ask(self, op, action, body, **fields):
        """Genero, through its public operations only."""
        request = {k: body[k] for k in ("board", "viewer_envelope")
                   if body.get(k) is not None}
        answer = genero_service.route(
            f"/api/genero/{action}", {**request, **fields}, self.call)
        if answer["status"] not in ("read", "accepted"):
            raise Stop({**answer, "operation": op})
        return answer

    def routed(self, op, state, body, jobs):
        """Once a board routes to this device or has rules, Genero says which
        jobs go and how much of each; before that, nothing changes."""
        held = self.ask(op, "outbox", body, device=body["device"])
        self.unsent = held["unsent"]
        if not held["rules"] and not held["routed"]:
            return jobs, {}
        shown = {s["route"]: s for s in held["slips"]
                 if not (s["kind"] == "job" and s.get("due")
                         and not body["start"] <= s["due"] <= body["end"])}
        by_item = {s["id"]: s for s in shown.values() if s["kind"] == "job"}
        everything = {i: state.jobs[i] for i in by_item}
        chosen = []
        for ident, one in by_item.items():
            job = everything[ident]
            keep = ["id", "due", "ack_required"]
            keep += [k for k in ("customer", "place", "project") if k in one]
            keep += ["instruction"] if "text" in one else []
            chosen.append({k: job[k] for k in keep if job[k] is not None})
        self.unsent = [r for r in self.unsent if r in shown]
        device = state.things[state.root(body["device"])]
        return chosen, {"me": {"code": core.code_of(state.root(body["device"])),
                               "name": device["name"]},
                        "slips": list(shown.values()), "held": held["held"],
                        "withdrawn": held["withdrawn"]}

    def screens(self):
        return [screen(job, self.payload["names"], **self.setup)
                for job in self.payload["jobs"]]

    def plan(self, op, action, state, body):
        jobs, things = self.gather(op, state, body)
        # the log keeps which ids left the station, never the names
        data = {"device": body["device"], "jobs": [j["id"] for j in jobs],
                "things": things,
                "digest": tagged_digest(canonical(self.payload))}
        return "sent", data["jobs"], data, lambda: None

    def result(self, action, state, body, main, data):
        unmarked = []
        for ident in self.unsent:
            # the send is already recorded: a mark that fails is said, and
            # the next send marks it again
            try:
                self.ask("sync.send", "sent", body, route=ident,
                         principal=body["principal"],
                         request_key=genero_service.short(body["request_key"],
                                                          ident))
            except Stop:
                unmarked.append(ident)
        return {**({"unmarked": unmarked} if unmarked else {}),
                "payload": self.payload, "setup": self.setup,
                "screens": self.screens()}

    def read(self, op, action, state, body):
        self.gather(op, state, body)
        return {"status": "read", "operation": op, "setup": self.setup,
                "screens": self.screens()}

    # -- receiving -----------------------------------------------------
    def run(self, action, body):
        if action == "receive":
            return self.receive("sync.receive", body)
        if action == "preview":
            return self.read("sync.preview", action,
                             self.load("sync.preview", body), body)
        return self.write("sync.send", "send", body)

    def receive(self, op, body):
        state = self.load(op, body)
        self.authorize(op, "receive", state, body)
        pairing = self.pairing(op, state, body["device"])
        records = body["records"]
        if not isinstance(records, list) or len(records) > MAX_RECORDS:
            self.refuse(op, "records", f"at most {MAX_RECORDS} records")
        secret = station_secret()
        if secret is None:
            self.refuse(op, "station-key",
                        "ASSEMBLE_STATION_KEY must name the station key file")
        outcomes = [(record, self.take(op, body, record))
                    for record in records]
        return self.receipt(op, body, pairing, secret, outcomes)

    def take(self, op, body, record):
        """One record, through the service that owns it."""
        origin = record.get("origin") if isinstance(record, dict) else None
        if not isinstance(origin, dict) or origin.get("device") != body["device"]:
            return {"status": "refused", "rule": "sync.device"}
        if not record.get("signature"):
            return {"status": "refused", "rule": "sync.unsigned"}
        action = origin.get("action")
        if action not in TAKES:
            return {"status": "refused", "rule": "sync.action"}
        request = {k: v for k, v in origin.items()
                   if k not in ("device", "counter", "action")}
        if set(request) & {"board", "principal", "request_key", "identity",
                           "viewer_envelope", "declare_kinds", "origin",
                           "signature", "by"}:
            return {"status": "refused", "rule": "sync.field"}
        request.update(
            board=body["board"], principal=body["principal"],
            origin=origin, signature=record["signature"],
            request_key="d-" + tagged_digest(canonical(origin))[7:39])
        for name in ("viewer_envelope", "declare_kinds"):
            if body.get(name) is not None:
                request[name] = body[name]
        if action == "genero-ack":
            return genero_service.route("/api/genero/ack", request, self.call)
        owner = records_service if action == "create" else jobs_service
        return owner.route(f"/api/{'records' if action == 'create' else 'jobs'}"
                           f"/{action}", request, self.call)

    def receipt(self, op, body, pairing, secret, outcomes):
        """Say what is in the log, by reading the log again."""
        state = self.load(op, body)
        verified, refused = [], []
        for record, outcome in outcomes:
            origin = record.get("origin") if isinstance(record, dict) else None
            if not isinstance(origin, dict):
                refused.append({"rule": outcome.get("rule")})
                continue
            digest = tagged_digest(canonical(origin))
            if origin.get("device") == body["device"] and state.holds(origin):
                verified.append(digest)
            else:
                refused.append({"digest": digest,
                                "counter": origin.get("counter"),
                                "status": outcome.get("status"),
                                "rule": outcome.get("rule")})
        said = {"station": public_key_hex(secret), "device": body["device"],
                "board": body["board"], "verified": verified,
                "refused": refused, "after_sync": pairing["after_sync"]}
        status = "accepted" if not refused else \
            "partial" if verified else "refused"
        return {"status": status, "operation": op,
                "receipt": {"body": said,
                            "signature": sign_record(secret, said)}}


def route(path, body, call):
    return Sync(call).route(ROUTES[path], body)
