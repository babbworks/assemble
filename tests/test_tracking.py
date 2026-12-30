import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "provider"))
from tracking import Tracking, MemoryLog, handle

SRC = "sha256:" + "a" * 64
PRIV = "sha256:" + "b" * 64

class TrackingSynthetic(unittest.TestCase):
    def setUp(self):
        self.log = MemoryLog()
        self.log.seed_act(SRC, {"op": "genero.route", "source_digest": SRC,
            "lane": "claude", "title": "public work", "sensitivity": "public"})
        self.log.seed_act(PRIV, {"op": "genero.route", "source_digest": PRIV,
            "lane": "codex", "title": "secret work", "sensitivity": "private"})
        self.svc = Tracking(self.log)
    def test_derived_fold_and_awaiting(self):
        r = self.svc.list_items({})
        self.assertTrue(r["derived"]); self.assertEqual(r["count"], 2)
        self.assertEqual(self.svc.awaiting({})["count"], 2)
    def test_private_redacted_and_export_refuses(self):
        items = {i["subject_digest"]: i for i in self.svc.list_items({})["items"]}
        self.assertIsNone(items[PRIV]["title"]); self.assertTrue(items[PRIV]["redacted"])
        claimed = {i["subject_digest"]: i for i in
                   self.svc.list_items({"viewer_is_owner": True})["items"]}
        self.assertIsNone(claimed[PRIV]["title"])
        self.assertTrue(claimed[PRIV]["redacted"])
        self.assertEqual(self.svc.export({"subject_digest": PRIV})["rule"], "sensitivity")
        self.assertEqual(self.svc.export({"subject_digest": SRC})["status"], "accepted")
    def test_decide_idempotent_conflict_ghost_verdict(self):
        body = {"principal": "morgen", "request_key": "d1",
                "subject_digest": SRC, "verdict": "adopt"}
        r = self.svc.decide(body); self.assertEqual(r["status"], "accepted")
        self.assertEqual(self.svc.decide(body), r)
        self.assertEqual(self.svc.decide({**body, "verdict": "reject"})["rule"],
                         "idempotency-conflict")
        self.assertEqual(self.svc.decide({"principal": "morgen", "request_key": "d2",
            "subject_digest": "sha256:" + "c" * 64, "verdict": "adopt"})["rule"],
            "ghost-subject")
        self.assertEqual(self.svc.decide({"principal": "morgen", "request_key": "d3",
            "subject_digest": SRC, "verdict": "maybe"})["rule"], "undeclared-verdict")
        item = self.svc.item({"subject_digest": SRC})["item"]
        self.assertEqual(item["decision"], "adopt"); self.assertEqual(item["state"], "decided")
        self.assertEqual(self.svc.awaiting({})["count"], 1)
    def test_routes(self):
        self.assertEqual(handle("/api/tracking/list", {}, self.svc)["count"], 2)
        self.assertEqual(handle("/api/tracking/nope", {}, self.svc)["status"], "refused")

if __name__ == "__main__": unittest.main()
