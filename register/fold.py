"""What the log says each register holds. The CSV is only a copy of this."""
import fold as dispatch_fold  # provider/fold.py

from jobs.fold import Jobs

BRIDGE = "bridge/register-apply/1"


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
                or env.get("principal") != self.owner \
                or not isinstance(data, dict):
            return
        self.applications.append((str(data["register"]), str(data["join"]),
                                  list(data["changes"])))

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
                if not isinstance(change, dict):
                    continue
                if change.get("remove"):
                    rows.pop(change.get("id"), None)
                elif isinstance(change.get("set"), dict):
                    row = rows.setdefault(change.get("id"), {})
                    row.update(change["set"], source=join)
        return rows
