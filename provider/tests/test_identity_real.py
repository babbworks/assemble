"""Verified vs label-only authentication on the Assemble routes, against
the real Writer with a trusted Bonjour operator key. Needs STREAM_REPO.

Uses Stream's own bonjour_identity to sign (the Bonjour-side helper), so
the claims are the real format, bound to the exact envelope the service
planned. No Bonjour code is imported or edited."""
import pathlib
import sys
import time
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import support  # noqa: E402
from provider import handle  # noqa: E402
import service  # noqa: E402

ROOT = support.stream_repo()
SEED = bytes([7]) * 32


@unittest.skipUnless(ROOT, "needs STREAM_REPO")
class Identity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(ROOT / "kernel/v0.1c/app"))
        import bonjour_identity as bi
        cls.bi = bi
        cls.w = support.RealWriter(ROOT, {
            "STREAM_BONJOUR_TRUSTED_KEYS":
                f"morgen={bi.public_key_hex(SEED)}"}).start()

    @classmethod
    def tearDownClass(cls):
        cls.w.cleanup()

    def setUp(self):
        self.board = "id-" + str(id(self))[-6:]
        r = self.w.call("/api/writer/provision",
                        {"board": self.board, "owner": "morgen"})
        self.assertEqual(r["status"], "accepted", r)
        self.cap = self.w.call("/api/questions/capture", {
            "board": self.board, "principal": "morgen", "text": "q",
            "request_key": "c", "topic": "stream"})["capture"]["act_digest"]
        self.n = 0

    def req(self, path, **body):
        body.setdefault("board", self.board)
        body.setdefault("viewer_envelope",
                        self.w.viewer_envelope(body["board"]))
        return handle({"path": path, "body": body}, backend=self.w.call)

    def key(self):
        self.n += 1
        return f"k{self.n}"

    def sign(self, env, agent=None, seed=SEED, operator="morgen"):
        now = int(time.time())
        return self.bi.make_claim(
            env, operator=operator, agent=agent, operator_stance="operator",
            scope_pin=env["scope_pin"], session_id="sess-1",
            issued_at=now - 5, expires_at=now + 600, os_uid=None,
            secret_seed=seed)

    def assign_body(self, **kw):
        return {"capture_digest": self.cap, "agent": "claude",
                "principal": "morgen", "request_key": self.key(),
                "declare_kinds": True, **kw}

    def test_plan_then_signed_call_gives_a_verified_main_act_only(self):
        body = self.assign_body()
        unsigned = self.req("/api/dispatch/assign", **body)
        self.assertEqual(unsigned["act"]["authentication"]["status"],
                         "label-only")
        self.assertEqual({f["authentication"]["status"]
                          for f in unsigned["facets"]}, {"label-only"})

        body = self.assign_body(agent="codex", declare_kinds=False)
        pre_plan = len(self.w.log(self.board))
        plan = self.req("/api/dispatch/assign", plan=True, **body)
        self.assertEqual(plan["status"], "planned", plan)
        self.assertEqual(plan["writes"], "nothing")
        self.assertEqual(len(self.w.log(self.board)), pre_plan)
        self.assertTrue(plan["kernel_preview"]["accepted"], plan)
        self.assertEqual(plan["missing_kinds"], [])
        before = len(self.w.log(self.board))
        claim = self.sign(plan["envelope"])
        out = self.req("/api/dispatch/assign", identity=claim, **body)
        self.assertEqual(out["status"], "accepted", out)
        self.assertEqual(out["act"]["authentication"]["status"], "verified")
        self.assertEqual(out["act"]["authentication"]["operator"], "morgen")
        self.assertEqual({f["authentication"]["status"]
                          for f in out["facets"]}, {"label-only"})
        self.assertEqual(len(self.w.log(self.board)), before + 4)
        listed = self.req("/api/dispatch/list", agent="codex")["items"][0]
        # honest about what a fold can know: the export carries the claim,
        # not its verification
        self.assertEqual(listed["authentication"], "claimed-unverified")

    def test_agent_return_is_verified_under_the_operator_key(self):
        d = self.req("/api/dispatch/assign", **self.assign_body()
                     )["act"]["act_digest"]
        body = {"dispatch_digest": d, "agent": "claude", "text": "answer",
                "request_key": self.key()}
        plan = self.req("/api/returns/submit", plan=True, **body)
        self.assertEqual(plan["envelope"]["principal"], "claude")
        out = self.req("/api/returns/submit",
                       identity=self.sign(plan["envelope"], agent="claude"),
                       **body)
        self.assertEqual(out["act"]["authentication"]["status"], "verified")
        self.assertEqual(out["act"]["authentication"]["agent"], "claude")

    def test_a_claim_for_another_payload_does_not_bind(self):
        self.req("/api/dispatch/assign", **self.assign_body())  # kinds
        body = self.assign_body(agent="codex", declare_kinds=False)
        plan = self.req("/api/dispatch/assign", plan=True, **body)
        claim = self.sign(plan["envelope"])
        tampered = {**body, "agent": "muse"}  # different envelope
        n = len(self.w.log(self.board))
        out = self.req("/api/dispatch/assign", identity=claim, **tampered)
        self.assertEqual(out["status"], "refused", out)
        self.assertEqual(out["act"]["layer"], "writer-census")
        self.assertIn("does not bind", out["act"]["reason"])
        self.assertEqual(len(self.w.log(self.board)), n)

    def test_untrusted_key_refuses_and_writes_nothing(self):
        self.req("/api/dispatch/assign", **self.assign_body())
        body = self.assign_body(agent="codex", declare_kinds=False)
        plan = self.req("/api/dispatch/assign", plan=True, **body)
        claim = self.sign(plan["envelope"], seed=bytes([9]) * 32)
        n = len(self.w.log(self.board))
        out = self.req("/api/dispatch/assign", identity=claim, **body)
        self.assertEqual((out["status"], out["act"]["layer"]),
                         ("refused", "writer-census"), out)
        self.assertEqual(len(self.w.log(self.board)), n)

    def test_plan_surfaces_kernel_preview_without_writing(self):
        body = self.assign_body(declare_kinds=False)
        n = len(self.w.log(self.board))
        plan = self.req("/api/dispatch/assign", plan=True, **body)
        self.assertEqual(plan["status"], "planned")
        # Provisioning declares kinds: preview accepts, none missing.
        self.assertTrue(plan["kernel_preview"]["accepted"], plan)
        self.assertEqual(plan["missing_kinds"], [])
        self.assertEqual(len(self.w.log(self.board)), n)

    def test_plan_surfaces_a_kernel_refusal_without_writing(self):
        # Stream's provisioning now declares our kinds; build a board that
        # does not (genesis units: capture and facet-assertion only)
        board = self.board + "-bare"
        units = {k: "assertion" for k in ("capture", "facet-assertion")}
        genesis = {"kind": "genesis", "c": 0, "data": {"kernel": {
            "horizon": "standing-review", "reason_relation": "serves",
            "purpose": "work", "pace": "daily", "suspension_mode":
            "holding", "owner": "morgen", "horizon_deadline": "OPEN",
            "units": units,
            "owner_grant": {"actions": ["OPEN"], "placement": "OPEN",
                            "scope": {"counterparty": "OPEN",
                                      "kind": "OPEN", "boundary": board,
                                      "uses": "OPEN", "expiry": "OPEN"}}},
            "bridge": {}, "provenance": {}}}
        admit = {"kind": "admit", "c": 8, "data": {"kernel": {
            "member": "claude", "member_consent": True},
            "bridge": {}, "provenance": {}}}
        cap = {"kind": "act", "c": 66, "phase": "instant",
               "stratum": "reported", "s": "morgen", "o": board,
               "k": "capture", "m": {"type": "text", "value": "q"},
               "src": "questions-capture",
               "data": {"kernel": {}, "bridge": {}, "provenance": {}}}
        out = []
        for i, act in enumerate((genesis, admit, cap)):
            out.append(self.w.call("/api/writer/submit", {"envelope": {
                "request_key": f"b{i}", "board": board,
                "principal": "morgen", "recorder": "morgen",
                "operator_stance": "operator",
                "bridge": {"id": "bridge/questions-capture/1"}
                if i == 2 else {"id": "x/1"}, "act": act}}))
        self.assertEqual([o["status"] for o in out], ["accepted"] * 3, out)
        body = {**self.assign_body(declare_kinds=False), "board": board,
                "capture_digest": out[2]["act_digest"]}
        n = len(self.w.log(board))
        plan = self.req("/api/dispatch/assign", plan=True, **body)
        self.assertEqual(plan["status"], "planned", plan)
        self.assertFalse(plan["kernel_preview"]["accepted"])
        self.assertEqual(plan["kernel_preview"]["code"], 712)
        self.assertEqual(plan["missing_kinds"][0], "dispatch")
        self.assertEqual(len(self.w.log(board)), n)

    def test_plan_still_applies_service_rules(self):
        out = self.req("/api/dispatch/assign", plan=True,
                       **self.assign_body(agent="mallory"))
        self.assertEqual((out["status"], out["rule"]),
                         ("refused", "svc.agent-unnamed"))


if __name__ == "__main__":
    unittest.main()
