"""Service plumbing against a synthetic in-memory Writer (FakeWriter).

SUPPORTING evidence only: the fake accepts anything well-formed and
judges no law. It exists to reach failure paths the real Writer cannot
be made to produce on demand (lost responses, stale confirms, damaged
journals, poisoned entries). The proof of behaviour is test_loop_real.py.
"""
import base64
import hashlib
import json
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import support  # noqa: E402
import fold  # noqa: E402
import service  # noqa: E402
from backend import BackendUnavailable  # noqa: E402
from provider import handle, ALLOWED  # noqa: E402

B = "synth"


class Synthetic(unittest.TestCase):
    def setUp(self):
        self.w = support.FakeWriter()
        self.w.seed_board(B, kinds=("dispatch", "return", "review", "join",
                                    "facet-assertion", "capture"))
        cap = {"kind": "act", "actor": "morgen", "board": B, "c": 66,
               "cites": [], "data": {}, "declared_o": None, "grant": None,
               "phase": 3, "reason": None, "stratum": "reported",
               "roles": {"s": "morgen", "o": B, "k": "capture",
                         "m": {"type": "text", "value": "q?"},
                         "src": "questions-capture"}}
        canon = json.dumps(cap, sort_keys=True, separators=(",", ":"),
                           ensure_ascii=False).encode()
        self.cap = "sha256:" + hashlib.sha256(canon).hexdigest()
        self.w._log(B).append({"canonical": canon, "digest": self.cap,
                               "env": {"principal": "morgen", "board": B,
                                       "request_key": "cap",
                                       "bridge": {"id":
                                                  "bridge/questions-capture/1"}}})
        self.n = 0

    def req(self, path, call=None, **body):
        body.setdefault("board", B)
        return handle({"path": path, "body": body},
                      backend=call or self.w, cas=None)

    def assign(self, **kw):
        self.n += 1
        kw.setdefault("request_key", f"a{self.n}")
        return self.req("/api/dispatch/assign", capture_digest=self.cap,
                        agent="claude", principal="morgen", **kw)

    # -- routing --------------------------------------------------------
    def test_eight_service_paths_and_no_others_are_routed(self):
        new = {"/api/dispatch/assign", "/api/dispatch/list",
               "/api/returns/submit", "/api/returns/list",
               "/api/review/accept", "/api/review/refuse",
               "/api/review/join", "/api/review/list"}
        self.assertEqual(set(service.ROUTES), new)
        self.assertTrue(new <= ALLOWED)
        self.assertEqual(handle({"path": "/api/review/delete", "body": {}}
                                )["status"], "refused")

    def test_forwarded_path_still_forwards_and_http_refusal_is_not_unknown(
            self):
        seen = []
        out = handle({"path": "/api/writer/status", "body": {"board": B}},
                     backend=lambda p, b: seen.append(p) or {"ok": 1})
        self.assertEqual((out, seen), ({"ok": 1}, ["/api/writer/status"]))
        out = handle({"path": "/api/writer/submit", "body": {}},
                     backend=lambda p, b: {"error": "census",
                                           "_http_status": 400})
        self.assertEqual((out["status"], out["layer"], out["http"]),
                         ("refused", "backend-access", 400))
        def down(p, b):
            raise BackendUnavailable("refused")
        self.assertEqual(handle({"path": "/api/writer/status", "body": {}},
                                backend=down)["status"], "unknown")

    # -- outcomes -------------------------------------------------------
    def test_backend_down_reads_and_writes_are_unknown(self):
        self.w.down = True
        self.assertEqual(self.assign()["status"], "unknown")
        self.assertEqual(self.req("/api/dispatch/list")["status"], "unknown")

    def test_lost_response_main_act_unknown_no_facets_then_reconciles(self):
        self.w.fail_after_append = True
        first = self.assign(request_key="lost")
        self.assertEqual(first["status"], "unknown", first)
        self.assertEqual(first["facets"], [])
        landed = len(self.w._log(B))
        again = self.assign(request_key="lost")
        self.assertEqual(again["status"], "accepted", again)
        self.assertTrue(again["act"]["replayed"])
        # facets were never attempted before, so they are new now
        self.assertEqual(len(self.w._log(B)), landed + 3)

    def test_facet_unknown_is_partial_and_retry_resumes_only_that_facet(self):
        real = self.w
        state = {"hits": 0}

        def flaky(path, body):
            if path == "/api/writer/submit" and \
                    body["envelope"]["request_key"].endswith(
                        "facet:service") and not state["hits"]:
                state["hits"] = 1
                raise BackendUnavailable("blip")
            return real(path, body)
        out = self.req("/api/dispatch/assign", call=flaky,
                       capture_digest=self.cap, agent="claude",
                       principal="morgen", request_key="p1")
        self.assertEqual(out["status"], "partial", out)
        self.assertEqual([f["status"] for f in out["facets"]],
                         ["accepted", "unknown", "accepted"])
        n = len(real._log(B))
        out = self.assign(request_key="p1")
        self.assertEqual(out["status"], "accepted", out)
        self.assertEqual([f["replayed"] for f in out["facets"]],
                         [True, False, True])
        self.assertEqual(len(real._log(B)), n + 1)

    def test_stale_three_times_is_unknown_not_success(self):
        def stale(path, body):
            if path == "/api/writer/submit":
                return {"status": "stale", "request_key": "x"}
            return self.w(path, body)
        out = self.req("/api/dispatch/assign", call=stale,
                       capture_digest=self.cap, agent="claude",
                       principal="morgen", request_key="s1")
        self.assertEqual(out["status"], "unknown", out)

    def test_prior_unknown_receipt_is_resubmitted_by_the_callers_retry(self):
        env_probe = {}
        real = self.w

        def spy(path, body):
            if path == "/api/writer/submit":
                env_probe.setdefault("env", body["envelope"])
            return real(path, body)
        self.req("/api/dispatch/assign", call=spy, capture_digest=self.cap,
                 agent="claude", principal="morgen", request_key="u1")
        # rewrite the main receipt as the Writer would after an uncertain
        # write whose act is NOT in the log
        key = (B, env_probe["env"]["request_key"])
        real._log(B).pop(next(i for i, r in enumerate(real._log(B))
                              if r["env"].get("request_key") == key[1]))
        real.receipts[key] = {**real.receipts[key], "status": "unknown",
                              "position": None, "act_digest": None}
        out = self.assign(request_key="u1")
        self.assertEqual(out["act"]["status"], "accepted", out)

    # -- the fold is total ------------------------------------------------
    def test_damaged_journal_is_unknown_never_a_partial_read(self):
        real = self.w

        def damaged(path, body):
            reply = real(path, body)
            if path == "/api/writer/export-assemble":
                reply = {"acts_log": reply["acts_log"].replace(
                    "COMMIT\t", "COMMIT\t0", 1)}
            return reply
        out = self.req("/api/dispatch/list", call=damaged)
        self.assertEqual(out["status"], "unknown", out)
        self.assertIn("journal failed verification", out["reason"])

    def test_poisoned_entries_are_ignored_not_fatal(self):
        def put(act, bridge, principal="morgen"):
            canon = json.dumps(act, sort_keys=True, separators=(",", ":"),
                               ensure_ascii=False).encode()
            self.w._log(B).append({
                "canonical": canon, "digest": "x", "env": {
                    "principal": principal, "board": B, "request_key": "p",
                    "bridge": {"id": bridge}}})
        base = {"kind": "act", "actor": "morgen", "board": B, "cites": [],
                "data": {}, "phase": 3, "stratum": "reported"}
        put({**base, "c": 74, "roles": {"k": "return", "m": {
            "type": "text", "value": 12345}}}, fold.B_RETURN)
        put({**base, "c": 74, "roles": {"k": "return", "m": {
            "type": "digest", "value": "not-a-digest"}}}, fold.B_RETURN)
        put({**base, "c": 74, "cites": [[1]], "roles": {"k": "x"},
             "data": {"facet_assertion": {"target_digest": ["no"],
                                          "facet": 7, "value": None}}},
            service.FACET_BRIDGE)
        put({**base, "c": 66, "roles": {"m": {"type": "text",
                                              "value": ["x"]}}},
            "bridge/questions-capture/1")
        out = self.req("/api/returns/list")
        self.assertEqual(out["status"], "read", out)
        self.assertEqual(out["count"], 0)
        self.assertGreaterEqual(len(out["ignored"]), 3)

    def test_unreadable_cas_text_degrades_to_a_state(self):
        cas = service.LocalCas(tempfile.mkdtemp())
        digest = cas.put(b"\xff\xfe not utf8 \xff")
        self.assertEqual(fold._material(digest, cas), ("unreadable", None))
        self.assertEqual(fold._material("sha256:" + "0" * 64, cas),
                         ("missing", None))
        self.assertEqual(fold._material(digest, None), ("unchecked", None))

    def test_local_cas_roundtrip_and_corruption(self):
        cas = service.LocalCas(tempfile.mkdtemp())
        d = cas.put("héllo".encode())
        self.assertEqual(cas.get(d).decode(), "héllo")
        cas._path(d).write_bytes(b"tampered")
        self.assertEqual(cas.status(d), "corrupt")
        with self.assertRaises(ValueError):
            cas.get(d)

    def test_returns_text_is_stored_exactly(self):
        d = self.assign()["act"]["act_digest"]
        text = "  keep\tspacing é\n"
        out = self.req("/api/returns/submit", dispatch_digest=d,
                       agent="claude", text=text, request_key="exact")
        self.assertEqual(out["status"], "accepted", out)
        self.assertEqual(self.req("/api/returns/list")["items"][0]["text"],
                         text)

    def test_return_boundary_1024_inline_1025_cas(self):
        d = self.assign()["act"]["act_digest"]
        out = self.req("/api/returns/submit", dispatch_digest=d,
                       agent="claude", text="a" * 1024, request_key="b1")
        self.assertEqual(out["status"], "accepted", out)
        self.assertEqual(self.w.cas, {})  # 1,024 stays inline
        out = self.req("/api/returns/submit", dispatch_digest=d,
                       agent="claude", text="a" * 1025, request_key="b2")
        self.assertEqual(out["status"], "accepted", out)
        self.assertEqual(len(self.w.cas), 1)  # 1,025 went through CAS HTTP
        item = self.req("/api/returns/list")["items"][1]
        self.assertEqual((item["material_state"], item["text"]),
                         ("present-verified", "a" * 1025))

    def test_cas_unreachable_is_unknown_and_writes_no_act(self):
        d = self.assign()["act"]["act_digest"]
        n = len(self.w._log(B))
        self.w.cas_down = True
        out = self.req("/api/returns/submit", dispatch_digest=d,
                       agent="claude", text="b" * 2000, request_key="c1")
        self.assertEqual(out["status"], "unknown", out)
        self.assertEqual(len(self.w._log(B)), n)

    def test_cas_refusal_is_backend_access_and_size_cap_holds(self):
        d = self.assign()["act"]["act_digest"]
        real = self.w

        def forbidden(path, body):
            if path.startswith("/api/writer/cas/"):
                return {"error": "forbidden", "_http_status": 403}
            return real(path, body)
        out = self.req("/api/returns/submit", call=forbidden,
                       dispatch_digest=d, agent="claude", text="b" * 2000,
                       request_key="c2")
        self.assertEqual((out["status"], out["layer"]),
                         ("refused", "backend-access"), out)
        out = self.req("/api/returns/submit", dispatch_digest=d,
                       agent="claude", text="b" * (512 * 1024 + 1),
                       request_key="c3")
        self.assertEqual(out["rule"], "svc.text-too-large")

    def test_lying_cas_is_corrupt_not_trusted(self):
        digest = "sha256:" + "ab" * 32
        cas = service.HttpCas(lambda p, b: {
            "digest": digest, "state": "present-verified", "bytes": 3,
            "text": "not what was hashed"})
        self.assertEqual(cas.read(digest), ("corrupt", None))
        with self.assertRaises(ValueError):
            cas.get(digest)
        liar = service.HttpCas(lambda p, b: {
            "digest": digest, "state": "present-verified"})
        with self.assertRaises(service.CasHttpError):
            liar.put(b"x")


    def test_ids_in_keys_cannot_collide(self):
        for bad in ("a:b", "a b", "", "x" * 121):
            out = self.assign(request_key=bad) if bad else self.req(
                "/api/dispatch/assign", capture_digest=self.cap,
                agent="claude", principal="morgen", request_key="")
            self.assertEqual(out["status"], "refused", (bad, out))


if __name__ == "__main__":
    unittest.main()
