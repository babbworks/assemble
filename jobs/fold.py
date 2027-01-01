"""What the log says about jobs. Nothing here is stored."""
import re
from datetime import datetime

from records.fold import Things

BRIDGE = "bridge/jobs-{}/1"
ACTIONS = ("assign", "ack", "report", "accept", "refuse_report", "rule",
           "delegate", "undelegate", "schedule", "generate", "choose")
BRIDGES = {BRIDGE.format(a): a for a in ACTIONS}


STAMP = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}", re.ASCII)


def minutes(start, end):
    """Between two YYYY-MM-DDTHH:MM times; anything written otherwise raises,
    so that the first ten characters are always the day."""
    if not (STAMP.fullmatch(start) and STAMP.fullmatch(end)):
        raise ValueError("times are YYYY-MM-DDTHH:MM")
    return int((datetime.fromisoformat(end)
                - datetime.fromisoformat(start)).total_seconds() // 60)


class Jobs(Things):
    def __init__(self, records):
        self.jobs, self.reports, self.delegations = {}, {}, {}
        self.schedules, self.rule = {}, "required"
        self.self_review = False
        self.chosen = {}  # (report, report) -> the one that stands
        super().__init__(records)

    def _fold(self, rec):
        super()._fold(rec)
        env, act = rec["env"], rec["act"]
        action = BRIDGES.get((env.get("bridge") or {}).get("id"))
        data = (act.get("data") or {}).get("job")
        if action is None or act.get("kind") != "act" or \
                not isinstance(data, dict) or \
                env.get("principal") != self.owner:
            return
        digest = rec["digest"]
        text = ((act.get("roles") or {}).get("m") or {}).get("value")
        if action == "assign":
            self.jobs[digest] = {
                "id": digest, "instruction": text, "acked": False,
                "ack_required": bool(data.get("ack_required")),
                **{k: data.get(k) for k in (
                    "assignee", "customer", "place", "due", "project",
                    "schedule")}}
        elif action == "ack" and data.get("job") in self.jobs:
            self.jobs[data["job"]]["acked"] = True
        elif action == "report" and (data.get("job") is None
                                    or data["job"] in self.jobs):
            if data.get("kind") == "time":
                minutes(data["start"], data["end"])  # raises if malformed
            origin, signer = data.get("origin"), None
            # signed only if the device signed what was recorded
            if digest in self.signed and origin.get("action") == "report" \
                    and origin.get("job") == data.get("job") \
                    and all(origin.get(k) == data.get(k) for k in (
                        "customer", "place", "project", "start", "end",
                        "corrects", "for")) \
                    and origin.get("kind") == data.get("kind") \
                    and origin.get("text") == text:
                signer = self.signed[digest][:2]
            self.reports[digest] = {
                "signer": signer,
                "id": digest, "text": text, "review": None,
                "auto": self.rule == "auto",
                **{k: data.get(k) for k in (
                    "job", "kind", "start", "end", "corrects", "origin",
                    "customer", "place", "project", "for", "by")}}
        elif action == "choose" and data.get("report") in self.reports \
                and data.get("over") in self.reports:
            pair = frozenset((data["report"], data["over"]))
            self.chosen[pair] = data["report"]
        elif action in ("accept", "refuse_report") \
                and data.get("report") in self.reports:
            self.reports[data["report"]]["review"] = \
                "accept" if action == "accept" else "refuse"
        elif action == "rule":
            self.rule = data.get("review")
            self.self_review = data.get("self_review") == "allowed"
        elif action == "delegate":
            self.delegations[digest] = {"person": data.get("person"),
                                        "rights": data.get("rights") or [],
                                        "group": data.get("group")}
        elif action == "undelegate":
            self.delegations.pop(data.get("delegation"), None)
        elif action == "schedule":
            self.schedules[digest] = {"instruction": text, **{
                k: data.get(k) for k in (
                    "assignee", "customer", "place", "project", "every",
                    "start", "end")}}

    # -- signatures ----------------------------------------------------
    def signer(self, origin, signature):
        """(holder, device) when a device record is signed by a key now
        covering it, else None."""
        pairing = self.signed_pairing(origin, signature)
        if not pairing:
            return None
        held = self.pairings[pairing]
        return self.root(held["holder"]), self.root(held["device"])

    def may(self, person, right, over=None):
        """A right held by a person; `over` asks it for another person, which
        a right granted within a group gives only for that group's members."""
        for d in self.delegations.values():
            if self.root(d["person"]) != self.root(person) \
                    or right not in d["rights"]:
                continue
            if d["group"] is None:
                if over is None:
                    return True
            elif over is not None and self.root(over) in {
                    self.root(m) for m in self.groups.get(d["group"], ())}:
                return True
        return False

    # -- whose time, and who entered it --------------------------------
    def subject(self, report):
        """The person the time is for, or None when nothing says."""
        if report["for"]:
            return self.root(report["for"])
        if report["signer"]:
            return self.root(report["signer"][0])
        if report["job"] is None:
            return None
        who = self.root(self.jobs[report["job"]]["assignee"])
        for p in self.pairings.values():
            if self.root(p["device"]) == who:
                return self.root(p["holder"])
        return who

    def maker(self, report):
        if report["by"]:
            return self.root(report["by"])
        return self.root(report["signer"][0]) if report["signer"] else None

    def own(self, report):
        return self.maker(report) is not None \
            and self.maker(report) == self.subject(report)

    def allowed(self, report):
        """Would it count, were it the only entry for its time?"""
        if report["review"] is not None:
            return report["review"] == "accept"
        if not report["auto"] or not self.may_replace(report):
            return False
        if report["for"] and report["by"]:
            # entered by someone with the right, or by the person themselves
            if not (self.own(report) or
                    self.may(report["by"], "enter", report["for"])):
                return False
            return report["origin"] is None or bool(report["signer"])
        if report["origin"] is None:
            return True
        if not report["signer"]:
            return False
        if report["job"] is None:
            return True
        return self.root(self.jobs[report["job"]]["assignee"]) in {
            self.root(i) for i in report["signer"]}

    def clashes(self, ident):
        """Time entries for the same person, by another, over the same time."""
        one = self.reports[ident]
        if one["kind"] != "time" or self.subject(one) is None \
                or not self.allowed(one):
            return []
        replaced = {r["corrects"] for r in self.reports.values()
                    if r["corrects"] and self.allowed(r)}
        if ident in replaced:
            return []
        return [other for other, r in self.reports.items()
                if other != ident and other not in replaced
                and r["kind"] == "time" and self.allowed(r)
                and self.subject(r) == self.subject(one)
                and self.maker(r) != self.maker(one)
                and r["start"] < one["end"] and one["start"] < r["end"]]

    def stands(self, a, b):
        """Of two that clash: the chosen one, else the person's own."""
        chosen = self.chosen.get(frozenset((a, b)))
        if chosen:
            return chosen
        first, second = self.reports[a], self.reports[b]
        if self.own(first) != self.own(second):
            return a if self.own(first) else b
        return min(a, b)  # neither or both: one of them, the same every time

    # -- views ---------------------------------------------------------
    def effective(self, report):
        """Whether a report counts. Two entries for one time never both do."""
        ident = report["id"]
        return self.allowed(report) and all(
            self.stands(ident, other) == ident
            for other in self.clashes(ident))

    def set_aside(self, report):
        """Good in itself, but another entry stands for that time."""
        return self.allowed(report) and not self.effective(report)

    def may_replace(self, report):
        """Without review, only the station or whoever signed the original
        may replace it."""
        if not report["corrects"]:
            return True
        old = self.reports.get(report["corrects"])
        if not old or old["kind"] != report["kind"]:
            return False
        if report["origin"] is None:
            return True
        return bool(report["signer"] and old["signer"]) and \
            self.root(report["signer"][0]) == self.root(old["signer"][0])

    def hours(self, first, last, device=None):
        """Time in a period, by the day it began. Only what counts is
        totalled; what still waits for review is given apart."""
        counting = {i: r for i, r in self.reports.items() if self.effective(r)}
        replaced = {r["corrects"] for r in counting.values() if r["corrects"]}
        out = {"start": first, "end": last, "minutes": 0, "waiting": 0,
               "by_day": {}, "by_customer": {}, "by_person": {}}
        for ident, report in self.reports.items():
            if report["kind"] != "time" or ident in replaced \
                    or self.set_aside(report) \
                    or not first <= report["start"][:10] <= last:
                continue
            signer = report["signer"]
            if device is not None and not (
                    signer and self.root(signer[1]) == self.root(device)):
                continue
            spent = minutes(report["start"], report["end"])
            if ident not in counting:
                if report["review"] is None:
                    out["waiting"] += spent
                continue
            job = self.jobs.get(report["job"]) or {}
            out["minutes"] += spent
            for name, key in (
                    ("by_day", report["start"][:10]),
                    ("by_customer",
                     report["customer"] or job.get("customer") or ""),
                    ("by_person", signer[0] if signer
                     else job.get("assignee") or "")):
                out[name][key] = out[name].get(key, 0) + spent
        return out

    def job_view(self, job):
        reports = [r for r in self.reports.values() if r["job"] == job["id"]]
        counting = [r for r in reports if self.effective(r)]
        replaced = {r["corrects"] for r in counting if r["corrects"]}
        counting = [r for r in counting if r["id"] not in replaced]
        if any(r["kind"] == "done" for r in counting):
            status = "done"
        elif any(r["kind"] == "done" and r["review"] is None
                 for r in reports):
            status = "reported"
        elif job["ack_required"] and not job["acked"]:
            status = "awaiting-ack"
        else:
            status = "assigned"
        return {**job, "status": status,
                "minutes": sum(minutes(r["start"], r["end"])
                               for r in counting if r["kind"] == "time")}

    def report_view(self, report):
        out = {k: report[k] for k in ("id", "job", "kind", "text", "start",
                                      "end", "corrects", "review",
                                      "customer", "place", "project")}
        out["counts"] = self.effective(report)
        out["signed"] = bool(report["signer"])
        out["for"], out["by"] = report["for"], report["by"]
        out["set_aside"] = self.set_aside(report)
        out["clash"] = [o for o in self.clashes(report["id"])
                        if frozenset((report["id"], o)) not in self.chosen]
        return out
