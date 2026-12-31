"""The question bank against the real Stream Writer. Demo data only."""
import hashlib
import os
import pathlib
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import support  # noqa: E402
import provider  # noqa: E402

ROOT = os.environ.get("STREAM_REPO")
READS = ("list", "get", "groups", "duplicates")


@unittest.skipUnless(ROOT, "needs STREAM_REPO")
class Bank(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.w = support.RealWriter(pathlib.Path(ROOT)).start()

    @classmethod
    def tearDownClass(cls):
        cls.w.stop()

    def setUp(self):
        self.board = "bank-" + hashlib.sha256(self.id().encode()).hexdigest()[:8]
        r = self.w.call("/api/writer/provision", {
            "board": self.board, "owner": "morgen", "members": ["claude"]})
        self.assertEqual(r["status"], "accepted", r)
        self.n = 0

    def req(self, operation, service="bank", **body):
        body.setdefault("board", self.board)
        body.setdefault("viewer_envelope",
                        self.w.viewer_envelope(body["board"]))
        if operation not in READS:
            self.n += 1
            body.setdefault("request_key", f"k{self.n}")
            body.setdefault("principal", "morgen")
            body.setdefault("declare_kinds", True)
        return provider.handle(
            {"path": f"/api/{service}/{operation}", "body": body},
            backend=self.w.call)

    def ok(self, operation, **body):
        r = self.req(operation, **body)
        self.assertIn(r["status"], ("accepted", "read"), r)
        return r

    def add(self, text, **kw):
        return self.ok("add", text=text, **kw)["question"]

    def items(self, **kw):
        return {q["id"]: q for q in self.ok("list", **kw)["items"]}

    def rule(self, operation, **body):
        r = self.req(operation, **body)
        self.assertEqual(r["status"], "refused", r)
        return r["rule"]

    def test_wording_alone_is_a_private_draft(self):
        q = self.add("Who is the customer?")
        item = self.items()[q]
        self.assertEqual(
            (item["text"], item["answer"], item["state"], item["sensitivity"]),
            ("Who is the customer?", None, "draft", "private"))
        self.assertEqual(self.ok("get", question=q)["item"]["id"], q)
        self.assertEqual(self.rule("add", text="x" * 801), "bank.text")

    def test_a_retry_adds_one(self):
        a = self.add("Where is it?", request_key="once")
        self.assertEqual(self.add("Where is it?", request_key="once"), a)
        self.assertEqual(len(self.items()), 1)

    def test_others_and_nonsense_on_the_bridge_change_nothing(self):
        def stray(by, record, key):
            env = {"request_key": key, "board": self.board, "principal": by,
                   "recorder": by, "operator_stance": "operator",
                   "scope_pin": {"board": self.board, "service": "bank"},
                   "bridge": {"id": "bridge/bank-add/1"}, "facets": {},
                   "act": {"kind": "act", "c": 74, "phase": "instant",
                           "stratum": "reported", "s": by, "o": self.board,
                           "k": "bank", "src": "bank",
                           "m": {"type": "text", "value": "Forged?"},
                           "data": {"kernel": {"bank": record},
                                    "bridge": {}, "provenance": {}}}}
            r = self.w.call("/api/writer/submit",
                            {"board": self.board, "envelope": env})
            self.assertEqual(r["status"], "accepted", r)
        self.add("Real?")
        stray("claude", {"sensitivity": "private"}, "s1")
        stray("morgen", {"choices": {"no": 1}, "answer": ["x"]}, "s2")
        self.assertEqual([q["text"] for q in self.items().values()], ["Real?"])

    def test_each_kind_of_answer(self):
        for kind, more in (("text", {}), ("number", {}), ("datetime", {}),
                           ("file", {}), ("choice", {"choices": ["Yes"]}),
                           ("thing", {"thing_kind": "place"})):
            q = self.add(f"A {kind} one?", answer=kind, **more)
            item = self.items()[q]
            self.assertEqual((item["answer"], item["state"]), (kind, "ready"))
        q = self.add("Later?")
        self.ok("answer_kind", question=q, answer="choice",
                choices=["Friday", "Monday"])
        self.assertEqual(self.items()[q]["choices"], ["Friday", "Monday"])
        self.assertEqual(self.rule("add", text="?", answer="choice"),
                         "bank.choices")
        self.assertEqual(self.rule("add", text="?", answer="thing",
                                   thing_kind="nope"), "bank.thing-kind")
        self.assertEqual(self.rule("add", text="?", answer="maybe"),
                         "bank.answer")

    def test_new_wording_is_a_new_question_and_the_old_stays(self):
        old = self.add("When?", answer="datetime")
        new = self.ok("revise", question=old, text="By when?")["question"]
        self.assertNotEqual(new, old)
        self.assertEqual(list(self.items()), [new])
        every = self.items(all=True)
        self.assertEqual((every[old]["text"], every[old]["replaced_by"]),
                         ("When?", new))
        self.assertEqual((every[new]["replaces"], every[new]["answer"]),
                         (old, "datetime"))
        self.assertEqual(self.rule("revise", question=old, text="Again?"),
                         "bank.not-current")
        self.ok("retire", question=new, reason="not asked")
        self.assertEqual(self.items(), {})
        self.assertEqual(self.items(all=True)[new]["state"], "retired")
        self.assertEqual(self.rule("revise", question=new, text="Again?"),
                         "bank.not-current")

    def test_groups_keep_order_and_say_when_stale(self):
        a, b = self.add("Who?"), self.add("Where?")
        g = self.ok("group", name="The basics", questions=[b, a])["group"]
        item, = self.ok("groups")["items"]
        self.assertEqual((item["id"], item["name"], item["questions"],
                          item["stale"]), (g, "The basics", [b, a], []))
        for bad in ([a, a], ["sha256:" + "0" * 64], []):
            self.assertIn(self.rule("group", name="x", questions=bad),
                          ("bank.member", "bank.field-missing"))
        self.ok("retire", question=a, reason="gone")
        self.assertEqual(self.ok("groups")["items"][0]["stale"], [a])
        self.assertEqual(self.rule("regroup", group=g, questions=[a]),
                         "bank.member")
        self.ok("regroup", group=g, questions=[b])
        self.assertEqual(self.ok("groups")["items"][0]["stale"], [])

    def test_near_duplicates_are_reported_not_merged(self):
        a = self.add("Who is the customer?")
        b = self.add("Who is the customer")
        c = self.add("Who is the customers?")
        d = self.add("Who was our last customer?")
        gone = self.add("Who is the customer?")
        self.ok("retire", question=gone, reason="copy")
        found = {frozenset((r["a"], r["b"])): r["level"]
                 for r in self.ok("duplicates")["items"]}
        self.assertEqual(found[frozenset((a, b))], "same")
        self.assertEqual(found[frozenset((a, c))], "near")
        self.assertEqual(found[frozenset((a, d))], "weak")
        self.assertFalse(any(gone in pair for pair in found))
        self.assertEqual(len(self.items()), 4)

    def dispatch(self, q, key):
        return provider.handle({"path": "/api/dispatch/assign", "body": {
            "board": self.board, "principal": "morgen", "agent": "claude",
            "capture_digest": q, "request_key": key,
            "declare_kinds": True,
            "viewer_envelope": self.w.viewer_envelope(self.board)}},
            backend=self.w.call)

    def test_a_bank_question_goes_straight_to_dispatch(self):
        q = self.add("Which firms make this here?")
        r = self.dispatch(q, "d1")
        self.assertEqual(r["status"], "accepted", r)
        old = self.add("Old wording?")
        new = self.ok("revise", question=old, text="New wording?")["question"]
        self.assertEqual(self.dispatch(old, "d2")["rule"], "svc.not-a-capture")
        self.assertEqual(self.dispatch(new, "d3")["status"], "accepted")
        self.ok("retire", question=new, reason="done")
        self.assertEqual(self.dispatch(new, "d4")["rule"], "svc.not-a-capture")

    def test_a_bank_question_can_be_bundled(self):
        q = self.add("Which firms closed this year?")
        r = self.req("bundle", service="preparation", purpose="Demo",
                     outcomes="A list",
                     questions=[{"question": q, "framing": "Demo only"}])
        self.assertEqual(r["status"], "accepted", r)

    def test_a_members_malformed_record_does_not_stop_dispatch(self):
        q = self.add("Still readable?")
        for key, bridge, kernel in (
                ("m1", "bank-retire", {"kernel": "not a record"}),
                ("m2", "bank-revise", {"bank": ["no"]})):
            env = {"request_key": key, "board": self.board,
                   "principal": "claude", "recorder": "claude",
                   "operator_stance": "operator",
                   "scope_pin": {"board": self.board, "service": "bank"},
                   "bridge": {"id": f"bridge/{bridge}/1"}, "facets": {},
                   "act": {"kind": "act", "c": 74, "phase": "instant",
                           "stratum": "reported", "s": "claude",
                           "o": self.board, "k": "bank", "src": "bank",
                           "m": {"type": "text", "value": "x"},
                           "data": {"kernel": kernel, "bridge": {},
                                    "provenance": {}}}}
            self.add(f"kind declared {key}?")
            r = self.w.call("/api/writer/submit",
                            {"board": self.board, "envelope": env})
            self.assertEqual(r["status"], "accepted", r)
        r = self.dispatch(q, "d9")
        self.assertEqual(r["status"], "accepted", r)

    def test_every_operation_can_be_discovered(self):
        out = provider.handle({"path": "/api/catalog/list", "body": {}})
        self.assertEqual(out["status"], "read", out)
        ops = {o["operation"]: o for o in out["items"]}
        self.assertEqual({"/api/" + name for name in ops},
                         provider.ALLOWED)
        self.assertEqual(ops["bank/add"]["required"], ["text"])
        self.assertIn("choices", ops["bank/add"]["optional"])
        self.assertEqual((ops["bank/add"]["writes"], ops["bank/list"]["writes"],
                          ops["records/create"]["writes"],
                          ops["genero/route"]["writes"],
                          ops["genero/list"]["writes"]),
                         (True, False, True, True, False))


if __name__ == "__main__":
    unittest.main()
