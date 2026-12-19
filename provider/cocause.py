"""Co-cause predicate grammar `cocause/1`: declared data, pure evaluation.

No I/O, no log, no kernel. A predicate is JSON composed from four forms
(role, all, any, n_of); `validate` names every problem by path,
`count` turns returns into per-role counts, `evaluate` returns None when
satisfied or a shortfall tree naming exactly what is missing.
See docs/bridges/cocause-grammar.md.
"""
import json
import re

GRAMMAR = "cocause/1"
FORMS = ("role", "all", "any", "n_of")
COUNTS_MODES = ("accepted", "returned")
LIMITS = {"depth": 4, "nodes": 32, "roles": 16, "agents_per_role": 16,
          "count": 16, "bytes": 4096}
ROLE_RE = re.compile(r"^[a-z][a-z0-9_-]{0,31}$")
TOP_FIELDS = {"grammar", "roles", "rule", "counts", "separate"}
IMPLICIT_ROLE = "result"


def implicit(lead):
    """The predicate of a dispatch that declared none."""
    return {"grammar": GRAMMAR, "roles": {IMPLICIT_ROLE: {"agents": [lead]}},
            "rule": {"role": IMPLICIT_ROLE}, "counts": "accepted"}


def _isint(v):
    return isinstance(v, int) and not isinstance(v, bool)


def validate(pred, owner=None, admitted=None):
    """List of {path, reason}; empty means well formed."""
    probs = []

    def bad(path, reason):
        probs.append({"path": path, "reason": reason})
    if not isinstance(pred, dict):
        return [{"path": "", "reason": "predicate must be an object"}]
    for extra in sorted(set(pred) - TOP_FIELDS):
        bad(extra, "undeclared field")
    if pred.get("grammar") != GRAMMAR:
        bad("grammar", f"must be {GRAMMAR!r}")
    if pred.get("counts", "accepted") not in COUNTS_MODES:
        bad("counts", f"must be one of {list(COUNTS_MODES)}")
    if not isinstance(pred.get("separate", False), bool):
        bad("separate", "must be true or false")
    roles = pred.get("roles")
    declared = {}
    if not isinstance(roles, dict) or not roles:
        bad("roles", "must be a non-empty object")
    else:
        if len(roles) > LIMITS["roles"]:
            bad("roles", f"more than {LIMITS['roles']} roles")
        for name, spec in roles.items():
            p = f"roles.{name}"
            if not isinstance(name, str) or not ROLE_RE.match(name):
                bad(p, "role name must match [a-z][a-z0-9_-]{0,31}")
                continue
            if not isinstance(spec, dict) or set(spec) != {"agents"}:
                bad(p, "must be exactly {agents: [...]}")
                continue
            agents = spec["agents"]
            if not isinstance(agents, list) or not agents or not all(
                    isinstance(a, str) and a for a in agents):
                bad(p + ".agents", "must be a non-empty list of names")
                continue
            if len(agents) > LIMITS["agents_per_role"]:
                bad(p + ".agents", "too many agents")
            if len(set(agents)) != len(agents):
                bad(p + ".agents", "duplicate agent")
            for a in agents:
                if owner is not None and a == owner:
                    bad(p + ".agents", f"the board owner {a!r} cannot "
                        "fill a role")
                elif admitted is not None and a not in admitted:
                    bad(p + ".agents", f"{a!r} is not an admitted member")
            declared[name] = set(agents)
        if pred.get("separate") is True:
            seen = {}
            for name, agents in declared.items():
                for a in agents:
                    if a in seen:
                        bad(f"roles.{name}.agents", f"{a!r} also fills "
                            f"role {seen[a]!r} (separate)")
                    seen.setdefault(a, name)
    used, nodes = set(), [0]

    def walk(e, path, depth):
        nodes[0] += 1
        if depth > LIMITS["depth"]:
            return bad(path, f"deeper than {LIMITS['depth']}")
        if nodes[0] > LIMITS["nodes"] + 1:
            return
        if not isinstance(e, dict) or not e:
            return bad(path, "expression must be a non-empty object")
        if "role" in e:
            if not set(e) <= {"role", "min"}:
                return bad(path, "a role leaf takes only role and min")
            r = e["role"]
            if not isinstance(r, str) or r not in declared:
                return bad(path + ".role", f"undeclared role {r!r}")
            used.add(r)
            if "min" in e and (not _isint(e["min"]) or not
                               1 <= e["min"] <= LIMITS["count"]):
                bad(path + ".min", f"must be an integer 1..{LIMITS['count']}")
            return
        if len(e) != 1:
            return bad(path, "exactly one form per expression")
        form = next(iter(e))
        if form not in FORMS:
            return bad(path, f"unknown form {form!r}")
        if form in ("all", "any"):
            kids = e[form]
            if not isinstance(kids, list) or not kids:
                return bad(f"{path}.{form}", "must be a non-empty list")
            for i, k in enumerate(kids):
                walk(k, f"{path}.{form}[{i}]", depth + 1)
        elif form == "n_of":
            spec = e["n_of"]
            if not isinstance(spec, dict) or set(spec) != {"n", "of"}:
                return bad(path + ".n_of", "must be exactly {n, of}")
            kids = spec["of"]
            if not isinstance(kids, list) or not kids:
                return bad(path + ".n_of.of", "must be a non-empty list")
            if not _isint(spec["n"]) or not 1 <= spec["n"] <= min(
                    len(kids), LIMITS["count"]):
                bad(path + ".n_of.n", "must be an integer from 1 to the "
                    "number of alternatives (max %d)" % LIMITS["count"])
            for i, k in enumerate(kids):
                walk(k, f"{path}.n_of.of[{i}]", depth + 1)
    if "rule" not in pred:
        bad("rule", "missing")
    else:
        walk(pred["rule"], "rule", 1)
    if nodes[0] > LIMITS["nodes"]:
        bad("rule", f"more than {LIMITS['nodes']} expression nodes")
    for r in sorted(set(declared) - used):
        bad(f"roles.{r}", "declared but never referenced by the rule")
    try:
        size = len(json.dumps(pred, sort_keys=True,
                              separators=(",", ":")).encode())
        if size > LIMITS["bytes"]:
            bad("", f"larger than {LIMITS['bytes']} bytes")
    except (TypeError, ValueError):
        bad("", "not JSON")
    return probs


def count(pred, returns):
    """returns: dicts in log order with role, agent, review in
    {"accept", "refuse", None}. Only (role, agent) pairs the predicate
    lists are considered; per pair the latest return alone counts."""
    roles = pred["roles"]
    latest = {}
    for r in returns:
        spec = roles.get(r.get("role"))
        if spec is not None and r.get("agent") in spec["agents"]:
            latest[(r["role"], r["agent"])] = r
    counts, awaiting = {}, {}
    needs_accept = pred.get("counts", "accepted") == "accepted"
    for (role, _), r in latest.items():
        if not needs_accept or r.get("review") == "accept":
            counts[role] = counts.get(role, 0) + 1
        elif r.get("review") is None:
            awaiting[role] = awaiting.get(role, 0) + 1
    return counts, awaiting


def evaluate(expr, counts, awaiting=None):
    """None when satisfied, else the shortfall tree."""
    awaiting = awaiting or {}
    if "role" in expr:
        have, need = counts.get(expr["role"], 0), expr.get("min", 1)
        if have >= need:
            return None
        return {"role": expr["role"], "have": have, "need": need,
                "awaiting": awaiting.get(expr["role"], 0)}
    if "all" in expr:
        out = [s for s in (evaluate(e, counts, awaiting)
                           for e in expr["all"]) if s is not None]
        return {"all": out} if out else None
    if "any" in expr:
        subs = [evaluate(e, counts, awaiting) for e in expr["any"]]
        return None if any(s is None for s in subs) else {"any": subs}
    spec = expr["n_of"]
    subs = [evaluate(e, counts, awaiting) for e in spec["of"]]
    met = sum(1 for s in subs if s is None)
    if met >= spec["n"]:
        return None
    return {"n_of": {"need": spec["n"], "met": met,
                     "unmet": [s for s in subs if s is not None]}}


def satisfy(pred, returns):
    counts, awaiting = count(pred, returns)
    return evaluate(pred["rule"], counts, awaiting)


def render(sf):
    """One line naming the shortfall."""
    if sf is None:
        return "satisfied"
    if "role" in sf:
        extra = f", {sf['awaiting']} awaiting review" if sf["awaiting"] else ""
        return f"role {sf['role']} has {sf['have']} of {sf['need']}{extra}"
    if "all" in sf:
        return "all-of missing: " + "; ".join(render(s) for s in sf["all"])
    if "any" in sf:
        return "any-of none met: " + "; ".join(render(s) for s in sf["any"])
    n = sf["n_of"]
    return (f"{n['need']}-of needs {n['need']}, has {n['met']}; unmet: "
            + "; ".join(render(s) for s in n["unmet"]))
