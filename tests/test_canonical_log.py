"""Durability, bridge and cache vectors against the pinned reference kernel."""
import json
import os
import tempfile
import unittest
from unittest import mock

from assemble import bridge
from assemble.journal import IncompleteTail, JournalError, decoded_act, encode
from assemble.material import reference
from assemble.services import Logger, Questions
from assemble.writer import ReferenceWriter

KERNEL = os.environ.get("ASSEMBLE_REFERENCE_KERNEL")


@unittest.skipUnless(KERNEL, "set ASSEMBLE_REFERENCE_KERNEL to the pinned lab kernel")
class CanonicalLab(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.db = os.path.join(self.tmp.name, "cache.sqlite")
        self.writer = ReferenceWriter(self.db, KERNEL)
        self.questions = Questions(self.writer)

    def capture(self, key, body=b"Why?", **kwargs):
        kwargs.setdefault("sensitivity", "public")
        kwargs.setdefault("rights", "self")
        return self.questions.capture(caller="local", request_key=key, source="author",
                                      original=body, **kwargs)

    def test_explicit_genesis_exact_act_bytes_and_kernel_replay(self):
        r = self.capture("a")
        frames = self.writer.log.read()
        self.assertEqual([x["sequence"] for x in frames], [0, 1])
        self.assertEqual(frames[0]["type"], "genesis")
        self.assertEqual(frames[1]["type"], "act")
        raw = decoded_act(frames[1]["act_base64"])
        self.assertEqual(self.writer.k.canonical_bytes(json.loads(raw)), raw)
        self.assertEqual(frames[1]["act_digest"], r["record"])
        self.assertEqual(self.writer._fold()[0].history_digest(), frames[1]["history_digest"])

    def test_replay_rejudges_the_act_instead_of_trusting_stored_verdict(self):
        self.capture("a")
        kmod = self.writer.k
        original = kmod.Kernel.apply
        def reject(_kernel, act):
            if act.kind == "act":
                return kmod.Verdict.refuse(600, "simulated changed kernel verdict")
            return original(_kernel, act)
        with mock.patch.object(kmod.Kernel, "apply", reject):
            with self.assertRaises(JournalError):
                self.questions.list(caller="local")

    def test_cache_deletion_rebuilds_reader_and_retry_from_log(self):
        first = self.capture("a", b"exact bytes")
        before = self.questions.list(caller="local")
        self.assertTrue(os.path.isfile(self.db))
        os.remove(self.db)
        restarted = Questions(ReferenceWriter(self.db, KERNEL))
        after = restarted.list(caller="local")
        self.assertEqual(before, after)
        retry = restarted.capture(caller="local", request_key="a", source="author", original=b"exact bytes", sensitivity="public", rights="self")
        self.assertTrue(retry["replayed_receipt"])
        self.assertEqual(first["record"], retry["record"])
        self.assertEqual(len(restarted.list(caller="local")["records"]), 1)

    def test_unrelated_sqlite_database_is_not_modified(self):
        import sqlite3
        self.capture("a")
        self.questions.list(caller="local")
        os.remove(self.db)
        with sqlite3.connect(self.db) as foreign:
            foreign.execute("CREATE TABLE important (value TEXT)")
            foreign.execute("INSERT INTO important VALUES ('keep')")
        view = self.questions.list(caller="local")
        self.assertEqual(view["cache"], "unavailable")
        self.assertEqual(len(view["records"]), 1)
        with sqlite3.connect(self.db) as foreign:
            self.assertEqual(foreign.execute("SELECT value FROM important").fetchone()[0], "keep")
            self.assertIsNone(foreign.execute("SELECT name FROM sqlite_master WHERE name='projection'").fetchone())

    def test_committed_act_recovers_if_response_lost(self):
        with mock.patch.object(self.writer, "_accepted", side_effect=OSError("response lost")):
            with self.assertRaisesRegex(OSError, "response lost"):
                self.capture("a")
        restarted = Questions(ReferenceWriter(self.db, KERNEL))
        retry = restarted.capture(caller="local", request_key="a", source="author", original=b"Why?", sensitivity="public", rights="self")
        self.assertTrue(retry["replayed_receipt"])
        self.assertEqual(len(restarted.list(caller="local")["records"]), 1)

    def test_unknown_after_complete_append_recovers_without_duplicate(self):
        append = self.writer.log.append
        def uncertain(entry, prior):
            append(entry, prior)
            raise OSError("lost append acknowledgement")
        with mock.patch.object(self.writer.log, "append", side_effect=uncertain):
            outcome = self.capture("a")
        self.assertEqual(outcome["status"], "unknown")
        retry = self.capture("a")
        self.assertEqual(retry["status"], "accepted_record_only")
        self.assertTrue(retry["replayed_receipt"])
        self.assertEqual(len(self.questions.list(caller="local")["records"]), 1)

    def test_partial_act_tail_fails_closed(self):
        self.capture("a")
        with self.writer.log.path.open("ab") as f:
            f.write(b'{"partial"')
        with self.assertRaises(IncompleteTail):
            self.questions.list(caller="local")
        with self.assertRaises(IncompleteTail):
            ReferenceWriter(self.db, KERNEL)

    def test_cli_reports_unknown_for_incomplete_journal(self):
        import base64
        import subprocess
        import sys
        with self.writer.log.path.open("ab") as f:
            f.write(b'{"partial"')
        request = {"caller": "local", "request_key": "a", "source": "author",
                   "original_base64": base64.b64encode(b"x").decode()}
        run = subprocess.run([sys.executable, "-m", "assemble", "--db", self.db,
                              "--kernel", KERNEL, "questions", "capture"],
                             input=json.dumps(request), text=True, capture_output=True)
        self.assertEqual(run.returncode, 2)
        self.assertEqual(json.loads(run.stdout)["result"]["status"], "unknown")

    def test_interrupted_append_never_silently_discards_tail(self):
        def partial(entry, prior):
            with self.writer.log.path.open("ab") as output:
                output.write(b'{"partial"')
                output.flush()
                os.fsync(output.fileno())
            raise OSError("simulated interrupted write")
        with mock.patch.object(self.writer.log, "append", side_effect=partial):
            outcome = self.capture("broken")
            self.assertEqual((outcome["status"], outcome["stage"]), ("unknown", "act_append"))
        with self.assertRaises(IncompleteTail):
            ReferenceWriter(self.db, KERNEL)

    def test_partial_attempt_tail_fails_closed(self):
        with self.writer.attempts.path.open("ab") as f:
            f.write(b'{"partial"')
        with self.assertRaises(IncompleteTail):
            self.capture("a")

    def test_missing_attempt_log_fails_closed(self):
        self.writer.attempts.path.unlink()
        with self.assertRaises(JournalError):
            ReferenceWriter(self.db, KERNEL)

    def test_refusal_receipt_cannot_be_transplanted_to_another_board(self):
        other = ReferenceWriter(os.path.join(self.tmp.name, "other.sqlite"), KERNEL)
        kmod = self.writer.k
        original = kmod.Kernel._interval_citation_checks
        def refuse(kernel, act, board):
            if act.kind == "act":
                return kmod.Verdict.refuse(705, "injected reference refusal")
            return original(kernel, act, board)
        with mock.patch.object(kmod.Kernel, "_interval_citation_checks", refuse):
            self.assertEqual(self.capture("q")["status"], "refused")
        other.attempts.path.write_bytes(self.writer.attempts.path.read_bytes())
        with self.assertRaises(JournalError):
            other.records(caller="local")

    def test_failed_refusal_receipt_is_unknown_not_durable_refusal(self):
        kmod = self.writer.k
        original = kmod.Kernel._interval_citation_checks
        def refuse(kernel, act, board):
            if act.kind == "act":
                return kmod.Verdict.refuse(705, "injected reference refusal")
            return original(kernel, act, board)
        with mock.patch.object(kmod.Kernel, "_interval_citation_checks", refuse):
            with mock.patch.object(self.writer.attempts, "append", side_effect=OSError("unavailable")):
                result = self.capture("q")
        self.assertEqual((result["status"], result["stage"]), ("unknown", "refusal_receipt"))
        self.assertEqual(result["observed_verdict"]["code"], 705)
        self.assertEqual(self.questions.list(caller="local")["records"], [])

    def test_sequence_gap_fails_even_with_recomputed_frame_marker(self):
        import hashlib
        self.capture("a")
        frames = self.writer.log.read()
        frames[1]["sequence"] = 4
        body0, body1 = map(encode, frames)
        def frame(b):
            return b + b"\tCOMMIT\t" + hashlib.sha256(b).hexdigest().encode() + b"\n"
        self.writer.log.path.write_bytes(frame(body0) + frame(body1))
        with self.assertRaises(JournalError):
            self.questions.list(caller="local")

    def test_predecessor_mismatch_fails_with_valid_frame_checksum(self):
        import hashlib
        self.capture("a")
        frames = self.writer.log.read()
        frames[1]["previous_frame"] = "0" * 64
        def frame(value):
            b = encode(value)
            return b + b"\tCOMMIT\t" + hashlib.sha256(b).hexdigest().encode() + b"\n"
        self.writer.log.path.write_bytes(b"".join(frame(x) for x in frames))
        with self.assertRaises(JournalError):
            self.questions.list(caller="local")

    def test_short_public_self_text_inline_exact_bytes(self):
        raw = "Café?\n".encode("utf-8")
        result = self.capture("a", raw, sensitivity="public", rights="self")
        self.assertEqual(result["storage"], "inline")
        self.assertEqual(self.questions.inspect(caller="local", record=result["record"])["original"], raw)
        frame = self.writer.log.read()[-1]
        value = json.loads(decoded_act(frame["act_base64"]))["roles"]["m"]
        self.assertEqual(value, {"type": "text", "value": raw.decode("utf-8")})
        self.assertEqual(self.writer.orphan_candidates(caller="local"), [])

    def test_noncanonical_sensitive_and_third_party_stay_external(self):
        cases = [("crlf", b"Why?\r\n", "public", "self"),
                 ("nfd", "Cafe\u0301?".encode("utf-8"), "public", "self"),
                 ("binary", b"\xff\x00", "public", "self"),
                 ("private", b"short", "private", "self"),
                 ("third", b"short", "public", "third-party"),
                 ("long", b"a" * 1025, "public", "self")]
        for key, raw, sensitivity, rights in cases:
            with self.subTest(key=key):
                r = self.capture(key, raw, sensitivity=sensitivity, rights=rights)
                if self.writer.pin['stream_revision'].startswith('f43a4b4'):
                    self.assertEqual(r['status'], 'accepted_record_only')
                    self.assertEqual(self.questions.inspect(caller='local', record=r['record'])['original'], raw)
                else:
                    self.assertEqual((r['status'], r['verdict']['code']), ('refused', 710))
                self.assertEqual(self.writer.material.read(reference(raw)), ('present-verified', raw))

    def test_material_state_reports_only_observed_evidence(self):
        r = self.capture("a", b"external", sensitivity="private")
        if self.writer.pin['stream_revision'].startswith('f43a4b4'):
            self.assertEqual(r['status'], 'accepted_record_only')
        else:
            self.assertEqual(r['status'], 'refused')
        ref = reference(b"external")
        path = self.writer.material._path(ref)
        self.assertEqual(self.writer.material.read(ref)[0], "present-verified")
        path.write_bytes(b"bad")
        self.assertEqual(self.writer.material.read(ref)[0], "corrupt")
        path.unlink()
        state = self.writer.material.read(ref)[0]
        self.assertEqual(state, "missing")
        self.assertNotIn(state, {"withheld", "deleted"})

    def test_describe_distinguishes_unmapped_material_evidence(self):
        capabilities = self.questions.describe()
        self.assertEqual(capabilities["standing"], "lab")
        self.assertEqual(set(capabilities["material_states"]["declared_unmapped"]),
                         {"withheld", "deleted", "pending"})

    def test_access_error_is_unavailable_not_withheld_or_deleted(self):
        from pathlib import Path
        digest = self.writer.material.put(b"material")
        with mock.patch.object(Path, "read_bytes", side_effect=PermissionError("no access")):
            state, content = self.writer.material.read(digest)
        self.assertEqual(state, "unavailable")
        self.assertIsNone(content)

    def test_orphan_digest_alone_does_not_provide_service_access(self):
        digest = self.writer.material.put(b"orphan")
        self.assertIn(digest, self.writer.orphan_candidates(caller="local"))
        with self.assertRaises(FileNotFoundError):
            self.writer.artifact(caller="local", reference=digest)

    def test_unknown_form_and_undeclared_data_fail_before_effect(self):
        body = b"x"
        candidate = {"actor": self.writer.stream_principal, "source": "a", "digest": reference(body)[7:],
                     "form": "invented", "request_key": "a"}
        with self.assertRaises(ValueError):
            self.writer.submit(caller="local", request_key="a", payload=candidate, artifact=body)
        self.assertEqual(self.writer.orphan_candidates(caller="local"), [])
        p = bridge.plan(actor="lab-principal", ingress_caller="local", source="author", request_key="b",
                        form="question", body=b"x", board=self.writer.board, profile_hash=self.writer.profile_hash)
        act = bridge.compile_capture(self.writer.k, board=self.writer.board, owner=self.writer.owner,
                                     plan_value=p, request_fingerprint=bridge.fingerprint(self.writer.k, p))
        act.data["grant_override"] = True
        with self.assertRaises(ValueError):
            bridge.validate_act_schema(act)

    def test_source_bounds_and_payload_bounds_are_enforced(self):
        with self.assertRaises(ValueError):
            self.questions.capture(caller="local", request_key="x", source="a" * 201, original=b"x")
        with self.assertRaises(ValueError):
            self.capture("big", b"x" * (bridge.MAX_BODY + 1))
        self.assertEqual(self.writer.orphan_candidates(caller="local"), [])

    def test_private_short_content_is_not_in_act(self):
        original = b"SECRET TEST CONTENT"
        result = self.capture("private", original, sensitivity="private", rights="self")
        raw = decoded_act(self.writer.log.read()[-1]["act_base64"])
        self.assertNotIn(original, raw)
        expected = ('accepted_record_only', None) if self.writer.pin['stream_revision'].startswith('f43a4b4') else ('refused', 710)
        self.assertEqual((result['status'], result['verdict']['code']), expected)

    def test_policy_annotation_cannot_spoof_inline_permissions(self):
        p = bridge.plan(actor="lab-principal", ingress_caller="local", source="author", request_key="b",
                        form="question", body=b"x", sensitivity="public", rights="self",
                        board=self.writer.board, profile_hash=self.writer.profile_hash)
        act = bridge.compile_capture(self.writer.k, board=self.writer.board, owner=self.writer.owner,
                                     plan_value=p, request_fingerprint=bridge.fingerprint(self.writer.k, p))
        act.data["provenance_policy"]["sensitivity"] = "private"
        with self.assertRaises(ValueError):
            bridge.validate_act_schema(act)

    def test_cli_rejects_undeclared_request_fields(self):
        import base64
        import subprocess
        import sys
        request = {"caller": "local", "request_key": "bad", "source": "author",
                   "original_base64": base64.b64encode(b"x").decode(), "grant_override": True}
        result = subprocess.run([sys.executable, "-m", "assemble", "--db", self.db,
                                 "--kernel", KERNEL, "questions", "capture"],
                                input=json.dumps(request), text=True, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(json.loads(result.stdout)["ok"])
        self.assertEqual(self.questions.list(caller="local")["records"], [])

    def test_unmapped_facet_input_cannot_widen_authority(self):
        import base64
        import subprocess
        import sys
        request = {"caller": "local", "request_key": "tag", "source": "author",
                   "original_base64": base64.b64encode(b"x").decode(),
                   "facets": [{"kind": "grant", "value": "owner"}]}
        result = subprocess.run([sys.executable, "-m", "assemble", "--db", self.db,
                                 "--kernel", KERNEL, "questions", "capture"],
                                input=json.dumps(request), text=True, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.questions.list(caller="local")["records"], [])
        self.assertEqual(len(self.writer._fold()[0].grants), 1)  # initial grant only

    def test_other_owner_selects_note_with_derived_coordinate(self):
        result = self.capture("other", target_owner="owner:other")
        frame = self.writer.log.read()[-1]
        act = json.loads(decoded_act(frame["act_base64"]))
        self.assertEqual((act["c"], act["declared_o"], act["stratum"]), (74, 1, "reported"))
        self.assertEqual(act["roles"]["noted_owner"], "owner:other")
        self.assertEqual(self.questions.inspect(caller="local", record=result["record"])["original"], b"Why?")

    def test_incompatible_log_pin_fails_closed(self):
        import hashlib
        frame = self.writer.log.read()[0]
        frame["pin"]["stream_revision"] = "other"
        body = encode(frame)
        self.writer.log.path.write_bytes(body + b"\tCOMMIT\t" + hashlib.sha256(body).hexdigest().encode() + b"\n")
        with self.assertRaises(JournalError):
            ReferenceWriter(self.db, KERNEL)


if __name__ == "__main__":
    unittest.main()
