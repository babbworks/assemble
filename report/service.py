"""Report service: the owner's private account of a period.

It is never a publication: it is written only to ASSEMBLE_REPORT_DIR. The log
records the period and the fingerprint of the text before the file is written.
"""
import os
import pathlib
import re
import tempfile
from datetime import date

from core.service import Service
from core.submit import tagged_digest
from jobs.fold import Jobs, minutes

BOARD_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}")
FIELDS = {"make": ({"start", "end"}, set())}
ROUTES = {f"/api/report/{action}": action for action in FIELDS}


def span(total):
    return f"{total // 60} h {total % 60} min"


def one_line(text):
    return " ".join(str(text).split())


def render(state, start, end):
    def name(ident):
        return one_line(state.things[state.root(ident)]["name"]) \
            if ident in state.things else ""

    def about(report):
        job = state.jobs.get(report["job"], {})
        return (report["customer"] or job.get("customer"),
                report["place"] or job.get("place"))

    def line(report):
        where = ", ".join(n for n in map(name, about(report)) if n)
        return (f"- {report['start'][:10]} {report['start'][11:]}-"
                f"{report['end'][11:]} {where + ': ' if where else ''}"
                f"{one_line(report['text'])}")

    timed = sorted((r for r in state.reports.values() if r["kind"] == "time"
                    and start <= r["start"][:10] <= end),
                   key=lambda r: r["start"])
    counting = [r for r in state.reports.values() if state.effective(r)]
    replaced = {r["corrects"] for r in counting if r["corrects"]}
    counted = [r for r in timed
               if state.effective(r) and r["id"] not in replaced]
    totals = {}
    for report in counted:
        who = name(about(report)[0]) or "No customer"
        totals[who] = totals.get(who, 0) + minutes(report["start"],
                                                   report["end"])
    out = [f"# {start}" + (f" to {end}" if end != start else ""), "",
           f"Total: {span(sum(totals.values()))}", ""]
    out += [f"- {who}: {span(totals[who])}" for who in sorted(totals)]
    out += ["", "## Time", *map(line, counted), "", "## Waiting for review",
            *(line(r) for r in timed if r["review"] is None
              and not state.effective(r)), "", "## Jobs due"]
    for job in sorted(state.jobs.values(), key=lambda j: j["due"]):
        if start <= job["due"] <= end:
            out.append(f"- {job['due']} {one_line(job['instruction'])} "
                       f"({name(job['customer'])}): "
                       f"{state.job_view(job)['status']}")
    return "\n".join(out) + "\n"


def write_private(path, text):
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    handle, temporary = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as out:
            out.write(text)
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


class Report(Service):
    name, act_kind, actions, fields, state = \
        "report", "report", ("make",), FIELDS, Jobs

    def plan(self, op, action, state, body):
        try:
            start, end = body["start"], body["end"]
            if len(start) != 10 or len(end) != 10 or \
                    date.fromisoformat(start) > date.fromisoformat(end):
                raise ValueError
        except (TypeError, ValueError):
            self.refuse(op, "period", "start and end are YYYY-MM-DD, in order")
        if not os.environ.get("ASSEMBLE_REPORT_DIR") \
                or not BOARD_RE.fullmatch(str(body["board"])):
            self.refuse(op, "no-directory", "ASSEMBLE_REPORT_DIR must be set "
                        "and the board name usable as a folder")
        self.text = render(state, start, end)
        data = {"start": start, "end": end,
                "digest": tagged_digest(self.text.encode())}
        return "reported", [], data, lambda: None

    def result(self, action, state, body, main, data):
        path = pathlib.Path(os.environ["ASSEMBLE_REPORT_DIR"]) \
            / body["board"] / f"{data['start']}_{data['end']}.md"
        try:
            write_private(path, self.text)
        except OSError as exc:
            return {"status": "partial", "reason": f"file: {exc}",
                    "text": self.text}
        return {"file": str(path), "text": self.text}


def route(path, body, call):
    return Report(call).route(ROUTES[path], body)
