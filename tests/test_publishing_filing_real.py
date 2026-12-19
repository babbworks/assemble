"""Real-Writer proof: provisioned board, gen-spec-2 judged acts.

Needs STREAM_REPO pointing at a Stream checkout (kernel/v0.1c/app +
design/gen-spec-2-reference-pack). Skips loudly without it.
"""
import os, pathlib, sys, tempfile, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "provider"))
from publishing import PublishingFiling, LocalFolderAdapter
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
        self.writer = writer_boundary.Writer(
            ws / ".writer", gen2_adapter.judge,
            canonicalize=gen2_adapter.canonical_act)
        r = provision_service.provision(self.writer)
        self.assertEqual(r["status"], "accepted")
        self.log = WriterLog(self.writer)
        self.declare = self.log.ensure_kinds()
        self.dest = ws / "dest"
        self.svc = PublishingFiling(
            self.log, {"local-folder": LocalFolderAdapter(self.dest)})

    def note(self, text, sensitivity, key):
        r = self.logger.capture(
            self.writer, board="babb-work", principal="morgen", text=text,
            topic="publishing", sensitivity=sensitivity, request_key=key)
        self.assertEqual(r["status"], "accepted", r)
        return r["capture"]["act_digest"]

    def test_kinds_declared_and_idempotent(self):
        self.assertEqual(len(self.declare), 2)
        self.assertTrue(all(r["status"] == "accepted" for r in self.declare))
        self.assertEqual(self.log.ensure_kinds(), [])
        self.assertTrue({"publication", "filing"} <= self.log.declared_kinds())

    def test_publish_file_retract_loop_real(self):
        src = self.note("hello public world", "public", "note-pub")
        body = {"principal": "morgen", "request_key": "pub1",
                "source_digest": src, "destination": "local-folder",
                "title": "hello"}
        r = self.svc.publish(body)  # sensitivity+material from log fold
        self.assertEqual(r["status"], "accepted", r)
        self.assertTrue(r["act_digest"].startswith("sha256:"))
        self.assertEqual(len(list(self.dest.glob("*.md"))), 1)
        self.assertEqual((self.dest / f"{r['external_id']}.md").read_text(),
                         "hello public world")
        # receipt position agrees with log record
        rec = [x for x in self.log.records()
               if x.get("act_digest") == r["act_digest"]][0]
        self.assertEqual(rec["position"], r["position"])
        self.assertEqual(rec["envelope"]["act"]["c"], 10)  # ATTEST
        # idempotent retry: same receipt, no second act/write
        n = len(self.log.records())
        self.assertEqual(self.svc.publish(body), r)
        self.assertEqual(len(self.log.records()), n)
        # fresh service instance retry resolves via Writer receipt
        svc2 = PublishingFiling(self.log,
                                {"local-folder": LocalFolderAdapter(self.dest)})
        r2 = svc2.publish(body)
        self.assertEqual(r2["act_digest"], r["act_digest"])
        self.assertEqual(len(list(self.dest.glob("*.md"))), 1)
        # filing + move
        f = self.svc.file({"principal": "morgen", "request_key": "f1",
                           "source_digest": src, "collection": "notes"})
        self.assertEqual(f["status"], "accepted", f)
        m = self.svc.move({"principal": "morgen", "request_key": "f2",
                           "filing_digest": f["act_digest"],
                           "to_collection": "archive"})
        self.assertEqual(m["status"], "accepted", m)
        self.assertEqual(self.svc.list_filings()[0]["collection"], "archive")
        # retract DISPUTE c11
        rr = self.svc.retract({"principal": "morgen", "request_key": "r1",
                               "publication_digest": r["act_digest"],
                               "reason": "oops"})
        self.assertEqual(rr["status"], "accepted", rr)
        self.assertEqual(rr["destination_state"], "removed")
        self.assertEqual(self.svc.list_publications()[0]["status"],
                         "retracted")
        v = self.log.verify()
        self.assertTrue(v.get("ok"), v)

    def test_private_and_ghost_refuse_before_destination(self):
        src = self.note("secret", "private", "note-priv")
        r = self.svc.publish({"principal": "morgen", "request_key": "pub-priv",
                              "source_digest": src,
                              "destination": "local-folder"})
        self.assertEqual(r["rule"], "sensitivity")
        ghost = "sha256:" + "b" * 64
        r = self.svc.publish({"principal": "morgen", "request_key": "pub-ghost",
                              "source_digest": ghost,
                              "destination": "local-folder"}, b"x", "public")
        self.assertEqual(r["rule"], "ghost-source")
        self.assertFalse(self.dest.exists() and list(self.dest.glob("*.md")))

    def test_conflict_changed_payload_real(self):
        src = self.note("conflict material", "public", "note-conf")
        body = {"principal": "morgen", "request_key": "pub-conf",
                "source_digest": src, "destination": "local-folder",
                "title": "a"}
        self.assertEqual(self.svc.publish(body)["status"], "accepted")
        r = self.svc.publish({**body, "title": "changed"})
        self.assertEqual(r["rule"], "idempotency-conflict")
        # fresh instance: Writer itself refuses changed envelope
        svc2 = PublishingFiling(self.log,
                                {"local-folder": LocalFolderAdapter(self.dest)})
        r2 = svc2.publish({**body, "title": "changed-again"})
        self.assertEqual(r2["rule"], "idempotency-conflict")

    def test_long_material_cas_real(self):
        text = "long public material " * 200  # >1024 bytes -> CAS
        src = self.note(text, "public", "note-long")
        r = self.svc.publish({"principal": "morgen", "request_key": "pub-long",
                              "source_digest": src,
                              "destination": "local-folder"})
        self.assertEqual(r["status"], "accepted", r)
        self.assertEqual((self.dest / f"{r['external_id']}.md").read_text(),
                         text)
        self.assertTrue(self.log.verify().get("ok"))


if __name__ == "__main__":
    unittest.main()
