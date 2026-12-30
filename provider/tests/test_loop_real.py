"""Dispatch -> Returns -> Review against the REAL Stream Writer.

Needs STREAM_REPO (a Stream checkout with kernel/v0.1c/app, expected at
d737036). Each test provisions its own disposable board on a disposable
workspace; no real board, no real data. Skipped, loudly, without it.

Run: STREAM_REPO=/path/to/stream python3 -m unittest discover \
     -s provider/tests -p 'test_loop_real.py'
"""
import hashlib
import tempfile
import shutil
import os
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import support  # noqa: E402
from provider import handle  # noqa: E402
import service  # noqa: E402
from backend import BackendUnavailable  # noqa: E402

ROOT = support.stream_repo()
SKIP = "STREAM_REPO not set to a Stream checkout with the Writer app"
DIGEST = "sha256:" + "ab" * 32


@unittest.skipUnless(ROOT, SKIP)
class LoopBase(unittest.TestCase):
    """Helpers over a real Writer; no tests here, so subclasses in other
    suites reuse them without re-running the loop tests."""
    @classmethod
    def setUpClass(cls):
        cls.w = support.RealWriter(ROOT).start()
        cls.n = 0

    @classmethod
    def tearDownClass(cls):
        cls.w.cleanup()

    def setUp(self):
        type(self).n += 1
        self.board = f"loop-{self.n}"
        self.rk = 0
        r = self.w.call("/api/writer/provision",
                        {"board": self.board, "owner": "morgen"})
        self.assertEqual(r["status"], "accepted", r)

    # -- helpers --------------------------------------------------------
    def bare_board(self, suffix, kinds=("capture", "facet-assertion"),
                   admit=("claude", "codex", "muse")):
        """A board whose opening declares only `kinds` (Stream's own
        provisioning now declares ours, so KIND-01 negatives need this)."""
        board = f"{self.board}-{suffix}"
        genesis = {"kind": "genesis", "c": 0, "data": {"kernel": {
            "horizon": "standing-review", "reason_relation": "serves",
            "purpose": "work", "pace": "daily", "suspension_mode":
            "holding", "owner": "morgen", "horizon_deadline": "OPEN",
            "units": {k: "assertion" for k in kinds},
            "owner_grant": {"actions": ["OPEN"], "placement": "OPEN",
                            "scope": {"counterparty": "OPEN",
                                      "kind": "OPEN", "boundary": board,
                                      "uses": "OPEN", "expiry": "OPEN"}}},
            "bridge": {}, "provenance": {}}}
        acts = [genesis] + [{"kind": "admit", "c": 8, "data": {"kernel": {
            "member": m, "member_consent": True}, "bridge": {},
            "provenance": {}}} for m in admit]
        for i, act in enumerate(acts):
            r = self.w.call("/api/writer/submit", {"envelope": {
                "request_key": f"bare{i}", "board": board,
                "principal": "morgen", "recorder": "morgen",
                "operator_stance": "operator", "act": act}})
            self.assertEqual(r["status"], "accepted", r)
        cap = {"kind": "act", "c": 66, "phase": "instant",
               "stratum": "reported", "s": "morgen", "o": board,
               "k": "capture", "m": {"type": "text", "value": "q"},
               "src": "questions-capture",
               "data": {"kernel": {}, "bridge": {}, "provenance": {}}}
        r = self.w.call("/api/writer/submit", {"envelope": {
            "request_key": "bare-cap", "board": board,
            "principal": "morgen", "recorder": "morgen",
            "operator_stance": "operator",
            "bridge": {"id": "bridge/questions-capture/1"}, "act": cap}})
        self.assertEqual(r["status"], "accepted", r)
        return board, r["act_digest"]

    def req(self, path, call=None, **body):
        body.setdefault("board", self.board)
        try:
            body.setdefault("viewer_envelope",
                            self.w.viewer_envelope(body["board"]))
        except Exception:
            pass  # invalid board: service refusal is under test
        return handle({"path": path, "body": body},
                      backend=call or self.w.call)

    def key(self, label="k"):
        self.rk += 1
        return f"{label}-{self.rk}"

    def capture(self, text="what is the settlement cutoff?",
                path="/api/questions/capture", principal="morgen"):
        r = self.w.call(path, {"board": self.board, "principal": principal,
                               "text": text, "request_key": self.key("cap"),
                               "topic": "stream"})
        self.assertEqual(r["status"], "accepted", r)
        return r["capture"]["act_digest"]

    def assign(self, cap, agent="claude", **kw):
        kw.setdefault("declare_kinds", True)
        kw.setdefault("principal", "morgen")
        kw.setdefault("request_key", self.key("assign"))
        return self.req("/api/dispatch/assign", capture_digest=cap,
                        agent=agent, **kw)

    def ret(self, dispatch, agent="claude", text="the cutoff is 17:00", **kw):
        kw.setdefault("request_key", self.key("ret"))
        return self.req("/api/returns/submit", dispatch_digest=dispatch,
                        agent=agent, text=text, **kw)

    def review(self, which, ret, reason="ok", **kw):
        kw.setdefault("request_key", self.key("rev"))
        kw.setdefault("principal", "morgen")
        return self.req(f"/api/review/{which}", return_digest=ret,
                        reason=reason, **kw)

    def join(self, ret, rev, reason="promote", **kw):
        kw.setdefault("request_key", self.key("join"))
        kw.setdefault("principal", "morgen")
        return self.req("/api/review/join", return_digest=ret,
                        review_digest=rev, reason=reason, **kw)

    def dlist(self, **kw):
        return self.req("/api/dispatch/list", **kw)

    def rlist(self, **kw):
        return self.req("/api/returns/list", **kw)

    def acts(self):
        return self.w.log(self.board)

    def assertAccepted(self, r):
        self.assertEqual(r["status"], "accepted", r)
        self.assertEqual([f["status"] for f in r["facets"]],
                         ["accepted"] * 3, r)

    def assertRefused(self, r, layer, code=None, rule=None):
        self.assertEqual(r["status"], "refused", r)
        self.assertEqual(r["layer"] if "layer" in r else r["act"]["layer"],
                         layer, r)
        got = r if "layer" in r else r["act"]
        if code is not None:
            self.assertEqual(got["code"], code, r)
        if rule is not None:
            self.assertEqual(got["rule"], rule, r)

    def admit(self, board, *names):
        for name in names:
            r = self.w.call("/api/writer/submit", {"envelope": {
                "request_key": f"admit-{board}-{name}", "board": board,
                "principal": "morgen", "recorder": "morgen",
                "operator_stance": "operator", "act": {
                    "kind": "admit", "c": 8, "data": {"kernel": {
                        "member": name, "member_consent": True},
                        "bridge": {}, "provenance": {}}}}})
            self.assertEqual(r["status"], "accepted", r)

    def cjoin(self, rets, revs=None, reason="promote", **kw):
        kw.setdefault("request_key", self.key("cj"))
        kw.setdefault("principal", "morgen")
        if revs is not None:
            kw["review_digests"] = revs
        return self.req("/api/review/join", return_digests=rets,
                        reason=reason, **kw)

    def assertAgree(self, *results):
        """Receipts and log positions agree; the Writer's chain verifies."""
        for r in results:
            for part in [r["act"]] + r.get("facets", []):
                rec = self.acts()[part["position"] - 1]
                self.assertEqual(rec["act_digest"], part["act_digest"])
        self.assertTrue(self.w.call("/api/writer/verify",
                                    {"board": self.board})["ok"])


@unittest.skipUnless(ROOT, SKIP)
class RealLoop(LoopBase):
    # -- the loop -------------------------------------------------------
    def test_full_loop_with_fold_state_at_each_step(self):
        # private question text is stored material: read it as the station does
        os.environ["ASSEMBLE_WRITER_WORKSPACE"] = str(self.w.workspace)
        self.addCleanup(os.environ.pop, "ASSEMBLE_WRITER_WORKSPACE", None)
        before = len(self.acts())
        cap = self.capture()
        self.assertEqual(self.dlist()["count"], 0)

        a = self.assign(cap)
        self.assertAccepted(a)
        self.assertEqual(a["act"]["authentication"]["status"], "label-only")
        d = a["act"]["act_digest"]
        item = self.dlist()["items"][0]
        self.assertEqual((item["status"], item["agent"], item["digest"]),
                         ("assigned", "claude", d))
        self.assertEqual(item["capture"]["text"],
                         "what is the settlement cutoff?")
        self.assertEqual(item["facets"], {"topic": "dispatch",
                                          "service": "dispatch",
                                          "sensitivity": "private"})

        r = self.ret(d)
        self.assertAccepted(r)
        rd = r["act"]["act_digest"]
        self.assertEqual(self.dlist()["items"][0]["status"], "returned")
        rl = self.rlist()["items"][0]
        self.assertEqual((rl["status"], rl["text"], rl["agent"],
                          rl["latest_for_dispatch"]),
                         ("returned", "the cutoff is 17:00", "claude", True))
        self.assertEqual(rl["facets"]["service"], "returns")

        v = self.review("accept", rd, "answers the question")
        self.assertAccepted(v)
        vd = v["act"]["act_digest"]
        self.assertEqual(self.dlist()["items"][0]["status"], "satisfied")
        self.assertEqual(self.rlist()["items"][0]["review"]["verdict"],
                         "accept")

        j = self.join(rd, vd, "result enters the board record")
        self.assertAccepted(j)
        self.assertEqual(self.dlist()["items"][0]["status"], "joined")
        self.assertEqual(self.rlist()["items"][0]["join"]["digest"],
                         j["act"]["act_digest"])
        self.assertEqual(self.rlist()["ignored"], [])

        # Ground truth: the Writer's own log. 1 capture + 3 capture facets
        # (+ declarations/provisioning before), then per operation one act
        # and three facet acts.
        new = self.acts()[before:]
        digests = [x["act_digest"] for x in new]
        for r_ in (a, r, v, j):
            self.assertIn(r_["act"]["act_digest"], digests)
        self.assertTrue(self.w.call("/api/writer/verify",
                                    {"board": self.board})["ok"])
        # receipts agree with the log (position and digest)
        for r_ in (a, r, v, j):
            rec = self.acts()[r_["act"]["position"] - 1]
            self.assertEqual(rec["act_digest"], r_["act"]["act_digest"])
        # no second authority: the log alone rebuilds the same fold
        again = self.dlist()["items"][0]
        self.assertEqual(again["status"], "joined")

    def test_long_return_goes_through_cas_and_reads_back_exact(self):
        os.environ["ASSEMBLE_WRITER_WORKSPACE"] = str(self.w.workspace)
        self.addCleanup(os.environ.pop, "ASSEMBLE_WRITER_WORKSPACE", None)
        cap = self.capture()
        d = self.assign(cap)["act"]["act_digest"]
        text = ("long result line é\n" * 120)
        self.assertGreater(len(text.encode()), 1024)
        r = self.ret(d, text=text)
        self.assertAccepted(r)
        item = self.rlist()["items"][0]
        self.assertEqual(item["material_state"], "present-verified")
        self.assertEqual(item["text"], text)
        digest = "sha256:" + hashlib.sha256(text.encode()).hexdigest()
        self.assertEqual(item["material"], digest)

    def test_saved_views_give_the_same_answer_as_a_full_read(self):
        where = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, where, True)
        cap = self.capture()
        self.assign(cap)
        full = self.dlist()
        os.environ["ASSEMBLE_VIEW_DIR"] = str(where)
        self.addCleanup(os.environ.pop, "ASSEMBLE_VIEW_DIR", None)
        self.assertEqual(self.dlist(), full)
        self.assertTrue(list(where.glob("*.db")))
        d = full["items"][0]["digest"]
        self.ret(d, text="done")
        saved = self.dlist()
        os.environ.pop("ASSEMBLE_VIEW_DIR")
        self.assertEqual(saved, self.dlist())

    def test_refuse_then_resubmit_latest_predominates(self):
        cap = self.capture()
        d = self.assign(cap)["act"]["act_digest"]
        r1 = self.ret(d, text="first try")["act"]["act_digest"]
        self.assertAccepted(self.review("refuse", r1, "wrong cutoff"))
        self.assertEqual(self.dlist()["items"][0]["status"], "returned")
        r2 = self.ret(d, text="second try")["act"]["act_digest"]
        self.assertEqual(self.dlist()["items"][0]["status"], "returned")
        by_digest = {i["digest"]: i for i in self.rlist()["items"]}
        self.assertEqual(by_digest[r1]["status"], "refused")
        self.assertFalse(by_digest[r1]["latest_for_dispatch"])
        self.assertTrue(by_digest[r2]["latest_for_dispatch"])
        v = self.review("accept", r2, "good")["act"]["act_digest"]
        self.assertAccepted(self.join(r2, v))
        self.assertEqual(self.dlist()["items"][0]["status"], "joined")
        self.assertEqual(self.dlist()["items"][0]["returns"], 2)

    def test_log_note_capture_can_be_dispatched(self):
        cap = self.capture("note to chase", path="/api/logger/capture")
        a = self.assign(cap, agent="codex")
        self.assertAccepted(a)
        self.assertEqual(self.dlist()["items"][0]["capture"]["kind"],
                         "log-note")

    # -- kind law -------------------------------------------------------
    def test_provisioned_kinds_accept_without_declare_kinds(self):
        # Provisioning opening table now declares dispatch/return/
        # review/join/facet-assertion, so declare_kinds=False accepts.
        cap = self.capture()
        r = self.assign(cap, declare_kinds=False)
        self.assertAccepted(r)

    def test_undeclared_kind_refuses_712_without_declare_kinds(self):
        board, cap = self.bare_board("nokinds")
        r = self.req("/api/dispatch/assign", board=board,
                     capture_digest=cap, agent="claude", principal="morgen",
                     request_key="u712")
        self.assertEqual(r["status"], "refused", r)
        self.assertEqual((r["act"]["layer"], r["act"]["code"]),
                         ("kernel", 712), r)
        self.assertEqual(r["facets"], [])  # main refused: no facets tried
        self.assertEqual(self.req("/api/dispatch/list",
                                  board=board)["count"], 0)
        self.assertTrue([x for x in self.w.refusals(board)
                         if x["code"] == 712])  # journalled by the Writer
        # the owner can declare, explicitly, and then it lands
        r = self.req("/api/dispatch/assign", board=board,
                     capture_digest=cap, agent="claude", principal="morgen",
                     request_key="d712", declare_kinds=True)
        self.assertEqual(r["status"], "accepted", r)

    def test_zero_declaration_board_refuses_every_kind_reference(self):
        board = self.board + "-zero"
        for i, act in enumerate([
            {"kind": "genesis", "c": 0, "data": {"kernel": {
                "horizon": "standing-review", "reason_relation": "serves",
                "purpose": "work", "pace": "daily",
                "suspension_mode": "holding", "owner": "morgen",
                "horizon_deadline": "OPEN", "units": {},
                "owner_grant": {"actions": ["OPEN"], "placement": "OPEN",
                                "scope": {"counterparty": "OPEN",
                                          "kind": "OPEN", "boundary": board,
                                          "uses": "OPEN",
                                          "expiry": "OPEN"}}},
                "bridge": {}, "provenance": {}}},
            {"kind": "admit", "c": 8, "data": {"kernel": {
                "member": "claude", "member_consent": True},
                "bridge": {}, "provenance": {}}}]):
            r = self.w.call("/api/writer/submit", {"envelope": {
                "request_key": f"z{i}", "board": board,
                "principal": "morgen", "recorder": "morgen",
                "operator_stance": "operator", "act": act}})
            self.assertEqual(r["status"], "accepted", r)
        r = self.req("/api/dispatch/assign", board=board,
                     capture_digest=DIGEST, agent="claude",
                     principal="morgen", request_key="z-assign")
        self.assertEqual((r["act"]["layer"], r["act"]["code"]),
                         ("kernel", 712), r)

    # -- citations --------------------------------------------------------
    def test_ghost_citations_refuse_603_at_each_step(self):
        cap = self.capture()
        ghost = self.assign(DIGEST)  # capture that was never recorded
        self.assertEqual((ghost["act"]["layer"], ghost["act"]["code"]),
                         ("kernel", 603), ghost)
        d = self.assign(cap)["act"]["act_digest"]
        r = self.ret(DIGEST)
        self.assertEqual((r["act"]["layer"], r["act"]["code"]),
                         ("kernel", 603), r)
        v = self.review("accept", DIGEST)
        self.assertEqual((v["act"]["layer"], v["act"]["code"]),
                         ("kernel", 603), v)
        rd = self.ret(d)["act"]["act_digest"]
        vd = self.review("accept", rd)["act"]["act_digest"]
        j = self.join(DIGEST, vd)
        self.assertEqual((j["act"]["layer"], j["act"]["code"]),
                         ("kernel", 603), j)
        self.assertEqual(self.dlist()["items"][0]["status"], "satisfied")

    def test_digest_form_is_exact(self):
        cap = self.capture()
        for bad in (cap.removeprefix("sha256:"), cap.upper(),
                    "sha256:" + cap[7:].upper(), "sha256:abc"):
            r = self.assign(bad)
            self.assertRefused(r, "bridge-census", code=710)
        self.assertEqual(self.dlist(digest="deadbeef")["layer"],
                         "bridge-census")
        self.assertEqual(len([a for a in self.acts()
                              if a["envelope"]["bridge"]["id"] ==
                              "bridge/dispatch-assign/1"]), 0)

    def test_citing_the_wrong_kind_of_act_is_a_service_refusal(self):
        cap = self.capture()
        d = self.assign(cap)["act"]["act_digest"]
        self.assertRefused(self.assign(d), "service",
                           rule="svc.not-a-capture")
        self.assertRefused(self.ret(cap), "service",
                           rule="svc.not-a-dispatch")
        self.assertRefused(self.review("accept", cap), "service",
                           rule="svc.not-a-return")

    # -- agent and authority rules ---------------------------------------
    def test_wrong_agent_return_is_refused_and_writes_nothing(self):
        cap = self.capture()
        d = self.assign(cap, agent="claude")["act"]["act_digest"]
        n = len(self.acts())
        self.assertRefused(self.ret(d, agent="codex"), "service",
                           rule="svc.wrong-agent")
        self.assertEqual(len(self.acts()), n)

    def test_kernel_accepts_wrong_agent_so_the_fold_must_ignore_it(self):
        cap = self.capture()
        d = self.assign(cap, agent="claude")["act"]["act_digest"]
        raw = service.build_act("returns.submit", "codex", self.board,
                                [d], {"type": "text", "value": "forged"})
        r = self.w.call("/api/writer/submit", {"envelope": service.envelope(
            "returns.submit", self.board, "codex", "raw-wrong-agent", raw,
            {}, None)})
        self.assertEqual(r["status"], "accepted", r)  # kernel: record-only
        listed = self.rlist()
        self.assertEqual(listed["count"], 0)
        self.assertEqual([i["reason"] for i in listed["ignored"]],
                         ["wrong agent for this dispatch"])
        self.assertEqual(self.dlist()["items"][0]["status"], "assigned")

    def test_non_owner_cannot_assign_and_a_forged_assign_is_ignored(self):
        cap = self.capture()
        self.assertRefused(self.assign(cap, principal="claude"), "service",
                           rule="svc.not-owner")
        # declare the kinds through a legitimate owner assignment, so the
        # forged act below reaches the kernel's record-only path
        legit = self.assign(cap, agent="codex")["act"]["act_digest"]
        raw = service.build_act("dispatch.assign", "claude", self.board,
                                [cap], {"type": "void"}, {"for": "claude"})
        self.assertEqual(self.w.call("/api/writer/submit", {
            "envelope": service.envelope(
                "dispatch.assign", self.board, "claude", "raw-self-assign",
                raw, {}, None)})["status"], "accepted")
        listed = self.dlist()
        self.assertEqual([i["digest"] for i in listed["items"]], [legit])
        self.assertEqual([i["reason"] for i in listed["ignored"]],
                         ["assigner is not the board owner"])

    def test_agent_must_be_named_and_admitted(self):
        cap = self.capture()
        self.assertRefused(self.assign(cap, agent="mallory"), "service",
                           rule="svc.agent-unnamed")
        self.assertRefused(self.assign(cap, agent="morgen"), "service",
                           rule="svc.agent-unnamed")

    def test_agent_cannot_review_even_through_the_kernel(self):
        cap = self.capture()
        d = self.assign(cap)["act"]["act_digest"]
        rd = self.ret(d)["act"]["act_digest"]
        r = self.review("accept", rd, principal="claude")
        self.assertRefused(r, "service", rule="svc.not-owner")
        raw = service.build_act("review.accept", "claude", self.board, [rd],
                                {"type": "text", "value": "self-approve"})
        out = self.w.call("/api/writer/submit", {"envelope": service.envelope(
            "review.accept", self.board, "claude", "raw-self-review", raw,
            {}, None)})
        self.assertEqual((out["status"], out["code"]), ("refused", 702), out)

    # -- review rules -------------------------------------------------
    def test_review_of_unreturned_dispatch_is_refused(self):
        cap = self.capture()
        d = self.assign(cap)["act"]["act_digest"]
        n = len(self.acts())
        for which in ("accept", "refuse"):
            self.assertRefused(self.review(which, d), "service",
                               rule="svc.dispatch-unreturned")
        self.assertEqual(len(self.acts()), n)

    def test_join_needs_the_latest_review_to_be_an_accept(self):
        cap = self.capture()
        d = self.assign(cap)["act"]["act_digest"]
        rd = self.ret(d)["act"]["act_digest"]
        vr = self.review("refuse", rd, "no")["act"]["act_digest"]
        self.assertRefused(self.join(rd, vr), "service",
                           rule="svc.review-required")
        va = self.review("accept", rd, "yes now")["act"]["act_digest"]
        self.assertRefused(self.join(rd, vr), "service",
                           rule="svc.review-required")  # stale refuse cited
        self.assertAccepted(self.join(rd, va))

    def test_join_cannot_cite_an_accept_that_a_later_refuse_superseded(self):
        cap = self.capture()
        d = self.assign(cap)["act"]["act_digest"]
        rd = self.ret(d)["act"]["act_digest"]
        v1 = self.review("accept", rd, "accept once")["act"]["act_digest"]
        self.assertAccepted(self.review("refuse", rd, "changed my mind"))
        self.assertEqual(self.dlist()["items"][0]["status"], "returned")
        self.assertRefused(self.join(rd, v1), "service",
                           rule="svc.review-required")

    def test_joined_is_once(self):
        cap = self.capture()
        d = self.assign(cap)["act"]["act_digest"]
        rd = self.ret(d)["act"]["act_digest"]
        vd = self.review("accept", rd)["act"]["act_digest"]
        self.assertAccepted(self.join(rd, vd))
        self.assertRefused(self.join(rd, vd), "service",
                           rule="svc.already-joined")
        self.assertRefused(self.review("refuse", rd, "late"), "service",
                           rule="svc.already-joined")

    def test_identical_redispatch_is_the_kernels_611(self):
        cap = self.capture()
        self.assertAccepted(self.assign(cap))
        r = self.assign(cap)  # different request key, identical act
        self.assertEqual((r["act"]["layer"], r["act"]["code"]),
                         ("kernel", 611), r)

    # -- idempotency ------------------------------------------------------
    def test_duplicate_request_key_is_idempotent(self):
        cap = self.capture()
        d = self.assign(cap)["act"]["act_digest"]
        first = self.ret(d, request_key="same")
        again = self.ret(d, request_key="same")
        self.assertEqual(first["status"], "accepted")
        self.assertEqual(again["status"], "accepted")
        self.assertTrue(again["act"]["replayed"])
        self.assertEqual(first["act"]["act_digest"],
                         again["act"]["act_digest"])
        self.assertEqual([f["replayed"] for f in again["facets"]],
                         [True] * 3)
        self.assertEqual([f["replayed"] for f in first["facets"]],
                         [False] * 3)
        returns = [a for a in self.acts() if a["envelope"]["bridge"]["id"]
                   == "bridge/returns-submit/1"]
        self.assertEqual(len(returns), 1)

    def test_changed_payload_same_key_is_a_conflict_and_writes_nothing(self):
        cap = self.capture()
        d = self.assign(cap)["act"]["act_digest"]
        self.assertAccepted(self.ret(d, request_key="k1", text="one"))
        n = len(self.acts())
        r = self.ret(d, request_key="k1", text="two")
        self.assertEqual(r["status"], "refused", r)
        self.assertEqual((r["act"]["layer"], r["act"]["rule"]),
                         ("writer-census", "conflict"), r)
        self.assertEqual(len(self.acts()), n)
        # a different ingress caller is a different key space
        self.assertAccepted(self.ret(d, request_key="k1", text="two",
                                     ingress="other"))

    # -- unknown and reconcile --------------------------------------------
    def test_backend_down_is_unknown_then_reconciles_once(self):
        cap = self.capture()
        d = self.assign(cap)["act"]["act_digest"]
        self.w.stop()
        try:
            r = self.ret(d, request_key="reconcile-1")
            self.assertEqual(r["status"], "unknown", r)
            self.assertIn("reconcile", r)
            self.assertEqual(self.dlist()["status"], "unknown")
        finally:
            self.w.start()
        n_before = len(self.acts())
        r = self.ret(d, request_key="reconcile-1")
        self.assertAccepted(r)
        self.assertEqual(len(self.acts()), n_before + 4)
        r2 = self.ret(d, request_key="reconcile-1")
        self.assertTrue(r2["act"]["replayed"])
        self.assertEqual(len(self.acts()), n_before + 4)

    def test_lost_response_after_append_is_unknown_then_found_in_log(self):
        cap = self.capture()
        d = self.assign(cap)["act"]["act_digest"]
        real_call, lost = self.w.call, []

        def lossy(path, body):
            reply = real_call(path, body)
            if path == "/api/writer/submit" and not lost and \
                    body["envelope"]["request_key"].endswith(":act") and \
                    "returns-submit" in body["envelope"]["request_key"]:
                lost.append(1)  # the act landed; we never hear back
                raise BackendUnavailable("response lost")
            return reply
        n_before = len(self.acts())
        r = self.ret(d, call=lossy, request_key="lost-1")
        self.assertEqual(r["status"], "unknown", r)
        self.assertEqual(len(self.acts()), n_before + 1)  # it did land
        r = self.ret(d, request_key="lost-1")  # caller reconciles
        self.assertAccepted(r)
        self.assertTrue(r["act"]["replayed"])
        self.assertEqual(len([a for a in self.acts() if a["envelope"][
            "bridge"]["id"] == "bridge/returns-submit/1"]), 1)

    # -- facets ---------------------------------------------------------
    def test_facet_refusal_is_partial_and_the_act_stands(self):
        board = self.board + "-nofacet"
        self.w.call("/api/writer/provision", {"board": board,
                                              "owner": "morgen"})
        # a board whose opening declares the four kinds but not
        # facet-assertion: provisioning declares it, so build by hand
        board = self.board + "-hand"
        genesis = {"kind": "genesis", "c": 0, "data": {"kernel": {
            "horizon": "standing-review", "reason_relation": "serves",
            "purpose": "work", "pace": "daily", "suspension_mode":
            "holding", "owner": "morgen", "horizon_deadline": "OPEN",
            "units": {k: "assertion" for k in
                      ("dispatch", "return", "review", "join", "capture")},
            "owner_grant": {"actions": ["OPEN"], "placement": "OPEN",
                            "scope": {"counterparty": "OPEN",
                                      "kind": "OPEN", "boundary": board,
                                      "uses": "OPEN", "expiry": "OPEN"}}},
            "bridge": {}, "provenance": {}}}
        admit = {"kind": "admit", "c": 8, "data": {"kernel": {
            "member": "claude", "member_consent": True},
            "bridge": {}, "provenance": {}}}
        for i, act in enumerate((genesis, admit)):
            r = self.w.call("/api/writer/submit", {"envelope": {
                "request_key": f"h{i}", "board": board,
                "principal": "morgen", "recorder": "morgen",
                "operator_stance": "operator", "act": act}})
            self.assertEqual(r["status"], "accepted", r)
        cap = {"kind": "act", "c": 66, "phase": "instant",
               "stratum": "reported", "s": "morgen", "o": board,
               "k": "capture", "m": {"type": "text", "value": "q"},
               "src": "questions-capture",
               "data": {"kernel": {}, "bridge": {}, "provenance": {}}}
        r = self.w.call("/api/writer/submit", {"envelope": {
            "request_key": "h-cap", "board": board, "principal": "morgen",
            "recorder": "morgen", "operator_stance": "operator",
            "bridge": {"id": "bridge/questions-capture/1"}, "act": cap}})
        self.assertEqual(r["status"], "accepted", r)
        out = self.req("/api/dispatch/assign", board=board,
                       capture_digest=r["act_digest"], agent="claude",
                       principal="morgen", request_key="facet-partial")
        self.assertEqual(out["status"], "partial", out)
        self.assertEqual(out["act"]["status"], "accepted")
        self.assertEqual([(f["status"], f.get("code"))
                          for f in out["facets"]],
                         [("refused", 712)] * 3, out)
        listed = self.req("/api/dispatch/list", board=board)
        self.assertEqual(listed["items"][0]["status"], "assigned")
        self.assertEqual(listed["items"][0]["facets"], {})

    def test_bad_facet_values_refuse_before_anything_is_written(self):
        cap = self.capture()
        n = len(self.acts())
        for kw in ({"sensitivity": "secret"}, {"topic": "nonsense"}):
            self.assertRefused(self.assign(cap, **kw), "service",
                               rule="svc.facet-undeclared")
        self.assertEqual(len(self.acts()), n)

    def test_facets_are_separate_acts_citing_the_main_act_digest(self):
        cap = self.capture()
        a = self.assign(cap, sensitivity="internal", topic="review")
        main = a["act"]["act_digest"]
        facet_acts = [x for x in self.acts() if x["envelope"]["bridge"][
            "id"] == service.FACET_BRIDGE]
        self.assertEqual(len(facet_acts), 3)
        for rec in facet_acts:
            self.assertEqual(rec["envelope"]["act"]["cites"],
                             [main.removeprefix("sha256:")])
            self.assertNotEqual(rec["act_digest"], main)
        self.assertEqual(self.dlist()["items"][0]["facets"],
                         {"topic": "review", "service": "dispatch",
                          "sensitivity": "internal"})

    def raw_facet(self, principal, target, value, key,
                  facet="sensitivity"):
        act = service.facet_act(self.board, principal, target, facet, value)
        env = service.envelope("returns.submit", self.board, principal, key,
                               act, {}, None)
        env["bridge"] = {"id": service.FACET_BRIDGE}
        return self.w.call("/api/writer/submit", {"envelope": env})

    def test_agent_cannot_override_the_owners_facet_or_facet_a_stranger(self):
        cap = self.capture()
        d = self.assign(cap)["act"]["act_digest"]
        rd = self.ret(d)["act"]["act_digest"]
        item = lambda: self.rlist(digest=rd)["items"][0]  # noqa: E731
        self.assertEqual(item()["facets"]["sensitivity"], "private")
        self.assertEqual(self.raw_facet("morgen", rd, "internal",
                                        "f-owner")["status"], "accepted")
        self.assertEqual(item()["facets"]["sensitivity"], "internal")
        # the kernel accepts the agent's own later assertion (record-only);
        # the fold refuses to let it undo the owner's value
        self.assertEqual(self.raw_facet("claude", rd, "public",
                                        "f-agent")["status"], "accepted")
        self.assertEqual(item()["facets"]["sensitivity"], "internal")
        # another agent asserting on claude's return is a third party
        self.assertEqual(self.raw_facet("codex", rd, "public", "f-codex",
                                        facet="topic")["status"], "accepted")
        self.assertEqual(item()["facets"]["topic"], "dispatch")
        reasons = sorted(i["reason"] for i in self.rlist()["ignored"])
        self.assertEqual(reasons, [
            "facet asserted by a third party",
            "non-owner cannot override the owner's facet value"])

    def test_registered_data_buckets_are_closed(self):
        cap = self.capture()
        d = self.assign(cap)["act"]["act_digest"]
        rec = [x for x in self.acts() if x["act_digest"] == d][0]
        self.assertEqual(set(rec["envelope"]["act"]["data"]),
                         {"kernel", "bridge", "provenance"})
        self.assertEqual(rec["envelope"]["act"]["data"]["kernel"], {})

    # -- request shape -------------------------------------------------
    def test_request_shape_refusals(self):
        cap = self.capture()
        self.assertRefused(self.req("/api/dispatch/assign",
                                    capture_digest=cap, agent="claude",
                                    principal="morgen"),
                           "service", rule="svc.field-missing")
        # principal is never defaulted to the owner (absence is no wildcard)
        self.assertRefused(self.req("/api/dispatch/assign",
                                    capture_digest=cap, agent="claude",
                                    request_key="np"),
                           "service", rule="svc.field-missing")
        self.assertRefused(self.assign(cap, bogus=1), "service",
                           rule="svc.field-undeclared")
        self.assertRefused(self.assign(cap, request_key="a b"), "service",
                           rule="svc.field-invalid")
        self.assertRefused(self.req("/api/dispatch/assign", board="../x",
                                    capture_digest=cap, agent="claude",
                                    principal="morgen",
                                    request_key="r"), "service",
                           rule="svc.board-invalid")
        self.assertRefused(self.req("/api/dispatch/assign", board="nope",
                                    capture_digest=cap, agent="claude",
                                    principal="morgen",
                                    request_key="r"), "service",
                           rule="svc.board-unknown")

    def test_list_filters(self):
        cap = self.capture()
        self.assign(cap, agent="claude")
        cap2 = self.capture("second question")
        self.assign(cap2, agent="muse")
        self.assertEqual(self.dlist(agent="muse")["count"], 1)
        self.assertEqual(self.dlist(status="returned")["count"], 0)
        self.assertEqual(self.dlist(status="assigned")["count"], 2)
        self.assertEqual(self.dlist(sensitivity="private")["count"], 2)
        self.assertEqual(self.dlist(sensitivity="public")["count"], 0)


if __name__ == "__main__":
    unittest.main()
