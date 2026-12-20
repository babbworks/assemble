"""Genero routing service (outside kernel).

Qualification rules (2026-12-19):
- Sensitivity is verified before routing. When the log can fold the
  source classification (WriterLog.sensitivity_of: lowering counts
  only from an authorized, identity-verified assertor; raising counts
  from anyone; missing/unverified-only = private), that fold is
  authoritative and a caller-supplied sensitivity can only raise it,
  never lower it. Private/missing/unverified-lowering therefore never
  reaches an external lane, and refusal happens before any adapter
  contact. The bare MemoryLog seam has no source record to verify
  against, so there the body value stands alone and is labelled
  synthetic in the receipt (sensitivity_source); MemoryLog.seed /
  assert_sensitivity can register a classification to exercise the
  same fold synthetically.
- Join enforces a declared co-cause completeness predicate, as data:
  {"mode": "all"|"any"|"n-of-m"|"roles", "n": int, "m": int,
   "expect": [name | {"name"/"role"/"lane"/"principal"/"id": ...}]}
  declared on the route body or the matched routing rule (body wins)
  and bound into the route act. Variations compose by declaring
  different data, never by adding code per case. An early join refuses
  naming the missing co-causes and is not idempotency-stored, so the
  same request_key may retry once returns arrive. The first
  satisfying join is the producer; a benign late duplicate return, or
  a repeat join after joining, is stable: no new join act, the
  original join digest stands, state stays joined. With no declared
  predicate the default is any one return.
- Idempotency folds from the log as well as memory, so the one-shot
  provider process (provider.py) cannot double-dispatch or
  double-append on a same-key retry.
"""
import hashlib
import json

# Transport/authorization fields for one call, never permanent-log
# content: a signed viewer_envelope, an identity claim, or a plan
# preview flag must not be spread into a stored act.
_TRANSPORT_ONLY = ("viewer_envelope", "identity", "plan")


def _strip_transport(body):
    return {k: v for k, v in body.items() if k not in _TRANSPORT_ONLY}


LANES = {"claude": {"external": False}, "codex": {"external": False},
         "muse": {"external": False}, "human": {"external": False},
         "github": {"external": True}}
SENSITIVITY_LEVELS = {"public": 0, "internal": 1, "private": 2}
COMPLETENESS_MODES = ("all", "any", "n-of-m", "roles")


def fp(b):
    return hashlib.sha256(json.dumps(b, sort_keys=True).encode()).hexdigest()


def more_private(a, b):
    """More private of two sensitivities; unknown/missing = private."""
    if a not in SENSITIVITY_LEVELS:
        return "private"
    if b is None:
        return a
    if b not in SENSITIVITY_LEVELS:
        return "private"
    return a if SENSITIVITY_LEVELS[a] >= SENSITIVITY_LEVELS[b] else b


def _expect_label(entry):
    return (entry.get("name") or entry.get("role") or entry.get("principal")
            or entry.get("lane") or entry.get("id"))


def validate_completeness(pred):
    """Return (normalized_predicate, error). Normalized form is bound
    into the route act, so join evaluates declared data, not whatever
    a later caller claims the predicate was."""
    if pred is None:
        return {"mode": "any", "expect": []}, None
    if not isinstance(pred, dict):
        return None, "completeness must be an object"
    mode = pred.get("mode")
    if mode not in COMPLETENESS_MODES:
        return None, f"completeness mode must be one of {COMPLETENESS_MODES}"
    expect = pred.get("expect") or []
    if not isinstance(expect, list):
        return None, "completeness expect must be a list"
    norm, names = [], set()
    for entry in expect:
        if isinstance(entry, str) and entry:
            entry = {"name": entry}
        if not isinstance(entry, dict) or not entry:
            return None, "completeness expect entries must be names or objects"
        if set(entry) - {"name", "role", "lane", "principal", "id"}:
            return None, f"completeness expect keys not declared: {sorted(entry)}"
        if not all(isinstance(v, str) and v for v in entry.values()):
            return None, "completeness expect values must be non-empty strings"
        label = _expect_label(entry)
        if label in names:
            return None, f"completeness expect duplicates {label!r}"
        names.add(label)
        norm.append(entry)
    out = {"mode": mode, "expect": norm}
    if mode in ("all", "roles") and not norm:
        return None, f"completeness mode {mode} needs a non-empty expect list"
    if mode == "n-of-m":
        n, m = pred.get("n"), pred.get("m", len(norm) or None)
        if not isinstance(n, int) or isinstance(n, bool) or n < 1:
            return None, "completeness n-of-m needs integer n >= 1"
        if not isinstance(m, int) or isinstance(m, bool) or m < n:
            return None, "completeness n-of-m needs integer m >= n"
        if norm and len(norm) != m:
            return None, "completeness n-of-m expect list length must equal m"
        out.update(n=n, m=m)
    return out, None


def _matches(entry, ret):
    ids = {ret.get(k) for k in ("role", "co_cause", "lane", "principal",
                                "id", "return_id")}
    ids.discard(None)
    for key, value in entry.items():
        if key == "name":
            if value not in ids:
                return False
        elif key == "role":
            # A lane principal answering in its own name counts as that
            # role when no explicit role was declared on the return.
            if ret.get("role", ret.get("co_cause", ret.get("principal"))) != value:
                return False
        elif key == "id":
            if ret.get("id", ret.get("return_id")) != value:
                return False
        elif ret.get(key) != value:
            return False
    return True


def evaluate_completeness(pred, returns):
    """(satisfied, present, missing, matched_digests). Each return act
    satisfies at most one expect entry, so one co-cause cannot be
    counted twice toward all / n-of-m / roles."""
    pred, err = validate_completeness(pred)
    if err:
        return False, [], [f"invalid predicate: {err}"], []
    expect, used, present, missing, matched = pred["expect"], set(), [], [], []
    for entry in expect:
        hit = next((i for i, r in enumerate(returns)
                    if i not in used and _matches(entry, r)), None)
        if hit is None:
            missing.append(_expect_label(entry))
        else:
            used.add(hit)
            present.append(_expect_label(entry))
            if returns[hit].get("act_digest"):
                matched.append(returns[hit]["act_digest"])
    mode = pred["mode"]
    if not expect:
        need = pred.get("n", 1)
        satisfied = len(returns) >= need
        present = [r.get("role") or r.get("principal") or "return"
                   for r in returns]
        missing = [] if satisfied else [f"return ({len(returns)}/{need})"]
        matched = [r["act_digest"] for r in returns if r.get("act_digest")]
        return satisfied, present, missing, matched
    if mode == "any":
        return bool(present), present, ([] if present else missing), matched
    if mode == "n-of-m":
        satisfied = len(present) >= pred["n"]
        return satisfied, present, ([] if satisfied else missing), matched
    return not missing, present, missing, matched  # all / roles


class MemoryLog:
    """Synthetic labelled log seam. Bare seed() = no classification
    record (body sensitivity stands alone, labelled synthetic);
    seed(sensitivity=..., verified=..., assertor=..., authorized=...)
    or assert_sensitivity() registers assertions folded by the same
    rule as WriterLog: lowering only authorized + verified, raising
    from anyone, missing = private."""

    def __init__(self):
        self._acts = []
        self._seed = set()
        self._class = {}

    def seed(self, d, sensitivity=None, verified=False, assertor=None,
             authorized=()):
        self._seed.add(d)
        if sensitivity is not None:
            self._class[d] = {"author": assertor,
                              "authorized": set(authorized),
                              "assertions": [(sensitivity, assertor, verified)]}

    def assert_sensitivity(self, d, value, assertor, verified=False,
                           authorized=()):
        self._seed.add(d)
        rec = self._class.setdefault(
            d, {"author": None, "authorized": set(), "assertions": []})
        rec["authorized"] |= set(authorized)
        rec["assertions"].append((value, assertor, verified))

    def sensitivity_of(self, d, authorized_assertors=None):
        rec = self._class.get(d)
        if rec is None:
            return None  # no classification record: synthetic seam
        authorized = ({rec["author"]} | rec["authorized"]
                      | set(authorized_assertors or ()))
        authorized.discard(None)
        level = SENSITIVITY_LEVELS["private"]
        for value, assertor, verified in rec["assertions"]:
            if value not in SENSITIVITY_LEVELS:
                continue
            new = SENSITIVITY_LEVELS[value]
            if new >= level or (verified and assertor in authorized):
                level = new
        return next(k for k, v in SENSITIVITY_LEVELS.items() if v == level)

    def has(self, d):
        return d in self._seed or any(a[0] == d for a in self._acts)

    def append(self, act):
        d = "sha256:" + hashlib.sha256(
            json.dumps(act, sort_keys=True).encode()).hexdigest()
        self._acts.append((d, act))
        return d

    def acts(self):
        return list(self._acts)


class FakeGitHubAdapter:
    """Dry-run GitHub: in-memory issues, no network."""

    def __init__(self):
        self.issues = {}
        self.n = 0

    def dispatch(self, route, material=b""):
        self.n += 1
        eid = f"issue-{self.n}"
        self.issues[eid] = {"title": route.get("title") or route["source_digest"],
                            "state": "open", "request_key": route["request_key"]}
        return {"external_id": eid, "url": f"fake://github/{eid}"}

    def lookup(self, request_key):
        for eid, v in self.issues.items():
            if v["request_key"] == request_key:
                return {"external_id": eid, "state": v["state"]}
        return None


class RecordedGitHubAdapter:
    """GitHub qualification dry-run: replays recorded API response
    shapes, validates them, no network, no real writes."""

    def __init__(self, recorded_create=None, recorded_lookup=None):
        self.recorded_create = recorded_create or {
            "id": 123456, "number": 7,
            "html_url": "https://github.com/babbworks/stream/issues/7",
            "state": "open", "title": "routed"}
        self.recorded_lookup = recorded_lookup
        self.calls = []

    def _validate(self, r):
        if (not isinstance(r, dict) or not isinstance(r.get("id"), int)
                or not isinstance(r.get("number"), int)
                or not str(r.get("html_url", "")).startswith("https://github.com/")
                or r.get("state") not in ("open", "closed")):
            raise ValueError("recorded github response shape invalid")
        return r

    def dispatch(self, route, material=b""):
        self.calls.append(("create_issue_dry_run", route.get("request_key")))
        r = self._validate(self.recorded_create)
        return {"external_id": f"issue-{r['number']}", "url": r["html_url"],
                "external_state": r["state"], "dry_run": True}

    def lookup(self, request_key):
        self.calls.append(("lookup_dry_run", request_key))
        if not self.recorded_lookup:
            return None
        r = self._validate(self.recorded_lookup)
        return {"external_id": f"issue-{r['number']}", "state": r["state"],
                "url": r["html_url"]}


class Genero:
    def __init__(self, log, rules, adapters=None, authorized_assertors=None):
        self.log = log
        self.rules = rules
        self.adapters = adapters or {}
        self.seen = {}
        self.authorized_assertors = authorized_assertors

    def _receipt(self, body, status, **kw):
        return {"op": body.get("op", "genero.route"), "status": status,
                "request_key": body.get("request_key"), **kw}

    def _conflict(self, body):
        return self._receipt(body, "refused", rule="idempotency-conflict",
                             layer="service")

    def _idem(self, body):
        k = (body.get("principal"), body.get("request_key"))
        if k in self.seen:
            old_f, old_r = self.seen[k]
            return old_r if old_f == fp(body) else self._conflict(body)
        return self._idem_log(body)

    def _idem_log(self, body):
        """Same-key act already in the log (e.g. an earlier one-shot
        provider process): replay its receipt, never re-append or
        re-dispatch. Changed payload under the same key conflicts.
        Sensitivity/completeness compare in bound form: the stored act
        carries effective (possibly raised) sensitivity and the
        normalized predicate."""
        if not body.get("request_key"):
            return None
        for digest, act in self.log.acts():
            if (act.get("op") != body.get("op")
                    or act.get("principal") != body.get("principal")
                    or act.get("request_key") != body.get("request_key")):
                continue
            for key, value in body.items():
                if key in ("op", "principal", "request_key"):
                    continue
                if key == "sensitivity":
                    if more_private(act.get("sensitivity"), value) != \
                            act.get("sensitivity"):
                        return self._conflict(body)
                    continue
                if key == "completeness":
                    norm, err = validate_completeness(value)
                    if err or act.get("completeness") != norm:
                        return self._conflict(body)
                    continue
                if act.get(key) != value:
                    return self._conflict(body)
            receipt = self._receipt(body, "accepted", act_digest=digest,
                                    position=act.get("position"),
                                    duplicate=True)
            for key in ("lane", "rule_id", "external_id", "url", "dry_run",
                        "sensitivity"):
                if act.get(key) is not None:
                    receipt[key] = act[key]
            return receipt
        return None

    def _store(self, body, r):
        self.seen[(body.get("principal"), body.get("request_key"))] = (fp(body), r)
        return r


    def _append(self, act):
        """Append, treating a Writer exact-duplicate refusal as a
        benign duplicate: the identical act is already in the log
        (e.g. a late duplicate return under a fresh request_key), so
        return its digest instead of failing. Returns (digest, dup)."""
        try:
            return self.log.append(act), False
        except Exception as e:
            rec = getattr(e, "receipt", None) or {}
            if "exact duplicate" not in str(rec.get("reason") or e):
                raise
            for digest, old in self.log.acts():
                if (old.get("op") == act.get("op")
                        and old.get("principal") == act.get("principal")
                        and old.get("route_digest") == act.get("route_digest")
                        and old.get("source_digest") == act.get("source_digest")):
                    return digest, True
            raise

    def _effective_sensitivity(self, body):
        """(effective, source). Log fold authoritative when present;
        caller value may only raise. No fold = synthetic seam."""
        fold = None
        if hasattr(self.log, "sensitivity_of"):
            try:
                fold = self.log.sensitivity_of(
                    body.get("source_digest", ""),
                    authorized_assertors=self.authorized_assertors)
            except TypeError:
                fold = self.log.sensitivity_of(body.get("source_digest", ""))
        if fold is not None:
            return more_private(fold, body.get("sensitivity")), "log-fold"
        sens = body.get("sensitivity") or "private"
        if sens not in SENSITIVITY_LEVELS:
            sens = "private"
        return sens, "synthetic-body"

    def route(self, body):
        body = {**body, "op": "genero.route"}
        hit = self._idem(body)
        if hit:
            return hit
        lane = body.get("lane")
        if lane not in LANES:
            return self._store(body, self._receipt(
                body, "refused", rule="undeclared-lane", layer="service"))
        if not self.log.has(body.get("source_digest", "")):
            return self._store(body, self._receipt(
                body, "refused", rule="ghost-source", layer="service"))
        sens, sens_source = self._effective_sensitivity(body)
        if LANES[lane]["external"] and sens != "public":
            return self._store(body, self._receipt(
                body, "refused", rule="sensitivity", layer="service",
                sensitivity=sens, sensitivity_source=sens_source, lane=lane))
        rule = None
        for r in self.rules:
            m = r.get("match", {})
            if m.get("lane") and m["lane"] != lane:
                continue
            if m.get("topic") and m["topic"] != body.get("topic"):
                continue
            if m.get("sensitivity") and m["sensitivity"] != sens:
                continue  # verified sensitivity, never claimed
            if r.get("lane") == lane:
                rule = r
                break
        if rule is None:
            return self._store(body, self._receipt(
                body, "refused", rule="no-routing-rule", layer="service",
                tried=[r["id"] for r in self.rules]))
        completeness, err = validate_completeness(
            body.get("completeness", rule.get("completeness")))
        if err:
            return self._store(body, self._receipt(
                body, "refused", rule="completeness-invalid", layer="service",
                reason=err))
        ext = {}
        adapter = self.adapters.get(lane)
        if adapter:
            try:
                ext = adapter.dispatch({**body, "sensitivity": sens})
            except Exception as e:
                return self._store(body, self._receipt(
                    body, "unknown", rule="adapter-failure", layer="service",
                    reason=str(e), lane=lane))
        act = {**_strip_transport(body), "rule_id": rule["id"],
               "rule_version": rule.get("version", 1),
               "sensitivity": sens, "completeness": completeness, **ext}
        try:
            digest, _dup = self._append(act)
        except Exception as e:
            rec = getattr(e, "receipt", None)
            if rec:
                return self._store(body, self._receipt(
                    body, "refused", rule="writer", layer="writer",
                    code=rec.get("code"), reason=rec.get("reason")))
            raise
        pos = getattr(self.log, "last_receipt", None) or {}
        facets = {}
        if hasattr(self.log, "append_facets"):
            facets = self.log.append_facets(
                digest, {"topic": body.get("topic") or "genero",
                         "service": "genero", "sensitivity": sens},
                body.get("principal"), body["request_key"])
        return self._store(body, self._receipt(
            body, "accepted", lane=lane, rule_id=rule["id"],
            act_digest=digest, position=pos.get("position"), facets=facets,
            sensitivity=sens, sensitivity_source=sens_source,
            completeness=completeness, **ext))

    def _cite(self, body, op, route_key="route_digest"):
        body = {**body, "op": op}
        hit = self._idem(body)
        if hit:
            return hit
        if not self.log.has(body.get(route_key, "")):
            return self._store(body, self._receipt(
                body, "refused", rule="ghost-route", layer="service"))
        digest, dup = self._append(_strip_transport(body))
        pos = getattr(self.log, "last_receipt", None) or {}
        return self._store(body, self._receipt(
            body, "accepted", act_digest=digest, duplicate=dup,
            position=pos.get("position")))

    def accept(self, body):
        """Lane acceptance: reported NOTE kind acceptance citing route,
        principal must be the routed lane (human lane: operator).
        Trap ACCEPT c6 is a book act, not consent."""
        body = {**body, "op": "genero.accept"}
        hit = self._idem(body)
        if hit:
            return hit
        routes = {r["act_digest"]: r for r in self.list_routes()}
        route = routes.get(body.get("route_digest", ""))
        if not route:
            return self._store(body, self._receipt(
                body, "refused", rule="ghost-route", layer="service"))
        lane, principal = route.get("lane"), body.get("principal")
        if principal != lane and not (lane == "human" and principal):
            return self._store(body, self._receipt(
                body, "refused", rule="wrong-lane-acceptance",
                layer="service", lane=lane))
        if route.get("state") not in ("routed",):
            return self._store(body, self._receipt(
                body, "refused", rule="route-not-awaiting-acceptance",
                layer="service", state=route.get("state")))
        digest, dup = self._append(_strip_transport(body))
        pos = getattr(self.log, "last_receipt", None) or {}
        return self._store(body, self._receipt(
            body, "accepted", lane=lane, act_digest=digest, duplicate=dup,
            position=pos.get("position")))

    def github_event(self, body):
        return self._cite(body, "genero.github_event")

    def submit_return(self, body):
        receipt = self._cite(body, "genero.return")
        if receipt["status"] == "accepted":
            route = next((r for r in self.list_routes()
                          if r["act_digest"] == body.get("route_digest")), None)
            if route and route["state"] == "joined":
                receipt = {**receipt, "already_joined": True,
                           "join_digest": route.get("join_digest")}
        return receipt

    def review(self, body):
        return self._cite({**body, "verdict": body.get("verdict", "accept")},
                          "genero.review")

    def join(self, body):
        """Join only when the route's declared completeness predicate
        is satisfied by distinct co-cause returns. Early join refuses
        naming missing co-causes, retryable under the same
        request_key. Repeat join after joining is a benign duplicate
        returning the producer join digest, appending nothing."""
        body = {**body, "op": "genero.join"}
        hit = self._idem(body)
        if hit:
            return hit
        routes = {r["act_digest"]: r for r in self.list_routes()}
        route = routes.get(body.get("route_digest", ""))
        if not route:
            return self._store(body, self._receipt(
                body, "refused", rule="ghost-route", layer="service"))
        if route.get("join_digest"):
            return self._store(body, self._receipt(
                body, "accepted", act_digest=route["join_digest"],
                duplicate=True, already_joined=True,
                completeness=route.get("completeness")))
        pred = route.get("completeness")
        satisfied, present, missing, matched = evaluate_completeness(
            pred, route.get("returns", []))
        if not satisfied:
            return self._receipt(  # not stored: retryable
                body, "refused", rule="join-incomplete", layer="service",
                completeness=validate_completeness(pred)[0] or pred,
                present=present, missing=missing)
        act = {**_strip_transport(body), "completeness": validate_completeness(pred)[0],
               "present": present, "return_digests": matched,
               "producer": True}
        digest, dup = self._append(act)
        pos = getattr(self.log, "last_receipt", None) or {}
        return self._store(body, self._receipt(
            body, "accepted", act_digest=digest,
            position=pos.get("position"), present=present,
            return_digests=matched))

    def reconcile(self, body):
        adapter = self.adapters.get(body.get("lane", "github"))
        found = adapter.lookup(body["request_key"]) \
            if adapter and hasattr(adapter, "lookup") else None
        return {"op": "genero.reconcile",
                "status": "accepted" if found else "unknown",
                "request_key": body["request_key"], "external": found}

    def list_routes(self):
        routes = {}
        for digest, act in self.log.acts():
            if act.get("op") == "genero.route":
                routes[digest] = {**act, "act_digest": digest,
                                  "state": "routed", "events": [],
                                  "returns": [], "join_digest": None}
            elif act.get("route_digest") in routes:
                r = routes[act["route_digest"]]
                r["events"].append(act.get("op"))
                if act.get("op") == "genero.return":
                    r["returns"].append({**act, "act_digest": digest})
                if act.get("op") == "genero.join" and not r["join_digest"]:
                    r["join_digest"] = digest  # first join is producer
                if r["join_digest"]:
                    r["state"] = "joined"  # late acts never un-join
                else:
                    r["state"] = {"genero.accept": "accepted-by-lane",
                                  "genero.return": "returned",
                                  "genero.review": "reviewed"}.get(
                                      act.get("op"), r["state"])
        return list(routes.values())
