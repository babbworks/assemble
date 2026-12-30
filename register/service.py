"""Register service: what waits for review, and joined changes into CSV."""
import csv
import os
import pathlib
import re
import tempfile

from core.outcomes import refused
from core.service import Service
from core.submit import canonical, tagged_digest
from register.fold import NAME_RE, Registers, valid_changes

BOARD_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
NUMBER_RE = re.compile(r"^-?\d+(\.\d+)?$")
FIELDS = {
    "apply": ({"register", "join", "changes"}, set()),
    "export": ({"register"}, set()),
    "rows": ({"register"}, set()),
    "digest": (set(), set()),
}
ROUTES = {f"/api/register/{action}": action for action in FIELDS}


def cell(value):
    """Spreadsheets run cells that start like a formula; keep them text.
    Some locales split on `;`, `,` or `|`, and quotes or spaces after such a
    split are dropped, so the same holds behind any of those."""
    if NUMBER_RE.fullmatch(value):
        return value
    value = re.sub(r"""([;,|"][\s"']*)(?=[=+\-@])""", r"\1'", value)
    if value.lstrip(""" \"'""")[:1] in ("=", "+", "-", "@") \
            and value[:1] != "'":
        return "'" + value
    return value


def write_csv(path, rows):
    """Replace the file whole, readable by its owner only."""
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    columns = sorted({k for row in rows.values() for k in row} - {"source"})
    handle, temporary = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
    try:
        with os.fdopen(handle, "w", newline="", encoding="utf-8") as out:
            writer = csv.writer(out, quoting=csv.QUOTE_ALL)
            writer.writerow(["id", *map(cell, columns), "source"])
            for ident in sorted(rows):
                row = rows[ident]
                writer.writerow([cell(ident)]
                                + [cell(row.get(c, "")) for c in columns]
                                + [row["source"]])
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


class Register(Service):
    name, act_kind, fields, state = "register", "register", FIELDS, Registers
    actions = ("apply", "export")

    def register_name(self, op, body):
        if not isinstance(body["register"], str) \
                or not NAME_RE.fullmatch(body["register"]) \
                or not BOARD_RE.fullmatch(str(body["board"])):
            self.refuse(op, "name", "a register name is a-z, digits and _")
        return body["register"]

    def changes(self, op, changes):
        if not valid_changes(changes):
            self.refuse(op, "changes", "each change is an id with `set` "
                        "(column: one line of text) or `remove`: true")
        return changes

    def plan(self, op, action, state, body):
        name = self.register_name(op, body)
        data = {"register": name, "join": body["join"],
                "changes": self.changes(op, body["changes"])}

        def check():
            if body["join"] not in state.joined:
                self.refuse(op, "not-joined", "changes come from a join")
            if any(j == body["join"] for _n, j, _c in state.applied(name)):
                self.refuse(op, "already-applied",
                            "that join is already in this register")
        return "applied", [body["join"]], data, check

    def export(self, state, board, name):
        root = os.environ.get("ASSEMBLE_REGISTER_DIR")
        if not root:
            return None
        path = pathlib.Path(root) / board / f"{name}.csv"
        write_csv(path, state.rows(name))
        return str(path)

    def run(self, action, body):
        op = f"register.{action}"
        if action == "apply":
            made = self.write(op, action, body)
            if made["status"] != "accepted":
                return made
            try:
                state = self.load(op, body)
                made["file"] = self.export(state, body["board"],
                                           body["register"])
            except OSError as exc:
                # recorded; `export` rebuilds the file
                made.update(status="partial", reason=f"file: {exc}")
            return made
        if action == "export":
            state = self.load(op, body)
            self.authorize(op, action, state, body)
            path = self.export(state, body["board"],
                               self.register_name(op, body))
            if path is None:
                return refused(op, "service", "ASSEMBLE_REGISTER_DIR is not "
                               "set", rule="register.no-directory")
            return {"status": "accepted", "operation": op, "file": path}
        return super().run(action, body)

    def read(self, op, action, state, body):
        if action == "rows":
            name = self.register_name(op, body)
            return {"status": "read", "operation": op,
                    "rows": state.rows(name)}
        work = state.work
        reviewed = {r["return"] for r in work.reviews.values()}
        returns = [r for r in work.returns.values()
                   if r["dispatch"] not in work.joins
                   and work.latest_counting(r["dispatch"], r["digest"])
                   == r["digest"]]
        applied = {join for _n, join, _c in state.applied()}
        waiting = {
            "unreviewed_returns": [r["digest"] for r in returns
                                   if r["digest"] not in reviewed],
            "accepted_not_joined": [
                r["digest"] for r in returns if r["digest"] in reviewed
                and work.latest_review(r["digest"])["verdict"] == "accept"],
            "joins_not_applied": [j["digest"] for j in work.joins.values()
                                  if j["digest"] not in applied],
            "reports_waiting": [
                r["id"] for r in state.reports.values()
                if r["review"] is None and not state.effective(r)],
        }
        return {"status": "read", "operation": op, **waiting,
                "digest": tagged_digest(canonical(waiting))}


def route(path, body, call):
    return Register(call).route(ROUTES[path], body)
