"""Co-cause joins against the REAL Stream Writer: four unlike cases on one
grammar, the negatives, and long returns over Stream's CAS HTTP.

Needs STREAM_REPO (Stream with PR #202, CAS HTTP). Disposable boards only.
"""
import hashlib
import os
import json
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import support  # noqa: E402
import service  # noqa: E402
from backend import http_call  # noqa: E402
from provider import handle  # noqa: E402
from test_loop_real import LoopBase, ROOT, SKIP  # noqa: E402

LEAF = lambda r, m=None: {"role": r} if m is None else {"role": r, "min": m}  # noqa: E731


def pred(roles, rule, **kw):
    return {"grammar": "cocause/1",
            "roles": {r: {"agents": a} for r, a in roles.items()},
            "rule": rule, **kw}


@unittest.skipUnless(ROOT, SKIP)
class CoCause(LoopBase):
    # -- helpers ----------------------------------------------------------
    def dispatch(self, predicate, agent=None, **kw):
        cap = self.capture()
        lead = agent or next(iter(predicate["roles"].values()))["agents"][0]
        r = self.assign(cap, agent=lead, predicate=predicate, **kw)
        self.assertAccepted(r)
        return r["act"]["act_digest"], r

    def returned(self, d, role, agent, text=None, accept=True, **kw):
        r = self.ret(d, agent=agent, role=role,
                     text=text or f"{role} by {agent}", **kw)
        self.assertAccepted(r)
        rd = r["act"]["act_digest"]
        if not accept:
            return rd, None, r
        v = self.review("accept", rd, f"{role} ok")
        self.assertAccepted(v)
        return rd, v["act"]["act_digest"], r

    def dstate(self, d):
        item = self.dlist(digest=d)["items"][0]
        return item["status"], item["shortfall"]

    def bridge_acts(self, bridge_id):
        return [a for a in self.acts()
                if (a["envelope"].get("bridge") or {}).get("id") == bridge_id]

    # -- (a) code + audit + witness: all-of ---------------------------------
    def test_a_all_of_code_audit_witness(self):
        p = pred({"code": ["claude"], "audit": ["codex"],
                  "witness": ["muse"]},
                 {"all": [LEAF("code"), LEAF("audit"), LEAF("witness")]},
                 separate=True)
        d, assign = self.dispatch(p)
        self.assertEqual(self.dstate(d)[0], "assigned")
        item = self.dlist(digest=d)["items"][0]
        self.assertEqual(item["predicate"]["rule"], p["rule"])  # bound
        self.assertEqual(item["shortfall"]["all"][0]["role"], "code")

        c, vc, rc = self.returned(d, "code", "claude")
        a, va, ra = self.returned(d, "audit", "codex")
        self.assertEqual(self.dstate(d)[0], "returned")
        n = len(self.acts())
        early = self.cjoin([c, a], [vc, va])
        self.assertEqual(early["status"], "refused", early)
        self.assertEqual((early["layer"], early["rule"]),
                         ("service", "svc.predicate-unsatisfied"))
        self.assertEqual(early["missing"], {"all": [
            {"role": "witness", "have": 0, "need": 1, "awaiting": 0}]})
        self.assertIn("witness", early["reason"])
        self.assertEqual(len(self.acts()), n)  # refusal wrote nothing

        w, vw, rw = self.returned(d, "witness", "muse")
        self.assertEqual(self.dstate(d), ("satisfied", None))
        join = self.cjoin([c, a, w], [vc, va, vw], "ship it")
        self.assertAccepted(join)
        self.assertEqual(self.dstate(d), ("joined", None))
        # the join cites the dispatch, the full set, then the reviews
        rec = self.acts()[join["act"]["position"] - 1]
        strip = lambda x: x.removeprefix("sha256:")  # noqa: E731
        self.assertEqual(rec["envelope"]["act"]["cites"],
                         [strip(x) for x in (d, c, a, w, vc, va, vw)])
        self.assertEqual((rec["envelope"]["act"]["c"],
                          rec["envelope"]["act"]["stratum"]),
                         (10, "enacted"))
        statuses = {i["digest"]: i["status"]
                    for i in self.rlist()["items"]}
        self.assertEqual(set(statuses.values()), {"joined"})
        self.assertEqual(self.rlist()["ignored"], [])
        self.assertAgree(assign, rc, ra, rw, join)

    # -- (b) two of three reviewers: n-of-m, race after join ----------------
    def test_b_two_of_three_reviewers_with_a_late_third(self):
        p = pred({"rev1": ["claude"], "rev2": ["codex"], "rev3": ["muse"]},
                 {"n_of": {"n": 2, "of": [LEAF("rev1"), LEAF("rev2"),
                                          LEAF("rev3")]}})
        d, assign = self.dispatch(p)
        r2, v2, x2 = self.returned(d, "rev2", "codex")
        early = self.cjoin([r2], [v2])
        self.assertEqual(early["rule"], "svc.predicate-unsatisfied", early)
        self.assertEqual(early["missing"]["n_of"]["need"], 2)
        self.assertEqual(early["missing"]["n_of"]["met"], 1)
        self.assertEqual([u["role"] for u in
                          early["missing"]["n_of"]["unmet"]],
                         ["rev1", "rev3"])
        r1, v1, x1 = self.returned(d, "rev1", "claude")
        join = self.cjoin([r1, r2], [v1, v2], "two agree")
        self.assertAccepted(join)
        self.assertEqual(self.dstate(d)[0], "joined")
        # the third arrives after the join: recorded, late, harmless
        before = self.dlist(digest=d)["items"][0]["join"]["digest"]
        r3, v3, x3 = self.returned(d, "rev3", "muse")
        late = [i for i in self.rlist()["items"] if i["digest"] == r3][0]
        self.assertEqual((late["status"], late["late"]), ("late", True))
        self.assertEqual(self.dstate(d)[0], "joined")
        self.assertEqual(self.dlist(digest=d)["items"][0]["join"]["digest"],
                         before)
        # a second promotion is refused by the service ...
        again = self.cjoin([r2, r3], [v2, v3])
        self.assertEqual((again["layer"], again["rule"]),
                         ("service", "svc.already-joined"))
        # ... but the KERNEL accepts a raw rival join (a distinct act):
        # service evidence against C010; the fold shows it, never wins
        raw = service.build_act("review.join", "morgen", self.board,
                                [d, r2, r3, v2, v3],
                                {"type": "text", "value": "rival"})
        env = service.envelope("review.join", self.board, "morgen",
                               "raw-rival", raw, {}, None)
        out = self.w.call("/api/writer/submit", {"envelope": env})
        self.assertEqual(out["status"], "accepted", out)
        item = self.dlist(digest=d)["items"][0]
        self.assertEqual(item["join"]["digest"], before)       # stable
        self.assertEqual(item["status"], "joined")
        self.assertEqual(item["rival_joins"], [out["act_digest"]])
        self.assertTrue(any("rival join" in i["reason"]
                            for i in self.dlist()["ignored"]))
        # one promotion in the record per dispatch
        self.assertEqual(len(self.rlist(digest=r3)["items"]), 1)
        self.assertEqual(self.rlist(digest=r3)["items"][0]["status"], "late")
        self.assertAgree(assign, x1, x2, x3, join)

    # -- (c) either sensor: any-of, no review, late second ------------------
    def test_c_either_sensor_any_of_counts_returns_with_a_late_second(self):
        self.admit(self.board, "s1", "s2")
        p = pred({"sensor_a": ["s1"], "sensor_b": ["s2"]},
                 {"any": [LEAF("sensor_a"), LEAF("sensor_b")]},
                 counts="returned")
        d, assign = self.dispatch(p, agent="s1")
        st, sf = self.dstate(d)
        self.assertEqual(st, "assigned")
        self.assertEqual([x["role"] for x in sf["any"]],
                         ["sensor_a", "sensor_b"])
        empty = self.cjoin([], revs=None)
        self.assertEqual(empty["status"], "refused", empty)
        rb, _, xb = self.returned(d, "sensor_b", "s2", "temp=71.2",
                                  accept=False)
        self.assertEqual(self.dstate(d), ("satisfied", None))
        join = self.cjoin([rb], None, "either suffices")
        self.assertAccepted(join)
        self.assertEqual(self.dstate(d), ("joined", None))
        # reviews are not part of this predicate
        bad = self.cjoin([rb], ["sha256:" + "0" * 64])
        self.assertEqual(bad["act"]["code"], 603)  # ghost review, kernel
        # the other sensor reports late
        ra, _, xa = self.returned(d, "sensor_a", "s1", "temp=71.3",
                                  accept=False)
        late = self.rlist(digest=ra)["items"][0]
        self.assertEqual((late["status"], late["late"]), ("late", True))
        self.assertEqual(self.dstate(d), ("joined", None))
        again = self.cjoin([ra], None, "second try")
        self.assertEqual(again["rule"], "svc.already-joined", again)
        self.assertEqual(len(self.bridge_acts("bridge/review-join/2")), 1)  # the second promotion never reached the log
        # sensors are admitted members, not the three named agents
        self.assertEqual(self.rlist(digest=rb)["items"][0]["agent"], "s2")
        self.assertAgree(assign, xb, join, xa)

    # -- (d) factory sign-off: role set with counts -------------------------
    def test_d_factory_signoff_role_set_with_counts(self):
        self.admit(self.board, "u1", "u2", "u3", "q1", "f1", "p1")
        p = pred({"sup": ["u1", "u2", "u3"], "qa": ["q1"],
                  "safety": ["f1"], "plant": ["p1"]},
                 {"all": [LEAF("sup", 2), LEAF("qa"),
                          {"any": [LEAF("safety"), LEAF("plant")]}]},
                 separate=True)
        d, assign = self.dispatch(p, agent="u1")
        u1, vu1, x1 = self.returned(d, "sup", "u1")
        q1, vq1, x2 = self.returned(d, "qa", "q1")
        f1, vf1, x3 = self.returned(d, "safety", "f1")
        early = self.cjoin([u1, q1, f1], [vu1, vq1, vf1])
        self.assertEqual(early["missing"], {"all": [
            {"role": "sup", "have": 1, "need": 2, "awaiting": 0}]})
        # a duplicate from the same supervisor is counted once
        u1b, vu1b, x4 = self.returned(d, "sup", "u1", "revised")
        dup = self.cjoin([u1, u1b, q1, f1], [vu1, vu1b, vq1, vf1])
        self.assertEqual(dup["rule"], "svc.duplicate-counted", dup)
        stale = self.cjoin([u1, q1, f1], [vu1, vq1, vf1])
        self.assertEqual(stale["rule"], "svc.not-counted", stale)
        u2, vu2, x5 = self.returned(d, "sup", "u2")
        self.assertEqual(self.dstate(d), ("satisfied", None))
        join = self.cjoin([u1b, u2, q1, f1], [vu1b, vu2, vq1, vf1],
                          "line 4 released")
        self.assertAccepted(join)
        self.assertEqual(self.dstate(d)[0], "joined")
        item = self.dlist(digest=d)["items"][0]
        self.assertEqual(sorted(item["join"]["returns"]),
                         sorted([u1b, u2, q1, f1]))
        old = self.rlist(digest=u1)["items"][0]
        self.assertFalse(old["counted"])   # superseded, still on record
        self.assertAgree(assign, x1, x2, x3, x4, x5, join)

    # -- negatives ---------------------------------------------------------
    def test_malformed_and_undeclared_predicates_refuse_and_write_nothing(
            self):
        cap = self.capture()
        n = len(self.acts())
        cases = [
            (pred({"a": ["claude"]}, {"xor": [LEAF("a")]}), "unknown form"),
            (pred({"a": ["claude"]}, LEAF("zz")), "undeclared role"),
            (pred({"a": ["claude"], "b": ["codex"]}, LEAF("a")),
             "never referenced"),
            (pred({"a": ["morgen"]}, LEAF("a")), "owner"),
            (pred({"a": ["stranger"]}, LEAF("a")), "not an admitted"),
            ({**pred({"a": ["claude"]}, LEAF("a")), "weights": {}},
             "undeclared field"),
        ]
        for p, why in cases:
            r = self.assign(cap, agent="claude", predicate=p)
            self.assertEqual((r["status"], r["rule"]),
                             ("refused", "svc.predicate-invalid"), r)
            self.assertIn(why, json.dumps(r["problems"]), r)
        r = self.assign(cap, agent="claude", predicate="all of them")
        self.assertEqual(r["rule"], "svc.predicate-invalid")
        r = self.assign(cap, agent="muse", predicate=pred(
            {"a": ["claude"]}, LEAF("a")))
        self.assertEqual(r["rule"], "svc.predicate-lead-not-in-roles")
        self.assertEqual(len(self.acts()), n)

    def test_role_rules_on_return(self):
        p = pred({"code": ["claude"], "audit": ["codex"]},
                 {"all": [LEAF("code"), LEAF("audit")]})
        d, _ = self.dispatch(p)
        for kw, rule in (({"role": None}, "svc.role-invalid"),
                         ({"role": "ghost"}, "svc.role-invalid"),
                         ({"role": "audit", "agent": "claude"},
                          "svc.wrong-agent"),
                         ({"role": "code", "agent": "muse"},
                          "svc.wrong-agent")):
            body = {"agent": "claude", **kw}
            if body["role"] is None:
                body.pop("role")
            r = self.req("/api/returns/submit", dispatch_digest=d,
                         text="x", request_key=self.key(), **body)
            self.assertEqual((r["status"], r["rule"]), ("refused", rule), r)
        # a role on a predicate-less dispatch is refused too
        cap = self.capture("other")
        plain = self.assign(cap)["act"]["act_digest"]
        r = self.ret(plain, role="code")
        self.assertEqual(r["rule"], "svc.role-invalid", r)

    def test_role_spoofing_through_data_fields_is_ignored_by_the_fold(self):
        p = pred({"code": ["claude"], "audit": ["codex"]},
                 {"all": [LEAF("code"), LEAF("audit")]})
        d, _ = self.dispatch(p)
        n = {"i": 0}

        def raw(principal, kernel, bridge_extra=None, text="forged"):
            n["i"] += 1
            act = service.build_act("returns.submit", principal, self.board,
                                    [d], {"type": "text", "value": text},
                                    kernel=kernel)
            if bridge_extra:
                act["data"]["bridge"].update(bridge_extra)
            env = service.envelope("returns.submit", self.board, principal,
                                   f"spoof-{n['i']}", act, {}, None)
            out = self.w.call("/api/writer/submit", {"envelope": env})
            self.assertEqual(out["status"], "accepted", out)  # kernel: ok
        raw("claude", {"role": "audit"}, text="a")            # not listed
        raw("claude", {"role": "code", "extra": 1}, text="b")  # extra field
        raw("claude", {}, {"role": "code"}, text="c")          # bucket only
        raw("claude", {"role": 7}, text="d")                   # wrong type
        listed = self.rlist()
        self.assertEqual(listed["count"], 0)
        self.assertEqual(sorted(i["reason"] for i in listed["ignored"]),
                         ["return shape", "return shape",
                          "wrong agent for this role",
                          "wrong role for this predicate"])
        self.assertEqual(self.dstate(d)[0], "assigned")

    def test_weakening_is_a_new_dispatch_and_nothing_transfers(self):
        strong = pred({"code": ["claude"], "audit": ["codex"]},
                      {"all": [LEAF("code"), LEAF("audit")]})
        weak = pred({"code": ["claude"], "audit": ["codex"]},
                    {"any": [LEAF("code"), LEAF("audit")]})
        cap = self.capture()
        d1 = self.assign(cap, agent="claude", predicate=strong)["act"][
            "act_digest"]
        c, vc, _ = self.returned(d1, "code", "claude")
        # weaker predicate on the same capture and agent: a DISTINCT act
        d2 = self.assign(cap, agent="claude", predicate=weak)
        self.assertAccepted(d2)
        d2 = d2["act"]["act_digest"]
        self.assertNotEqual(d1, d2)
        # returns to d1 do not count toward d2 (they cite d1)
        self.assertEqual(self.dstate(d2)[0], "assigned")
        # and d1 still demands its original predicate
        early = self.cjoin([c], [vc])
        self.assertEqual(early["rule"], "svc.predicate-unsatisfied")
        self.assertEqual(self.dstate(d1)[0], "returned")
        # identical predicate again is the kernel's 611, not a new dispatch
        dup = self.assign(cap, agent="claude", predicate=weak)
        self.assertEqual(dup["act"]["code"], 611, dup)
        # a forged "amendment" (an ASSIGN that cites the dispatch, with a
        # weaker predicate) is just another act the fold does not accept
        forged = service.build_act("dispatch.assign", "morgen", self.board,
                                   [d1], {"type": "void"}, {"for": "claude"},
                                   {"predicate": weak})
        out = self.w.call("/api/writer/submit", {
            "envelope": service.envelope("dispatch.assign", self.board,
                                         "morgen", "forged-amend", forged,
                                         {}, None)})
        self.assertEqual(out["status"], "accepted", out)  # kernel: record
        shown = self.dlist()
        self.assertEqual({i["digest"] for i in shown["items"]}, {d1, d2})
        self.assertEqual([i["reason"] for i in shown["ignored"]],
                         ["does not cite a recorded capture"])
        self.assertEqual(self.dlist(digest=d1)["items"][0]["predicate"][
            "rule"], strong["rule"])

    def test_join_set_errors(self):
        p = pred({"code": ["claude"], "audit": ["codex"]},
                 {"all": [LEAF("code"), LEAF("audit")]})
        d, _ = self.dispatch(p)
        c, vc, _ = self.returned(d, "code", "claude")
        a, va, _ = self.returned(d, "audit", "codex", accept=False)
        ghost = "sha256:" + "7" * 64
        r = self.cjoin([c, ghost], [vc, "sha256:" + "8" * 64])
        self.assertEqual((r["act"]["layer"], r["act"]["code"]),
                         ("kernel", 603), r)           # ghost, whole join
        self.assertEqual(self.cjoin([c, c], [vc, vc])["rule"],
                         "svc.duplicate-cocause")
        r = self.cjoin([c, a], [vc])  # a review is missing for `a`
        self.assertEqual(r["rule"], "svc.review-required", r)
        r = self.cjoin([c, a], [vc, vc])  # the same review cited twice
        self.assertEqual(r["rule"], "svc.duplicate-cocause", r)
        r = self.cjoin([c, a], [])         # accepted counts, none cited
        self.assertEqual(r["rule"], "svc.review-required", r)
        # a refused review is not an accept
        rv = self.review("refuse", a, "not good")["act"]["act_digest"]
        r = self.cjoin([c, a], [vc, rv])
        self.assertEqual(r["rule"], "svc.review-required", r)
        # cite a dispatch, a capture, a facet act as returns
        r = self.cjoin([d])
        self.assertEqual(r["rule"], "svc.not-a-return", r)
        # mixed: both lists and the single-return fields
        r = self.req("/api/review/join", return_digests=[c],
                     return_digest=c, reason="x", principal="morgen",
                     request_key=self.key())
        self.assertEqual(r["rule"], "svc.field-invalid", r)
        # returns from two dispatches
        cap = self.capture("another")
        d2 = self.assign(cap, agent="claude", predicate=pred(
            {"code": ["claude"]}, LEAF("code")))["act"]["act_digest"]
        c2, vc2, _ = self.returned(d2, "code", "claude")
        r = self.cjoin([c, c2], [vc, vc2])
        self.assertEqual(r["rule"], "svc.mixed-dispatch", r)

    def test_wrong_role_or_agent_return_cannot_be_cited(self):
        p = pred({"code": ["claude"]}, LEAF("code"))
        d, _ = self.dispatch(p)
        raw = service.build_act("returns.submit", "codex", self.board, [d],
                                {"type": "text", "value": "intruder"},
                                kernel={"role": "code"})
        out = self.w.call("/api/writer/submit", {
            "envelope": service.envelope("returns.submit", self.board,
                                         "codex", "intruder", raw, {}, None)})
        self.assertEqual(out["status"], "accepted", out)
        r = self.cjoin([out["act_digest"]], [])
        self.assertEqual(r["rule"], "svc.not-a-return", r)
        self.assertIn("wrong agent for this role", r["reason"])

    def test_rejoin_same_key_is_idempotent_new_key_is_refused(self):
        p = pred({"code": ["claude"]}, LEAF("code"))
        d, _ = self.dispatch(p)
        c, vc, _ = self.returned(d, "code", "claude")
        j1 = self.cjoin([c], [vc], request_key="the-join")
        self.assertAccepted(j1)
        n = len(self.acts())
        j2 = self.cjoin([c], [vc], request_key="the-join")
        self.assertEqual(j2["status"], "accepted")
        self.assertTrue(j2["act"]["replayed"])
        self.assertEqual(j2["act"]["act_digest"], j1["act"]["act_digest"])
        self.assertEqual(len(self.acts()), n)
        j3 = self.cjoin([c], [vc], request_key="a-new-key")
        self.assertEqual((j3["status"], j3["rule"]),
                         ("refused", "svc.already-joined"))
        j4 = self.cjoin([c], [vc], request_key="the-join", reason="changed")
        self.assertEqual((j4["status"], j4["act"]["rule"]),
                         ("refused", "conflict"))
        self.assertEqual(len(self.acts()), n)

    def test_unaccepted_return_cannot_satisfy_an_accepting_predicate(self):
        p = pred({"code": ["claude"]}, LEAF("code"))
        d, _ = self.dispatch(p)
        c, _, _ = self.returned(d, "code", "claude", accept=False)
        st, sf = self.dstate(d)
        self.assertEqual(st, "returned")
        self.assertEqual(sf, {"role": "code", "have": 0, "need": 1,
                              "awaiting": 1})
        r = self.cjoin([c], [])
        self.assertEqual(r["rule"], "svc.review-required", r)

    def test_the_fold_rejects_a_raw_unsatisfied_or_foreign_join(self):
        p = pred({"code": ["claude"], "audit": ["codex"]},
                 {"all": [LEAF("code"), LEAF("audit")]})
        d, _ = self.dispatch(p)
        c, vc, _ = self.returned(d, "code", "claude")
        raw = service.build_act("review.join", "morgen", self.board,
                                [d, c, vc],
                                {"type": "text", "value": "too early"})
        out = self.w.call("/api/writer/submit", {
            "envelope": service.envelope("review.join", self.board,
                                         "morgen", "raw-early", raw, {},
                                         None)})
        self.assertEqual(out["status"], "accepted", out)  # kernel cannot tell
        self.assertEqual(self.dstate(d)[0], "returned")     # fold can
        self.assertIn("predicate unsatisfied", self.dlist()["ignored"][0][
            "reason"])
        # a join by an agent is refused by the kernel (702) outright
        raw2 = service.build_act("review.join", "claude", self.board,
                                 [d, c, vc],
                                 {"type": "text", "value": "mine"})
        out = self.w.call("/api/writer/submit", {
            "envelope": service.envelope("review.join", self.board,
                                         "claude", "raw-agent", raw2, {},
                                         None)})
        self.assertEqual((out["status"], out["code"]), ("refused", 702))

    def test_a_first_slice_join_v1_is_still_recognised_not_dropped(self):
        cap = self.capture()
        d = self.assign(cap)["act"]["act_digest"]      # no predicate
        r = self.ret(d)["act"]["act_digest"]
        v = self.review("accept", r)["act"]["act_digest"]
        strip = lambda x: x.removeprefix("sha256:")  # noqa: E731
        act = service.build_act("review.join", "morgen", self.board,
                                [r, v], {"type": "text", "value": "v1"})
        env = service.envelope("review.join", self.board, "morgen", "v1-join",
                               act, {}, None)
        env["bridge"] = {"id": "bridge/review-join/1"}
        self.assertEqual(self.w.call("/api/writer/submit", {
            "envelope": env})["status"], "accepted")
        self.assertEqual(self.dstate(d)[0], "joined")
        self.assertEqual(self.rlist()["items"][0]["status"], "joined")
        again = self.cjoin([r], [v])
        self.assertEqual(again["rule"], "svc.already-joined", again)
        # a malformed v1 join is listed as ignored, never silently dropped
        bad = service.build_act("review.join", "morgen", self.board, [v],
                                {"type": "text", "value": "bad"})
        env = service.envelope("review.join", self.board, "morgen", "v1-bad",
                               bad, {}, None)
        env["bridge"] = {"id": "bridge/review-join/1"}
        self.w.call("/api/writer/submit", {"envelope": env})
        self.assertTrue(any("join v1" in i["reason"]
                            for i in self.dlist()["ignored"]))

    def v1_join(self, ret, review, key):
        act = service.build_act("review.join", "morgen", self.board,
                                [ret, review],
                                {"type": "text", "value": key})
        env = service.envelope("review.join", self.board, "morgen", key,
                               act, {}, None)
        env["bridge"] = {"id": "bridge/review-join/1"}
        self.assertEqual(self.w.call("/api/writer/submit", {
            "envelope": env})["status"], "accepted")

    def test_v1_joins_written_by_main_still_read_as_joined(self):
        cap = self.capture()
        d = self.assign(cap)["act"]["act_digest"]
        a = self.ret(d, text="first")["act"]["act_digest"]
        b = self.ret(d, text="second")["act"]["act_digest"]
        va = self.review("accept", a)["act"]["act_digest"]
        vb = self.review("accept", b)["act"]["act_digest"]
        self.v1_join(a, va, "v1-a")        # not the latest return
        status = lambda: {i["digest"]: i["status"]
                          for i in self.rlist()["items"]}
        self.assertEqual((self.dstate(d)[0], status()[a]),
                         ("joined", "joined"))
        self.v1_join(b, vb, "v1-b")        # main joined each return
        self.assertEqual((status()[a], status()[b]), ("joined", "joined"))

    def test_v1_join_cannot_complete_a_dispatch_with_a_predicate(self):
        d, _ = self.dispatch(pred({"code": ["claude"], "audit": ["codex"]},
                                  {"all": [LEAF("code"), LEAF("audit")]}))
        r, v, _ = self.returned(d, "code", "claude")
        self.v1_join(r, v, "v1-part")
        self.assertEqual(self.dstate(d)[0], "returned")

    def test_v1_join_citing_a_superseded_accept_is_ignored(self):
        cap = self.capture()
        d = self.assign(cap)["act"]["act_digest"]
        r = self.ret(d)["act"]["act_digest"]
        v = self.review("accept", r)["act"]["act_digest"]
        self.assertAccepted(self.review("refuse", r, "second thoughts"))
        self.v1_join(r, v, "v1-stale")
        self.assertNotEqual(self.dstate(d)[0], "joined")

    def test_another_callers_request_key_does_not_skip_the_checks(self):
        d, _ = self.dispatch(pred({"code": ["claude"]}, LEAF("code")))
        self.assertAccepted(self.ret(d, agent="claude", role="code",
                                     request_key="shared"))
        n = len(self.acts())
        other = self.ret(d, agent="codex", role="code", request_key="shared")
        self.assertEqual(other["status"], "refused", other)
        self.assertEqual(len(self.acts()), n)

    def raw_join(self, cites, key, reason="raw"):
        act = service.build_act("review.join", "morgen", self.board, cites,
                                {"type": "text", "value": reason})
        env = service.envelope("review.join", self.board, "morgen", key, act,
                               {}, None)
        out = self.w.call("/api/writer/submit", {"envelope": env})
        self.assertEqual(out["status"], "accepted", out)  # kernel can't tell
        return out["act_digest"]

    def test_the_fold_itself_rejects_raw_joins_that_break_counting(self):
        """The service refuses these first; here the kernel is made to
        accept them and the FOLD must still not count them."""
        p = pred({"code": ["claude"], "audit": ["codex"]},
                 {"all": [LEAF("code"), LEAF("audit")]})
        d, _ = self.dispatch(p)
        c1, v1, _ = self.returned(d, "code", "claude", "v1")
        c2, v2, _ = self.returned(d, "code", "claude", "v2")  # supersedes
        a, va, _ = self.returned(d, "audit", "codex")
        vr = self.review("refuse", a, "no")["act"]["act_digest"]
        cap2 = self.capture("other")
        d2 = self.assign(cap2, agent="claude", predicate=pred(
            {"code": ["claude"]}, LEAF("code")))["act"]["act_digest"]
        x, vx, _ = self.returned(d2, "code", "claude")
        cases = {
            "superseded return": [d, c1, a, v1, va],
            "one pair twice": [d, c1, c2, a, v1, v2, va],
            "refused review": [d, c2, a, v2, vr],
            "review missing": [d, c2, a, v2],
            "other dispatch's return": [d, c2, x, v2, vx],
            "cites a dispatch twice": [d, d, c2, a, v2, va],
            "returned-mode reviews on accepting": [d, c2, v2],
        }
        for i, (why, cites) in enumerate(cases.items()):
            self.raw_join(cites, f"raw-{i}", why)
            self.assertEqual(self.dstate(d)[0], "returned", why)
        reasons = " | ".join(i["reason"] for i in self.dlist()["ignored"])
        for want in ("not the latest for its role and agent",
                     "two returns for one role and agent",
                     "review is not that return's latest accept",
                     "an accept review is required",
                     "different dispatch", "cites something that is not",
                     "predicate unsatisfied"):
            self.assertIn(want, reasons)
        # and a correct raw join is accepted by the fold, so the rejections
        # above were about the sets, not about raw joins as such
        va2 = self.review("accept", a, "accepted after all")["act"][
            "act_digest"]
        self.raw_join([d, c2, a, v2, va2], "raw-good", "right set")
        self.assertEqual(self.dstate(d)[0], "joined")

    def test_plan_for_join_previews_the_exact_envelope(self):
        p = pred({"code": ["claude"]}, LEAF("code"))
        d, _ = self.dispatch(p)
        c, vc, _ = self.returned(d, "code", "claude")
        n = len(self.acts())
        plan = self.cjoin([c], [vc], plan=True)
        self.assertEqual(plan["status"], "planned", plan)
        self.assertTrue(plan["kernel_preview"]["accepted"], plan)
        self.assertEqual(len(self.acts()), n)
        strip = lambda x: x.removeprefix("sha256:")  # noqa: E731
        self.assertEqual(plan["envelope"]["act"]["cites"],
                         [strip(x) for x in (d, c, vc)])
        early = self.cjoin([], None, plan=True)
        self.assertEqual(early["status"], "refused")

    # -- review.list and the new statuses -----------------------------------
    def test_review_list_folds_verdicts_and_joins(self):
        p = pred({"code": ["claude"]}, LEAF("code"))
        d, _ = self.dispatch(p)
        c, vc, _ = self.returned(d, "code", "claude")
        v2 = self.review("refuse", c, "reconsider")["act"]["act_digest"]
        out = self.req("/api/review/list")
        self.assertEqual(out["status"], "read")
        self.assertEqual([(r["verdict"], r["latest"])
                          for r in out["reviews"]],
                         [("accept", False), ("refuse", True)])
        self.assertEqual(out["joins"], [])
        v3 = self.review("accept", c, "final")["act"]["act_digest"]
        self.assertAccepted(self.cjoin([c], [v3]))
        out = self.req("/api/review/list", verdict="accept")
        self.assertEqual(out["count"], 2)
        self.assertEqual(len(out["joins"]), 1)
        self.assertEqual(out["joins"][0]["returns"], [c])
        self.assertEqual(self.req("/api/review/list", return_digest=c)[
            "count"], 3)
        self.assertEqual(self.req("/api/review/list",
                                  dispatch_digest=d)["count"], 3)
        self.assertEqual(self.req("/api/review/list",
                                  bogus=1)["rule"], "svc.field-undeclared")
        self.assertEqual(self.req("/api/review/list",
                                  return_digest="nope")["code"], 710)

    # -- (8) long returns over Stream CAS HTTP ------------------------------
    def test_private_long_return_over_http_is_not_revealed(self):
        d, _ = self.dispatch(pred({"code": ["claude"]}, LEAF("code")))
        self.assertAccepted(self.ret(d, agent="claude", role="code",
                                     text="p" * 3000))
        item = self.rlist()["items"][0]
        self.assertEqual((item["material_state"], item["text"]),
                         ("refused", None))

    def station_workspace(self):
        """The operator's own machine: stored text is read from disk."""
        os.environ["ASSEMBLE_WRITER_WORKSPACE"] = str(self.w.workspace)
        self.addCleanup(os.environ.pop, "ASSEMBLE_WRITER_WORKSPACE", None)

    def test_long_return_through_cas_http_verified_both_ways(self):
        self.station_workspace()
        d, _ = self.dispatch(pred({"code": ["claude"]}, LEAF("code")))
        text = ("résumé — 結果 ✓\n" * 2000) + "end"
        raw = text.encode()
        self.assertGreater(len(raw), 40000)
        digest = "sha256:" + hashlib.sha256(raw).hexdigest()
        r = self.ret(d, agent="claude", role="code", text=text)
        self.assertAccepted(r)
        item = self.rlist()["items"][0]
        self.assertEqual((item["material"], item["material_state"]),
                         (digest, "present-verified"))
        self.assertEqual(item["text"], text)
        # independently, straight from Stream's own CAS endpoint
        back = self.w.call("/api/writer/cas/read", {"digest": digest})
        self.assertEqual(back.get("_http_status"), 401, back)
        # the act carries the digest and the envelope names the material
        rec = self.acts()[r["act"]["position"] - 1]
        self.assertEqual(rec["envelope"]["act"]["m"], {
            "type": "digest", "value": digest})
        self.assertEqual(rec["envelope"]["material"][0]["digest"], digest)
        self.assertEqual(rec["envelope"]["material"][0]["bytes"], len(raw))

    def test_cas_missing_and_corrupt_are_honest_states(self):
        self.station_workspace()
        d, _ = self.dispatch(pred({"code": ["claude"]}, LEAF("code")))
        a = self.ret(d, agent="claude", role="code", text="x" * 3000,
                     request_key="cas-a")
        digest = self.rlist()["items"][0]["material"]
        path = self.w.workspace / ".writer" / "cas" / digest[7:]
        self.assertTrue(path.exists())
        path.write_bytes(b"tampered bytes")
        item = self.rlist()["items"][0]
        self.assertEqual((item["material_state"], item["text"]),
                         ("corrupt", None))
        path.unlink()
        item = self.rlist()["items"][0]
        self.assertEqual((item["material_state"], item["text"]),
                         ("missing", None))
        self.assertEqual(self.dlist()["items"][0]["status"], "returned")

    def test_cas_refusal_during_lists_degrades_to_a_state(self):
        d, _ = self.dispatch(pred({"code": ["claude"]}, LEAF("code")))
        self.assertAccepted(self.ret(d, agent="claude", role="code",
                                     text="q" * 3000))
        real = self.w.call

        def deny_cas_read(path, body):
            if path == "/api/writer/cas/read":
                return {"error": "forbidden", "_http_status": 403}
            return real(path, body)

        def cas_down(path, body):
            from backend import BackendUnavailable
            if path == "/api/writer/cas/read":
                raise BackendUnavailable("connection refused")
            return real(path, body)
        for call, state in ((deny_cas_read, "refused"),
                            (cas_down, "unavailable")):
            for path in ("/api/returns/list", "/api/dispatch/list"):
                out = self.req(path, call=call)
                self.assertEqual(out["status"], "read", (path, out))
            item = self.req("/api/returns/list", call=call)["items"][0]
            self.assertEqual((item["material_state"], item["text"]),
                             (state, None))
        # and the fold step of a write that ends in a long-text item
        r = self.ret(d, agent="claude", role="code", text="r" * 3000,
                     call=deny_cas_read)
        self.assertEqual(r["status"], "accepted", r)  # act stands

    def test_cas_wrong_token_is_a_definite_refusal_and_writes_nothing(self):
        d, _ = self.dispatch(pred({"code": ["claude"]}, LEAF("code")))
        wrong = http_call(f"http://127.0.0.1:{self.w.port}", "wrong-token")
        n = len(self.acts())
        r = handle({"path": "/api/returns/submit", "body": {
            "board": self.board, "dispatch_digest": d, "agent": "claude",
            "role": "code", "text": "y" * 3000, "request_key": "bad-token"}},
            backend=wrong)
        self.assertEqual(r["status"], "refused", r)
        self.assertEqual(len(self.acts()), n)

    def test_cas_backend_down_is_unknown_and_reconciles(self):
        d, _ = self.dispatch(pred({"code": ["claude"]}, LEAF("code")))
        n = len(self.acts())
        self.w.stop()
        try:
            r = self.ret(d, agent="claude", role="code", text="z" * 3000,
                         request_key="cas-down")
        finally:
            self.w.start()
        self.assertEqual(r["status"], "unknown", r)
        r = self.ret(d, agent="claude", role="code", text="z" * 3000,
                     request_key="cas-down")
        self.assertAccepted(r)
        self.assertEqual(len(self.acts()), n + 4)

    def test_boundary_1024_inline_and_512k_cap_through_real_cas(self):
        self.station_workspace()
        d, _ = self.dispatch(pred({"code": ["claude"], "audit": ["codex"]},
                                  {"all": [LEAF("code"), LEAF("audit")]}))
        inline = self.ret(d, agent="claude", role="code", text="a" * 1024)
        self.assertAccepted(inline)
        self.assertIsNone(self.rlist()["items"][0]["material"])
        big = "b" * (512 * 1024)
        r = self.ret(d, agent="codex", role="audit", text=big)
        self.assertAccepted(r)
        item = [i for i in self.rlist()["items"] if i["agent"] == "codex"][0]
        self.assertEqual((item["material_state"], len(item["text"])),
                         ("present-verified", 512 * 1024))
        over = self.ret(d, agent="codex", role="audit", text=big + "c")
        self.assertEqual(over["rule"], "svc.text-too-large")


if __name__ == "__main__":
    unittest.main()
