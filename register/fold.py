"""What the log says each register holds. The CSV is only a copy of this."""
import re

import fold as dispatch_fold  # provider/fold.py

from jobs.fold import Jobs

BRIDGE = "bridge/register-apply/1"
NAME_RE = re.compile(r"[a-z][a-z0-9_]{0,31}")  # use with fullmatch
MAX_CHANGES = 100
MAX_VALUE_BYTES = 800


def _text(value, limit):
    return isinstance(value, str) and len(value.encode()) <= limit \
        and value.isprintable()


def _change(change):
    if not isinstance(change, dict) or not change.get("id") \
            or not _text(change["id"], 100):
        return False
    if set(change) == {"id", "remove"}:
        return change["remove"] is True
    values = change.get("set")
    return set(change) == {"id", "set"} and isinstance(values, dict) \
        and bool(values) and all(
            NAME_RE.fullmatch(k) and k not in ("id", "source")
            and _text(v, MAX_VALUE_BYTES) for k, v in values.items())


def valid_changes(changes):
    """One rule for what a request may write and what a log entry counts."""
    return isinstance(changes, list) and 0 < len(changes) <= MAX_CHANGES \
        and all(_change(c) for c in changes)


class Registers(Jobs):
    def __init__(self, records):
        self.applications = []  # (register, join digest, changes) in order
        super().__init__(records)
        self.work = dispatch_fold.Board(records)
        self.joined = {j["digest"] for j in self.work.joins.values()}

    def _fold(self, rec):
        super()._fold(rec)
        env, act = rec["env"], rec["act"]
        data = (act.get("data") or {}).get("register")
        if (env.get("bridge") or {}).get("id") != BRIDGE \
                or act.get("kind") != "act" \
                or env.get("principal") != self.owner \
                or not isinstance(data, dict):
            return
        name, join = data.get("register"), data.get("join")
        if isinstance(name, str) and NAME_RE.fullmatch(name) \
                and isinstance(join, str) \
                and valid_changes(data.get("changes")):
            self.applications.append((name, join, data["changes"]))

    def applied(self, register=None):
        """Applications that cite a join this board really holds, once."""
        seen = set()
        for name, join, changes in self.applications:
            if join in self.joined and (name, join) not in seen \
                    and register in (None, name):
                seen.add((name, join))
                yield name, join, changes

    def rows(self, register):
        rows = {}
        for _name, join, changes in self.applied(register):
            for change in changes:
                if change.get("remove"):
                    rows.pop(change["id"], None)
                else:
                    row = rows.setdefault(change["id"], {})
                    row.update(change["set"], source=join)
        return rows
