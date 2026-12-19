"""Real-Writer proof. Needs STREAM_REPO; skips loudly without it."""
import os, pathlib, sys, tempfile, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "provider"))
from tracking import Tracking
from writer_log import WriterLog
STREAM_REPO = os.environ.get("STREAM_REPO")

@unittest.skipUnless(STREAM_REPO, "STREAM_REPO not set: real-Writer proof skipped")
class RealWriter(unittest.TestCase):
    def setUp(self):
        app = pathlib.Path(STREAM_REPO) / "kernel/v0.1c/app"
        sys.path.insert(0, str(app))
        import writer_boundary, gen2_adapter, provision_service, logger_service
        self.logger = logger_service
        self.tmp = tempfile.TemporaryDirectory()
        ws = pathlib.Path(self.tmp.name)
        self.writer = writer_boundary.Writer(ws / ".writer", gen2_adapter.judge,
                                             canonicalize=gen2_adapter.canonical_act)
        self.assertEqual(provision_service.provision(self.writer)["status"], "accepted")
        self.log = WriterLog(self.writer)
        self.log.ensure_kinds(kinds=("decision", "route"))
        self.svc = Tracking(self.log)
    def note(self, text, sens, key):
        r = self.logger.capture(self.writer, board="babb-work", principal="morgen",
            text=text, topic="tracking", sensitivity=sens, request_key=key)
        self.assertEqual(r["status"], "accepted", r)
        return r["capture"]["act_digest"]
    def test_decide_real_chain_and_private(self):
        src = self.note("decide me", "public", "note-1")
        body = {"principal": "morgen", "request_key": "dec-1",
                "subject_digest": src, "verdict": "adopt", "title": "decide me"}
        r = self.svc.decide(body)
        self.assertEqual(r["status"], "accepted", r)
        rec = [x for x in self.log.records() if x.get("act_digest") == r["act_digest"]][0]
        self.assertEqual(rec["envelope"]["act"]["c"], 10)  # ATTEST
        self.assertEqual(rec["envelope"]["act"]["k"], "decision")
        self.assertEqual(rec["position"], r["position"])
        n = len(self.log.records())
        r2 = Tracking(self.log).decide(body)  # fresh instance idempotent
        self.assertEqual(r2["act_digest"], r["act_digest"])
        self.assertEqual(len(self.log.records()), n)
        priv = self.note("secret decision", "private", "note-2")
        rp = self.svc.decide({"principal": "morgen", "request_key": "dec-2",
            "subject_digest": priv, "verdict": "park", "sensitivity": "public"})
        self.assertEqual(rp["status"], "accepted", rp)
        self.assertEqual(rp["sensitivity"], "private")  # caller cannot lower
        self.assertEqual(self.svc.export({"subject_digest": priv})["rule"], "sensitivity")
        ghost = self.svc.decide({"principal": "morgen", "request_key": "dec-3",
            "subject_digest": "sha256:" + "d" * 64, "verdict": "adopt"})
        self.assertEqual(ghost["rule"], "ghost-subject")
        self.assertTrue(self.log.verify().get("ok"))

if __name__ == "__main__": unittest.main()
