"""Jobs service: assign, report, review, delegate and repeat."""
from datetime import date, datetime, timedelta

from core.service import Service
from jobs.fold import ACTIONS, Jobs, minutes

MAX_TEXT_BYTES = 800
MAX_GENERATED = 370
SIGNABLE = {"origin", "signature"}
ON_BEHALF = {"by"} | SIGNABLE
FIELDS = {
    "assign": ({"instruction", "assignee", "customer", "place", "due"},
               {"project", "ack_required", "schedule"} | ON_BEHALF),
    "ack": ({"job"}, SIGNABLE),
    "report": ({"kind", "text"}, {"job", "start", "end", "corrects",
                                  "customer", "place", "project", "for",
                                  "by"} | SIGNABLE),
    "choose": ({"report", "over"}, {"by"}),
    "accept": ({"report"}, {"reason"} | ON_BEHALF),
    "refuse_report": ({"report", "reason"}, ON_BEHALF),
    "rule": ({"review"}, {"self_review"}),
    "delegate": ({"person", "rights"}, {"group"}),
    "undelegate": ({"delegation"}, set()),
    "schedule": ({"instruction", "assignee", "customer", "place", "every",
                  "start"}, {"end", "project"}),
    "generate": ({"schedule", "start", "end"}, set()),
    "list": (set(), {"assignee", "status", "start", "end"}),
    "reports": (set(), {"job"}),
    "hours": ({"on"}, {"device"}),
}
ROUTES = {f"/api/jobs/{action}": action for action in FIELDS}
RIGHTS = {"assign": "assign", "accept": "accept", "refuse_report": "accept"}
CUSTOMERS, ASSIGNEES = ("customer", "company"), ("person", "device")


class JobsService(Service):
    name, act_kind, actions, fields, state = \
        "jobs", "job", ACTIONS, FIELDS, Jobs

    # -- validation ----------------------------------------------------
    def text(self, op, value):
        value = value.strip() if isinstance(value, str) else ""
        if not value or len(value.encode()) > MAX_TEXT_BYTES:
            self.refuse(op, "text",
                        f"1 to {MAX_TEXT_BYTES} bytes of text are needed")
        return value

    def day(self, op, value):
        try:
            if len(value) == 10:
                return date.fromisoformat(value)
        except (TypeError, ValueError):
            pass
        self.refuse(op, "date", "dates are YYYY-MM-DD")

    def span(self, op, start, end):
        try:
            if len(start) == len(end) == 16 and minutes(start, end) >= 0:
                return
        except (TypeError, ValueError):
            pass
        self.refuse(op, "time", "start and end are YYYY-MM-DDTHH:MM, in order")

    def thing(self, op, state, ident, kinds, rule):
        if ident not in state.things or \
                state.things[state.root(ident)]["kind"] not in kinds:
            self.refuse(op, rule, f"{rule} must be an existing {kinds[0]}")
        return state.things[ident]["created"]

    def listed(self, op, state, table, ident, rule):
        if ident not in table:
            self.refuse(op, rule, f"no such {rule}")
        return ident

    # -- who may -------------------------------------------------------
    def authorize(self, op, action, state, body):
        super().authorize(op, action, state, body)  # the station submits
        # anything a device sends is judged as that person's, never as the
        # owner's: leaving `by` out must not widen what it may do
        sent = any(body.get(k) is not None for k in SIGNABLE | {"by"})
        if action not in RIGHTS or not sent:
            return
        signer = state.signer(body.get("origin"), body.get("signature"))
        if body.get("by") is None or not signer \
                or signer[0] != state.root(body["by"]) \
                or not state.may(body["by"], RIGHTS[action]):
            self.refuse(op, "not-delegated",
                        "that needs a delegation and their device's signature")

    def check_signed(self, op, action, state, body):
        """A signature must be valid, unused and over what is being done."""
        origin = body.get("origin")
        if origin is None:
            if body.get("signature") is not None:
                self.refuse(op, "signature", "a signature needs its record")
            return
        if not isinstance(origin, dict) or origin.get("action") != action or \
                any(origin.get(k) != v for k, v in self.said(action, body)) \
                or any(k in origin and k not in body
                       for k in set().union(*FIELDS[action]) - SIGNABLE):
            self.refuse(op, "origin-mismatch",
                        "the device record does not say what is being done")
        if body.get("signature") is None:
            if action != "report":
                self.refuse(op, "signature", "only a report may be unsigned")
            return  # kept as a report: it takes effect only if accepted
        if not state.signer(origin, body["signature"]):
            self.refuse(op, "signature",
                        "not signed by a device paired for this record")
        if action == "ack":
            who = state.signer(origin, body["signature"])
            assignee = state.jobs.get(body.get("job"), {}).get("assignee")
            if state.root(assignee) not in who:
                self.refuse(op, "not-assignee",
                            "only the assignee's device acknowledges")
        if state.used(origin, body["signature"]):
            self.refuse(op, "counter-used",
                        "that device has already used this counter")

    def said(self, action, body):
        required, optional = FIELDS[action]
        return [(k, body[k]) for k in (required | optional) - SIGNABLE
                if k in body]

    # -- acts ----------------------------------------------------------
    def plan(self, op, action, state, body):
        signed = {k: body[k] for k in SIGNABLE if body.get(k) is not None}
        text, cites, data, rules = getattr(self, "plan_" + action)(
            op, state, body)

        def check():
            if action in ("assign", "ack", "report", "accept",
                          "refuse_report"):
                self.check_signed(op, action, state, body)
            rules()
        return text, cites, {**data, **signed}, check

    def plan_assign(self, op, state, body):
        cites = [
            self.thing(op, state, body["assignee"], ASSIGNEES, "assignee"),
            self.thing(op, state, body["customer"], CUSTOMERS, "customer"),
            self.thing(op, state, body["place"], ("place",), "place")]
        if body.get("project"):
            cites.append(self.thing(op, state, body["project"], ("project",),
                                    "project"))
        self.day(op, body["due"])
        data = {k: body[k] for k in (
            "assignee", "customer", "place", "due", "project", "schedule",
            "ack_required") if k in body}
        return self.text(op, body["instruction"]), cites, data, lambda: None

    def plan_ack(self, op, state, body):
        job = self.listed(op, state, state.jobs, body["job"], "job")
        return "acknowledged", [job], {"job": job}, lambda: None

    def plan_report(self, op, state, body):
        # time and notes may stand alone: not all work is assigned first
        job = body.get("job")
        if job is not None:
            job = self.listed(op, state, state.jobs, job, "job")
        data = {"kind": body["kind"]} if job is None else \
            {"job": job, "kind": body["kind"]}
        for name in ("for", "by"):
            if body.get(name) is not None:
                self.thing(op, state, body[name], ("person",), "person")
                data[name] = body[name]
        if body["kind"] not in ("done", "time", "note"):
            self.refuse(op, "kind", "a report is done, time or note")
        if body["kind"] == "done" and job is None:
            self.refuse(op, "job", "done is said of a job")
        if body["kind"] == "time":
            self.span(op, body.get("start"), body.get("end"))
            data.update(start=body["start"], end=body["end"])
        cites = [] if job is None else [job]
        for name, kinds in (("customer", CUSTOMERS), ("place", ("place",)),
                            ("project", ("project",))):
            if body.get(name):
                cites.append(self.thing(op, state, body[name], kinds, name))
                data[name] = body[name]
        if body.get("corrects"):
            old = self.listed(op, state, state.reports, body["corrects"],
                              "report")
            if state.reports[old]["job"] != job \
                    or state.reports[old]["kind"] != body["kind"]:
                self.refuse(op, "report", "a correction is of the same job "
                            "and kind")
            data["corrects"] = old
            cites.append(old)
        def check():
            who, subject = body.get("by"), body.get("for")
            if subject is None:
                return
            if who is not None and state.root(who) != state.root(subject) \
                    and not state.may(who, "enter", subject):
                self.refuse(op, "not-delegated", "entering for another needs "
                            "that right in a group they belong to")
        return self.text(op, body["text"]), cites, data, check

    def plan_choose(self, op, state, body):
        report = self.listed(op, state, state.reports, body["report"],
                             "report")
        over = self.listed(op, state, state.reports, body["over"], "report")

        def check():
            if over not in state.clashes(report):
                self.refuse(op, "no-clash", "those two do not clash")
            who = body.get("by")
            subject = state.subject(state.reports[report])
            if who is not None and state.root(who) != subject \
                    and not state.may(who, "correct", subject):
                self.refuse(op, "not-delegated", "choosing for another needs "
                            "the right to correct in their group")
        data = {"report": report, "over": over}
        if body.get("by") is not None:
            self.thing(op, state, body["by"], ("person",), "person")
            data["by"] = body["by"]
        return "chose", [report, over], data, check

    def plan_review(self, op, state, body, default):
        report = self.listed(op, state, state.reports, body["report"],
                             "report")
        reason = self.text(op, body.get("reason") or default)

        def check():
            if body.get("by") is None:
                return  # the owner may review anything, and review again
            held = state.reports[report]
            if held["review"] is not None:
                self.refuse(op, "reviewed", "only the owner reviews again")
            if state.self_review:
                return
            theirs = set(held["signer"] or ())
            if held["job"] is not None:
                theirs.add(state.jobs[held["job"]]["assignee"])
            roots = {state.root(i) for i in theirs}
            # work of a device is its holder's, whoever held it
            roots |= {state.root(p["holder"]) for p in state.pairings.values()
                      if state.root(p["device"]) in roots}
            unknown = held["origin"] is not None and not held["signer"]
            if unknown or state.root(body["by"]) in roots:
                self.refuse(op, "self-review", "only the owner reviews this: "
                            "its author is the reviewer or cannot be shown")
        return reason, [report], {"report": report}, check

    def plan_accept(self, op, state, body):
        return self.plan_review(op, state, body, "accepted")

    def plan_refuse_report(self, op, state, body):
        return self.plan_review(op, state, body, "refused")

    def plan_rule(self, op, state, body):
        if body["review"] not in ("auto", "required"):
            self.refuse(op, "review", "review is auto or required")
        own = body.get("self_review", "refused")
        if own not in ("allowed", "refused"):
            self.refuse(op, "review", "self_review is allowed or refused")
        return (f"review {body['review']}", [],
                {"review": body["review"], "self_review": own}, lambda: None)

    def plan_delegate(self, op, state, body):
        person = self.thing(op, state, body["person"], ("person",), "person")
        rights = body["rights"]
        if not isinstance(rights, list) or \
                not set(rights) <= {"assign", "accept", "enter", "correct"}:
            self.refuse(op, "rights",
                        "rights are assign, accept, enter and correct")
        data = {"person": body["person"], "rights": sorted(rights)}
        cites = [person]
        group = body.get("group")
        if group is not None:
            cites.append(self.thing(op, state, group, ("profile",), "profile"))
            data["group"] = group
        elif set(rights) & {"enter", "correct"}:
            self.refuse(op, "rights", "enter and correct are given in a group")
        return "delegated", cites, data, lambda: None

    def plan_undelegate(self, op, state, body):
        def check():
            self.listed(op, state, state.delegations, body["delegation"],
                        "delegation")
        return ("undelegated", [body["delegation"]],
                {"delegation": body["delegation"]}, check)

    def plan_schedule(self, op, state, body):
        text, cites, data, rules = self.plan_assign(
            op, state, {**{k: v for k, v in body.items() if k != "end"},
                        "due": body["start"]})
        if body["every"] not in ("day", "week"):
            self.refuse(op, "every", "every is day or week")
        if body.get("end"):
            self.day(op, body["end"])
            data["end"] = body["end"]
        del data["due"]
        data.update(every=body["every"], start=body["start"])
        return text, cites, data, rules

    # -- repeating jobs ------------------------------------------------
    def run(self, action, body):
        if action == "generate":
            return self.generate("jobs.generate", body)
        return super().run(action, body)

    def generate(self, op, body):
        state = self.load(op, body)
        self.authorize(op, "generate", state, body)
        ident = self.listed(op, state, state.schedules, body["schedule"],
                            "schedule")
        plan = state.schedules[ident]
        first = self.day(op, plan["start"])
        step = timedelta(days=1 if plan["every"] == "day" else 7)
        low = max(first, self.day(op, body["start"]))
        high = self.day(op, body["end"])
        if plan.get("end"):
            high = min(high, self.day(op, plan["end"]))
        due = first
        while due < low:
            due += step
        days = []
        while due <= high:
            days.append(due.isoformat())
            due += step
        if len(days) > MAX_GENERATED:
            self.refuse(op, "too-many",
                        f"generate at most {MAX_GENERATED} jobs at once")
        made = []
        for day in days:
            job = {"board": body["board"], "principal": body["principal"],
                   "request_key": f"s-{ident[7:19]}-{day.replace('-', '')}",
                   "declare_kinds": body.get("declare_kinds"),
                   "viewer_envelope": body.get("viewer_envelope"),
                   "schedule": ident, "due": day,
                   **{k: plan[k] for k in (
                       "instruction", "assignee", "customer", "place",
                       "project") if plan.get(k)}}
            job = {k: v for k, v in job.items() if v is not None}
            one = self.write("jobs.assign", "assign", job)
            if one["status"] != "accepted":
                return {"status": "partial" if made else one["status"],
                        "operation": op, "made": made, "failed": one}
            made.append(one["act"]["act_digest"])
        return {"status": "accepted", "operation": op, "made": made}

    # -- reads ---------------------------------------------------------
    def read(self, op, action, state, body):
        if action == "hours":
            device = body.get("device")
            if device is not None:
                self.thing(op, state, device, ("device",), "device")
            try:
                first, last = state.period(self.day(op, body["on"]), device)
            except OverflowError:
                self.refuse(op, "date", "that period is off the calendar")
            return {"status": "read", "operation": op,
                    **state.hours(first.isoformat(), last.isoformat(),
                                  device)}
        if action == "reports":
            items = [state.report_view(r) for r in state.reports.values()
                     if body.get("job") in (None, r["job"])]
        else:
            items = [state.job_view(j) for j in state.jobs.values()]
            if body.get("assignee"):
                who = state.root(body["assignee"])
                items = [j for j in items
                         if state.root(j["assignee"]) == who]
            items = [j for j in items
                     if body.get("status") in (None, j["status"])
                     and (body.get("start") or "") <= j["due"]
                     <= (body.get("end") or "9999")]
        return {"status": "read", "operation": op, "items": items}


def route(path, body, call):
    return JobsService(call).route(ROUTES[path], body)
