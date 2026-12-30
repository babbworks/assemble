"""Real-Writer proof: provisioned board, gen-spec-2 judged acts.

Needs STREAM_REPO pointing at a Stream checkout (kernel/v0.1c/app +
design/gen-spec-2-reference-pack). Skips loudly without it.
"""
import os, pathlib, sys, tempfile, time, unittest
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
        import bonjour_identity
        self.logger = logger_service
        # Sensitivity lowering counts only from authorized,
        # identity-verified assertors, so captures here are signed:
        # a test seed whose public key the Writer trusts for morgen.
        self.seed = bytes(range(32))
        self.identity = bonjour_identity
        self.tmp = tempfile.TemporaryDirectory()
        ws = pathlib.Path(self.tmp.name)
        self.writer = writer_boundary.Writer(
            ws / ".writer", gen2_adapter.judge,
            canonicalize=gen2_adapter.canonical_act,
            trusted_identity_keys={
                "morgen": bonjour_identity.public_key_hex(self.seed)})
        r = provision_service.provision(self.writer)
        self.assertEqual(r["status"], "accepted")
        self.log = WriterLog(self.writer)
        self.declare = self.log.ensure_kinds(
            kinds=("publication", "filing"))
        self.dest = ws / "dest"
        self.svc = PublishingFiling(
            self.log, {"local-folder": LocalFolderAdapter(self.dest)})

    def note(self, text, sensitivity, key):
        def sign(env):
            now = int(time.time())
            return self.identity.make_claim(
                env, operator="morgen", agent=None,
                operator_stance="operator",
                scope_pin=env.get("scope_pin") or {},
                session_id="publishing-real-test",
                issued_at=now - 60, expires_at=now + 1800,
                os_uid=None, secret_seed=self.seed)
        r = self.logger.capture(
            self.writer, board="babb-work", principal="morgen", text=text,
            topic="publishing", sensitivity=sensitivity, request_key=key,
            identity_factory=sign)
        self.assertEqual(r["status"], "accepted", r)
        return r["capture"]["act_digest"]

    def test_kinds_declared_and_idempotent(self):
        self.assertEqual(len(self.declare), 2)
        self.assertTrue(all(r["status"] == "accepted" for r in self.declare))
        self.assertEqual(
            self.log.ensure_kinds(kinds=("publication", "filing")), [])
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

    def public(self, key, text):
        src = self.note(text, "public", f"note-{key}")
        return {"principal": "morgen", "request_key": key,
                "source_digest": src, "destination": "local-folder",
                "title": "t"}

    def files(self):
        return list(self.dest.glob("*.md"))

    def publications(self):
        return self.svc.list_publications()

    def fresh(self, adapter=None):
        return PublishingFiling(self.log, {
            "local-folder": adapter or LocalFolderAdapter(self.dest)})

    def test_a_retry_a_second_later_is_the_same_publication(self):
        body = self.public("later", "same words")
        first = self.svc.publish(body)
        time.sleep(1.1)
        again = self.fresh().publish(body)
        self.assertEqual(again["status"], "accepted", again)
        self.assertEqual(again["act_digest"], first["act_digest"])
        self.assertEqual(len(self.publications()), 1)

    def test_a_failed_write_is_already_on_record_and_a_retry_finishes_it(
            self):
        class Full(LocalFolderAdapter):
            def publish(self, material, metadata):
                raise OSError("disk full")
        body = self.public("full", "not yet written")
        r = self.fresh(Full(self.dest)).publish(body)
        self.assertEqual(r["status"], "unknown", r)
        self.assertEqual((len(self.publications()), self.files()), (1, []))
        r = self.fresh().publish(body)
        self.assertEqual(r["status"], "accepted", r)
        self.assertEqual((len(self.publications()), len(self.files())), (1, 1))

    def test_nothing_is_written_when_the_log_cannot_take_it(self):
        body = self.public("nolog", "stays home")
        self.log.append = lambda act: (_ for _ in ()).throw(
            RuntimeError("writer away"))
        with self.assertRaises(RuntimeError):
            self.svc.publish(body)
        self.assertEqual(self.files(), [])

    def test_repeating_a_publish_does_not_undo_a_retraction(self):
        body = self.public("gone", "taken back")
        pub = self.svc.publish(body)["act_digest"]
        self.svc.retract({"principal": "morgen", "request_key": "r-gone",
                          "publication_digest": pub, "reason": "wrong"})
        r = self.fresh().publish(body)
        self.assertEqual((r["status"], r.get("destination_state")),
                         ("accepted", "retracted"), r)
        self.assertEqual(self.files(), [])

    def test_a_retraction_that_failed_is_finished_by_repeating_it(self):
        class Stuck(LocalFolderAdapter):
            def retract(self, external_id, source=None):
                raise OSError("in use")
        pub = self.svc.publish(self.public("stuck", "hard to remove"))
        ask = {"principal": "morgen", "request_key": "r-stuck",
               "publication_digest": pub["act_digest"], "reason": "wrong"}
        r = self.fresh(Stuck(self.dest)).retract(ask)
        self.assertEqual(r["status"], "unknown", r)
        r = self.fresh().retract(ask)
        self.assertEqual((r["status"], r["destination_state"]),
                         ("accepted", "removed"), r)
        self.assertEqual(self.files(), [])

    def retract(self, pub, key, service=None):
        return (service or self.fresh()).retract({
            "principal": "morgen", "request_key": key,
            "publication_digest": pub, "reason": "wrong"})

    def test_a_retraction_during_a_publish_leaves_no_copy(self):
        test = self

        class Raced(LocalFolderAdapter):
            def publish(self, material, metadata):
                pub = test.publications()[0]["act_digest"]
                test.retract(pub, "r-race")
                return super().publish(material, metadata)
        r = self.fresh(Raced(self.dest)).publish(
            self.public("race", "raced words"))
        self.assertEqual(r.get("destination_state"), "retracted", r)
        self.assertEqual(self.files(), [])

    def test_anyone_asking_again_finishes_a_failed_removal(self):
        class Stuck(LocalFolderAdapter):
            def retract(self, external_id, source=None):
                raise OSError("in use")
        pub = self.svc.publish(self.public("hang", "lingering"))["act_digest"]
        self.retract(pub, "r-1", self.fresh(Stuck(self.dest)))
        self.assertEqual(self.publications()[0]["status"],
                         "retraction-pending")
        r = self.retract(pub, "r-2")
        self.assertEqual(r["rule"], "retraction-state", r)
        self.assertEqual(self.files(), [])
        self.assertEqual(self.publications()[0]["status"], "retracted")

    def test_a_missing_destination_records_nothing(self):
        pub = self.svc.publish(self.public("nodest", "kept"))["act_digest"]
        n = len(self.log.records())
        r = self.retract(pub, "r-none", PublishingFiling(self.log, {}))
        self.assertEqual(r["status"], "unknown", r)
        self.assertEqual(len(self.log.records()), n)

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

    def test_label_only_public_note_never_publishes_real(self):
        # Unsigned (label-only) capture claiming public: unverified
        # classification folds to private, publish refuses before
        # any destination contact.
        r = self.logger.capture(
            self.writer, board="babb-work", principal="morgen",
            text="unsigned public claim", topic="publishing",
            sensitivity="public", request_key="note-unsigned")
        self.assertEqual(r["status"], "accepted", r)
        src = r["capture"]["act_digest"]
        self.assertEqual(self.log.sensitivity_of(src), "private")
        r = self.svc.publish({"principal": "morgen",
                              "request_key": "pub-unsigned",
                              "source_digest": src,
                              "destination": "local-folder"})
        self.assertEqual(r["rule"], "sensitivity")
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
