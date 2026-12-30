"""What the log says exists. Nothing here is stored."""
from core.ids import origin_id
from core.journal import genesis, typed

BRIDGE = "bridge/records-{}/1"
ACTIONS = ("create", "rename", "alias", "same", "unsame")
BRIDGES = {BRIDGE.format(a): a for a in ACTIONS}


class Things:
    def __init__(self, records):
        self.records = records
        self.owner, self.members, self.kinds = genesis(records)
        self.things = {}  # id -> {kind, name, aliases, created (act digest)}
        self.links = {}  # "same as" act digest -> (from id, into id)
        for rec in records:
            self._apply(rec)

    def _apply(self, rec):
        env, act = rec["env"], rec["act"]
        action = BRIDGES.get((env.get("bridge") or {}).get("id"))
        data = (act.get("data") or {}).get("record")
        if action is None or act.get("kind") != "act" or \
                not isinstance(data, dict) or \
                env.get("principal") != self.owner:
            return
        value = ((act.get("roles") or {}).get("m") or {}).get("value")
        if action == "create":
            try:
                ident = origin_id(data["origin"]) if data.get("origin") \
                    else rec["digest"]
            except ValueError:
                return
            self.things.setdefault(ident, {
                "kind": data.get("kind"), "name": value, "aliases": [],
                "created": rec["digest"]})
        elif action in ("rename", "alias"):
            thing = self.things.get(data.get("thing"))
            if thing is None:
                return
            if action == "rename":
                thing["name"] = value
            elif value not in thing["aliases"]:
                thing["aliases"].append(value)
        elif action == "same":
            a, b = data.get("thing"), data.get("into")
            if a in self.things and b in self.things \
                    and self.root(a) != self.root(b):
                self.links[rec["digest"]] = (self.root(a), self.root(b))
        else:
            cited = [typed(c) for c in act.get("cites") or []]
            if cited:
                self.links.pop(cited[0], None)

    def root(self, ident):
        """The id used from now on for this one."""
        parent = dict(self.links.values())
        seen = set()
        while ident in parent and ident not in seen:
            seen.add(ident)
            ident = parent[ident]
        return ident

    def view(self, ident):
        ident = self.root(ident)
        thing = self.things[ident]
        merged = sorted(i for i in self.things
                        if i != ident and self.root(i) == ident)
        aliases = list(thing["aliases"])
        for other in merged:
            for name in [self.things[other]["name"],
                         *self.things[other]["aliases"]]:
                if name != thing["name"] and name not in aliases:
                    aliases.append(name)
        return {"id": ident, "kind": thing["kind"], "name": thing["name"],
                "aliases": aliases, "merged": merged}

    def views(self, kind=None):
        items = [self.view(i) for i in self.things if self.root(i) == i]
        return [t for t in items if kind in (None, t["kind"])]
