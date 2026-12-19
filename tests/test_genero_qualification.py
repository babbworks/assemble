"""Genero qualification gaps: join completeness predicate, verified-
assertor sensitivity before routing, provider dispatch integration,
publishing/filing union in writer_log.

Synthetic seams are labelled: MemoryLog, and a FakeWriter in the real
Writer's record shape (envelope + identity_verification, which the
real Writer writes only after checking a signed claim) judging
nothing. Real-Writer proof is test_genero_real.py (STREAM_REPO).
"""
import base64
import hashlib
import json
import pathlib
import sys
import types
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "provider"))
from genero import (Genero, MemoryLog, RecordedGitHubAdapter,  # noqa: E402
                    evaluate_completeness, validate_completeness)
from writer_log import OPS, KINDS, WriterLog  # noqa: E402

SRC = "sha256:" + "a" * 64
RULES = [{"id": "r-claude", "version": 1, "match": {}, "lane": "claude"},
         {"id": "r-codex", "version": 1, "match": {}, "lane": "codex"},
         {"id": "r-gh", "version": 1, "match": {}, "lane": "github"}]


def svc_with_route(completeness=None, lane="claude", sens="internal",
                   rules=None):
    log = MemoryLog()
    log.seed(SRC)
    svc = Genero(log, rules or RULES, {"github": RecordedGitHubAdapter()})
    body = {"principal": "morgen", "request_key": "route1",
            "source_digest": SRC, "lane": lane, "sensitivity": sens}
    if completeness is not None:
        body["completeness"] = completeness
    r = svc.route(body)
    assert r["status"] == "accepted", r
    return svc, log, r["act_digest"]


def ret(svc, rd, key, principal="claude", **kw):
    return svc.submit_return({"principal": principal, "request_key": key,
                              "route_digest": rd, **kw})


class JoinPredicate(unittest.TestCase):
    def test_all_early_join_names_missing_then_retry_same_key(self):
        svc, log, rd = svc_with_route(
            {"mode": "all", "expect": ["claude", "codex"]})
        early = svc.join({"principal": "morgen", "request_key": "j1",
                          "route_digest": rd})
        self.assertEqual(early["rule"], "join-incomplete")
        self.assertEqual(early["missing"], ["claude", "codex"])
        ret(svc, rd, "r1", "claude")
        still = svc.join({"principal": "morgen", "request_key": "j1",
                          "route_digest": rd})
        self.assertEqual(still["missing"], ["codex"])
        self.assertEqual(still["present"], ["claude"])
        ret(svc, rd, "r2", "codex")
        joined = svc.join({"principal": "morgen", "request_key": "j1",
                           "route_digest": rd})  # same key retries fine
        self.assertEqual(joined["status"], "accepted", joined)
        self.assertEqual(len(joined["return_digests"]), 2)
        self.assertEqual(svc.list_routes()[0]["state"], "joined")

    def test_any_and_default(self):
        svc, log, rd = svc_with_route(
            {"mode": "any", "expect": ["claude", "codex"]})
        self.assertEqual(svc.join({"principal": "morgen", "request_key": "j",
                                   "route_digest": rd})["missing"],
                         ["claude", "codex"])
        ret(svc, rd, "r1", "codex")
        self.assertEqual(svc.join({"principal": "morgen", "request_key": "j",
                                   "route_digest": rd})["status"], "accepted")
        svc, log, rd = svc_with_route()  # undeclared: any one return
        early = svc.join({"principal": "morgen", "request_key": "j",
                          "route_digest": rd})
        self.assertEqual(early["rule"], "join-incomplete")
        self.assertEqual(early["missing"], ["return (0/1)"])
        ret(svc, rd, "r1")
        self.assertEqual(svc.join({"principal": "morgen", "request_key": "j",
                                   "route_digest": rd})["status"], "accepted")

    def test_n_of_m_distinct_co_causes(self):
        svc, log, rd = svc_with_route(
            {"mode": "n-of-m", "n": 2, "expect": ["a", "b", "c"]})
        ret(svc, rd, "r1", "claude", role="a")
        ret(svc, rd, "r2", "claude", role="a")  # duplicate cause, no double count
        early = svc.join({"principal": "morgen", "request_key": "j",
                          "route_digest": rd})
        self.assertEqual(early["rule"], "join-incomplete")
        self.assertEqual(sorted(early["missing"]), ["b", "c"])
        ret(svc, rd, "r3", "codex", role="c")
        self.assertEqual(svc.join({"principal": "morgen", "request_key": "j",
                                   "route_digest": rd})["status"], "accepted")

    def test_n_of_m_count_only(self):
        svc, log, rd = svc_with_route({"mode": "n-of-m", "n": 2, "m": 3})
        ret(svc, rd, "r1")
        self.assertEqual(svc.join({"principal": "morgen", "request_key": "j",
                                   "route_digest": rd})["missing"],
                         ["return (1/2)"])
        ret(svc, rd, "r2", "codex")
        self.assertEqual(svc.join({"principal": "morgen", "request_key": "j",
                                   "route_digest": rd})["status"], "accepted")

    def test_roles(self):
        svc, log, rd = svc_with_route(
            {"mode": "roles", "expect": [{"role": "author"},
                                         {"role": "reviewer"}]})
        ret(svc, rd, "r1", "claude", role="author")
        early = svc.join({"principal": "morgen", "request_key": "j",
                          "route_digest": rd})
        self.assertEqual(early["missing"], ["reviewer"])
        ret(svc, rd, "r2", "morgen", role="reviewer")
        self.assertEqual(svc.join({"principal": "morgen", "request_key": "j",
                                   "route_digest": rd})["status"], "accepted")

    def test_rule_declared_predicate_and_body_override(self):
        rules = [{"id": "r", "version": 1, "match": {}, "lane": "claude",
                  "completeness": {"mode": "all", "expect": ["claude", "codex"]}}]
        svc, log, rd = svc_with_route(rules=rules)
        self.assertEqual(svc.list_routes()[0]["completeness"]["mode"], "all")
        svc, log, rd = svc_with_route({"mode": "any", "expect": ["claude"]},
                                      rules=rules)
        ret(svc, rd, "r1")
        self.assertEqual(svc.join({"principal": "morgen", "request_key": "j",
                                   "route_digest": rd})["status"], "accepted")

    def test_invalid_predicate_refuses_before_adapter(self):
        for bad in ({"mode": "most", "expect": ["a"]},
                    {"mode": "all", "expect": []},
                    {"mode": "all", "expect": ["a", "a"]},
                    {"mode": "n-of-m", "n": 3, "m": 2},
                    {"mode": "n-of-m", "n": 1, "expect": ["a", "b"], "m": 3},
                    {"mode": "all", "expect": [{"bogus": "a"}]},
                    "all"):
            pred, err = validate_completeness(bad)
            self.assertIsNone(pred, bad)
            self.assertTrue(err)
        log = MemoryLog()
        log.seed(SRC)
        gh = RecordedGitHubAdapter()
        svc = Genero(log, RULES, {"github": gh})
        r = svc.route({"principal": "morgen", "request_key": "k",
                       "source_digest": SRC, "lane": "github",
                       "sensitivity": "public",
                       "completeness": {"mode": "bogus"}})
        self.assertEqual(r["rule"], "completeness-invalid")
        self.assertEqual(gh.calls, [])  # refused before external contact

    def test_benign_late_duplicate_stable(self):
        svc, log, rd = svc_with_route({"mode": "all", "expect": ["claude"]})
        ret(svc, rd, "r1")
        joined = svc.join({"principal": "morgen", "request_key": "j1",
                           "route_digest": rd})
        n = len(log.acts())
        late = ret(svc, rd, "r2", "claude")  # late duplicate co-cause
        self.assertEqual(late["status"], "accepted")
        self.assertTrue(late["already_joined"])
        self.assertEqual(late["join_digest"], joined["act_digest"])
        again = svc.join({"principal": "codex", "request_key": "j2",
                          "route_digest": rd})
        self.assertEqual(again["status"], "accepted")
        self.assertTrue(again["duplicate"])
        self.assertEqual(again["act_digest"], joined["act_digest"])
        # Only the late return was appended; no second join act.
        self.assertEqual(len(log.acts()), n + 1)
        route = svc.list_routes()[0]
        self.assertEqual(route["state"], "joined")
        self.assertEqual(route["join_digest"], joined["act_digest"])

    def test_evaluate_composes(self):
        # Thousands of variations are data: same evaluator, new shapes.
        returns = [{"principal": "claude", "role": "impl"},
                   {"principal": "codex", "role": "check"}]
        ok, present, missing, _ = evaluate_completeness(
            {"mode": "all", "expect": [{"role": "impl", "principal": "claude"},
                                       {"lane": "codex"}]}, returns)
        self.assertFalse(ok)  # second return has no lane field
        self.assertEqual(missing, ["codex"])


# -- sensitivity: WriterLog fold over synthetic Writer-shaped records --
def record(digest, principal, act, facets=None, verified=False):
    env = {"principal": principal, "recorder": principal,
           "board": "babb-work", "facets": facets or {}, "act": act}
    rec = {"act_digest": digest, "envelope": env}
    if verified:
        rec["identity_verification"] = {"status": "verified",
                                        "operator": principal}
    return rec


def genesis(owner="morgen"):
    return record("sha256:" + "0" * 64, owner,
                  {"kind": "genesis",
                   "data": {"kernel": {"owner": owner, "units": {}}}})


def source(sensitivity="private", author="alice", verified=True):
    facets = {} if sensitivity is None else {"sensitivity": sensitivity}
    act = {"kind": "act", "c": 74, "s": author, "o": "babb-work",
           "data": {"kernel": {}, "bridge": {"note": {"text": "hi"}}}}
    return record(SRC, author, act, facets=facets, verified=verified)


def facet(value, principal, verified=False, n=1):
    act = {"kind": "act", "c": 74, "stratum": "reported", "s": SRC,
           "o": "babb-work", "k": "facet-assertion",
           "data": {"kernel": {"facet_assertion": {
               "target_digest": SRC, "facet": "sensitivity",
               "value": value}}}}
    return record("sha256:" + format(n, "064x"), principal, act,
                  verified=verified)


class FakeWriter:
    """Synthetic Writer seam: fixed records, accepts appends."""

    def __init__(self, records):
        self._records = list(records)
        self.cas = types.SimpleNamespace(
            put=lambda b: "sha256:" + hashlib.sha256(b).hexdigest(),
            get=lambda d: b"")

    def board(self, name=None):
        outer = self
        return types.SimpleNamespace(
            acts=lambda: list(outer._records),
            verify=lambda: {"ok": True})

    def submit(self, env):
        d = "sha256:" + hashlib.sha256(json.dumps(
            env, sort_keys=True).encode()).hexdigest()
        self._records.append({"act_digest": d, "envelope": env,
                              "position": len(self._records)})
        return {"status": "accepted", "act_digest": d,
                "position": len(self._records) - 1}


def genero_on(records, authorized=None):
    log = WriterLog(FakeWriter(records))
    gh = RecordedGitHubAdapter()
    return Genero(log, RULES, {"github": gh},
                  authorized_assertors=authorized), log, gh


def gh_route(svc, key="k1", sens="public"):
    return svc.route({"principal": "morgen", "request_key": key,
                      "source_digest": SRC, "lane": "github",
                      "sensitivity": sens})


class SensitivityBeforeRouting(unittest.TestCase):
    def test_private_and_missing_never_external(self):
        for records in ([genesis(), source("private")],
                        [genesis(), source(None)],
                        [genesis(), source("internal")]):
            svc, log, gh = genero_on(records)
            r = gh_route(svc)  # caller claims public; fold decides
            self.assertEqual(r["rule"], "sensitivity", r)
            self.assertEqual(r["sensitivity_source"], "log-fold")
            self.assertEqual(gh.calls, [])

    def test_unverified_lowering_never_external(self):
        # Stranger, and owner-labelled but unverified, both ignored.
        for who in ("mallory", "morgen", "alice"):
            svc, log, gh = genero_on(
                [genesis(), source("private"), facet("public", who)])
            r = gh_route(svc)
            self.assertEqual(r["rule"], "sensitivity", (who, r))
            self.assertEqual(r["sensitivity"], "private")
            self.assertEqual(gh.calls, [])

    def test_verified_authorized_lowering_routes_external(self):
        svc, log, gh = genero_on(
            [genesis(), source("private"),
             facet("public", "morgen", verified=True)])
        r = gh_route(svc, sens=None)
        self.assertEqual(r["status"], "accepted", r)
        self.assertEqual(r["sensitivity"], "public")
        self.assertTrue(r["dry_run"])

    def test_verified_stranger_cannot_lower(self):
        svc, log, gh = genero_on(
            [genesis(), source("private"),
             facet("public", "mallory", verified=True)])
        self.assertEqual(gh_route(svc)["rule"], "sensitivity")
        self.assertEqual(gh.calls, [])

    def test_raising_free_caller_and_stranger(self):
        # Caller raises a verified-public source: external refuses.
        svc, log, gh = genero_on(
            [genesis(), source("private"),
             facet("public", "morgen", verified=True)])
        r = gh_route(svc, sens="private")
        self.assertEqual(r["rule"], "sensitivity")
        self.assertEqual(r["sensitivity"], "private")
        # Stranger label-only raising also counts (restrict-only).
        svc, log, gh = genero_on(
            [genesis(), source("private"),
             facet("public", "morgen", verified=True, n=1),
             facet("internal", "mallory", n=2)])
        self.assertEqual(gh_route(svc)["sensitivity"], "internal")
        self.assertEqual(gh.calls, [])

    def test_internal_lane_gets_effective_sensitivity(self):
        svc, log, gh = genero_on([genesis(), source("private")])
        r = svc.route({"principal": "morgen", "request_key": "k",
                       "source_digest": SRC, "lane": "claude",
                       "sensitivity": "public"})  # claim cannot lower
        self.assertEqual(r["status"], "accepted", r)
        self.assertEqual(r["sensitivity"], "private")
        self.assertEqual(svc.list_routes()[0]["sensitivity"], "private")

    def test_memorylog_classification_fold(self):
        log = MemoryLog()
        log.seed(SRC, sensitivity="private", verified=True, assertor="alice")
        log.assert_sensitivity(SRC, "public", "mallory")  # unverified
        gh = RecordedGitHubAdapter()
        svc = Genero(log, RULES, {"github": gh})
        self.assertEqual(gh_route(svc)["rule"], "sensitivity")
        log.assert_sensitivity(SRC, "public", "alice", verified=True)
        svc2 = Genero(log, RULES, {"github": gh})
        self.assertEqual(gh_route(svc2, key="k2")["status"], "accepted")


class UnionWriterLog(unittest.TestCase):
    def test_publishing_and_genero_ops_coexist(self):
        for op in ("publishing.publish", "publishing.retract",
                   "filing.file", "filing.move", "genero.route",
                   "genero.return", "genero.review", "genero.join",
                   "genero.accept", "genero.github_event"):
            self.assertIn(op, OPS)
        for kind in ("publication", "filing", "route", "join"):
            self.assertIn(kind, KINDS)
        # Publishing append still folds back through acts().
        log = WriterLog(FakeWriter([genesis(), source("public")]))
        d = log.append({"op": "publishing.publish", "principal": "morgen",
                        "request_key": "p1", "source_digest": SRC,
                        "destination": "site", "sensitivity": "public"})
        acts = dict(log.acts())
        self.assertEqual(acts[d]["op"], "publishing.publish")
        self.assertEqual(acts[d]["sensitivity"], "public")


class ProviderDispatch(unittest.TestCase):
    """provider.handle dispatch table: Genero paths reach
    genero_routes over a backend Writer; Dispatch paths still reach
    service.route; unmapped still refuses. Neighbour modules
    (service/backend) are stubbed only when the full checkout is
    absent (staged overlay); genero/writer_log/provider are real."""

    def setUp(self):
        provider_dir = str(pathlib.Path(__file__).parent.parent / "provider")
        if not (pathlib.Path(provider_dir) / "service.py").exists():
            service = types.ModuleType("service")
            service.ROUTES = {"/api/dispatch/assign": "dispatch.assign",
                              "/api/review/join": "review.join"}
            service.route = lambda path, body, call, cas=None: {
                "status": "accepted", "via": "service", "path": path}
            service.cas_from_env = lambda: None
            backend = types.ModuleType("backend")

            class BackendUnavailable(Exception):
                pass
            backend.BackendUnavailable = BackendUnavailable
            backend.http_call = lambda: (_ for _ in ()).throw(
                BackendUnavailable("no backend in test"))
            sys.modules.setdefault("service", service)
            sys.modules.setdefault("backend", backend)
        for name in ("provider",):
            sys.modules.pop(name, None)
        import provider
        self.provider = provider
        self.records = [genesis(), source("private"),
                        facet("public", "morgen", verified=True)]
        self.submits = []

    def backend(self, path, body):
        if path == "/api/writer/export-assemble":
            lines = []
            for i, rec in enumerate(self.records):
                env = rec["envelope"]
                act = env.get("act") or {}
                roles = {k: v for k, v in act.items() if k not in
                         ("kind", "c", "phase", "stratum", "cites", "data")}
                canonical = {"kind": act.get("kind"), "c": act.get("c"),
                             "phase": act.get("phase"),
                             "stratum": act.get("stratum"), "roles": roles,
                             "cites": act.get("cites") or [],
                             "data": act.get("data") or {}}
                frame = {"sequence": i,
                         "act_digest": rec["act_digest"].split(":", 1)[-1],
                         "act_base64": base64.b64encode(json.dumps(
                             canonical, sort_keys=True).encode()).decode(),
                         "envelope": {k: v for k, v in env.items()
                                      if k != "act"},
                         "identity_verification":
                             rec.get("identity_verification")}
                lines.append(json.dumps(frame) + "\t0\t0")
            return {"acts_log": "\n".join(lines)}
        if path == "/api/writer/verify":
            return {"ok": True}
        if path == "/api/writer/submit":
            env = body["envelope"]
            self.submits.append(env)
            d = "sha256:" + hashlib.sha256(json.dumps(
                env, sort_keys=True).encode()).hexdigest()
            self.records.append({"act_digest": d, "envelope": env,
                                 "position": len(self.records)})
            return {"status": "accepted", "act_digest": d,
                    "position": len(self.records) - 1}
        if path == "/api/writer/cas/put":
            return {"digest": "sha256:" + "c" * 64}
        if path == "/api/writer/cas/read":
            return {"text": ""}
        raise AssertionError(f"unexpected backend path {path}")

    def call(self, path, body):
        return self.provider.handle({"path": path, "body": body},
                                    backend=self.backend)

    def test_genero_paths_in_dispatch_table(self):
        for path in ("/api/genero/route", "/api/genero/list",
                     "/api/genero/accept", "/api/genero/github_event",
                     "/api/genero/return", "/api/genero/review",
                     "/api/genero/join", "/api/genero/reconcile"):
            self.assertIn(path, self.provider.ALLOWED)
        self.assertEqual(self.call("/api/genero/nope", {})["status"],
                         "refused")
        self.assertEqual(self.call("/api/nope", {})["status"], "refused")

    def test_route_join_loop_through_provider(self):
        # Declared kinds already on the board would skip submits; here
        # ensure_kinds declares them through the backend first.
        r = self.call("/api/genero/route",
                      {"principal": "morgen", "request_key": "g1",
                       "source_digest": SRC, "lane": "claude",
                       "sensitivity": "public",
                       "completeness": {"mode": "all",
                                        "expect": ["claude", "codex"]}})
        self.assertEqual(r["status"], "accepted", r)
        rd = r["act_digest"]
        early = self.call("/api/genero/join",
                          {"principal": "morgen", "request_key": "j1",
                           "route_digest": rd})
        self.assertEqual(early["rule"], "join-incomplete")
        self.assertEqual(early["missing"], ["claude", "codex"])
        for key, who in (("r1", "claude"), ("r2", "codex")):
            rr = self.call("/api/genero/return",
                           {"principal": who, "request_key": key,
                            "route_digest": rd})
            self.assertEqual(rr["status"], "accepted", rr)
        joined = self.call("/api/genero/join",
                           {"principal": "morgen", "request_key": "j1",
                            "route_digest": rd})
        self.assertEqual(joined["status"], "accepted", joined)
        lst = self.call("/api/genero/list", {})
        self.assertEqual(lst["routes"][0]["state"], "joined")
        # Same-key route retry in a fresh provider call: log-folded
        # idempotency, no second route act.
        n = len(self.records)
        retry = self.call("/api/genero/route",
                          {"principal": "morgen", "request_key": "g1",
                           "source_digest": SRC, "lane": "claude",
                           "sensitivity": "public",
                           "completeness": {"mode": "all",
                                            "expect": ["claude", "codex"]}})
        self.assertEqual(retry["act_digest"], rd)
        self.assertTrue(retry["duplicate"])
        self.assertEqual(len(self.records), n)

    def test_provider_private_never_external_and_plan_writes_nothing(self):
        self.records = [genesis(), source("private")]
        r = self.call("/api/genero/route",
                      {"principal": "morgen", "request_key": "g9",
                       "source_digest": SRC, "lane": "github",
                       "sensitivity": "public"})
        self.assertEqual(r["rule"], "sensitivity")
        n = len(self.records)
        plan = self.call("/api/genero/route",
                         {"plan": True, "principal": "morgen",
                          "request_key": "p1", "source_digest": SRC,
                          "lane": "claude"})
        self.assertEqual(plan["status"], "plan")
        self.assertEqual(len(self.records), n)  # no kind declarations

    def test_dispatch_paths_still_route_to_service(self):
        if not hasattr(self.provider.service, "route"):
            self.skipTest("real service module shape differs")
        r = self.call("/api/dispatch/assign", {"board": "babb-work"})
        # Stub returns via=service; real service refuses/accepts on its
        # own rules -- either way it must not be genero/unmapped.
        self.assertNotEqual(r.get("rule"), "unmapped-path")
        self.assertIn("/api/dispatch/assign", self.provider.ALLOWED)


if __name__ == "__main__":
    unittest.main()
