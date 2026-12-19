"""Integration tests against the exact external Stream lab kernel, if supplied."""
import concurrent.futures
import hashlib
import json
import os
import sqlite3
import subprocess
import sys
import base64
import copy
import tempfile
import unittest
from unittest import mock

from assemble.reference import load_kernel
from assemble.services import Logger, Questions
from assemble.writer import ReferenceWriter

KERNEL = os.environ.get("ASSEMBLE_REFERENCE_KERNEL")


@unittest.skipUnless(KERNEL, "set ASSEMBLE_REFERENCE_KERNEL to the pinned lab kernel")
class Services(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.db = os.path.join(self.tmp.name, "records.sqlite")
        self.writer = ReferenceWriter(self.db, KERNEL)
        self.questions = Questions(self.writer)
        self.logger = Logger(self.writer)

    def test_exact_original_and_provenance_across_restart(self):
        original = b"Why?"
        result = self.questions.capture(sensitivity="public", rights="self", caller="local", request_key="q1",
                                        source="person:source", original=original)
        self.assertEqual(result["status"], "accepted_record_only")
        again = Questions(ReferenceWriter(self.db, KERNEL))
        record = again.inspect(caller="local", record=result["record"])
        self.assertEqual(record["original"], original)
        self.assertEqual(record["record"]["source"], "person:source")
        self.assertEqual(record["record"]["actor"], "lab-principal")
        self.assertEqual(record["record"]["caller"], "local")
        self.assertEqual(record["record"]["stratum"], "reported")
        self.assertEqual(result["profile_hash"], again.list(caller="local")["profile_hash"])
        self.assertEqual(len(result["profile_hash"]), 64)
        self.assertEqual(self.logger.list(caller="local")["records"], [])

    def test_service_retry_and_changed_payload_conflict(self):
        first = self.questions.capture(sensitivity="public", rights="self", caller="local", request_key="q", source="source", original=b"hello")
        retry = self.questions.capture(sensitivity="public", rights="self", caller="local", request_key="q", source="source", original=b"hello")
        self.assertEqual(first["record"], retry["record"])
        self.assertTrue(retry["replayed_receipt"])
        conflict = self.questions.capture(sensitivity="public", rights="self", caller="local", request_key="q", source="source", original=b"changed")
        self.assertEqual(conflict["status"], "request_conflict")
        self.assertEqual(len(self.questions.list(caller="local")["records"]), 1)

    def test_writer_returns_actual_refusal_without_artifact(self):
        # A controlled reference-kernel refusal is distinct from service shape errors.
        kmod = self.writer.k
        original = kmod.Kernel._interval_citation_checks
        def refuse(_kernel, act, board):
            if act.kind == "act":
                return kmod.Verdict.refuse(705, "injected reference refusal")
            return original(_kernel, act, board)
        with mock.patch.object(kmod.Kernel, "_interval_citation_checks", refuse):
            result = self.questions.capture(sensitivity="public", rights="self", caller="local", request_key="bad", source="s", original=b"value")
        self.assertEqual(result["status"], "refused")
        self.assertEqual(result["verdict"]["code"], 705)
        self.assertEqual(self.questions.list(caller="local")["records"], [])
        self.assertEqual(len(self.writer.orphan_candidates(caller="local")), 0)
        self.questions.list(caller="local")
        os.remove(self.db)  # refusal recovery must not depend on the cache
        retried = self.questions.capture(sensitivity="public", rights="self", caller="local", request_key="bad", source="s", original=b"value")
        self.assertEqual(retried["status"], "refused")
        self.assertTrue(retried["replayed_receipt"])

    def test_same_board_concurrent_same_key_creates_one_record(self):
        def call(_):
            return Questions(ReferenceWriter(self.db, KERNEL)).capture(sensitivity="public", rights="self",
                caller="local", request_key="race", source="source", original=b"same")
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
            results = list(pool.map(call, range(12)))
        self.assertEqual(len({r["record"] for r in results}), 1)
        self.assertEqual(sum(not r.get("replayed_receipt", False) for r in results), 1)
        self.assertEqual(len(self.questions.list(caller="local")["records"]), 1)

    def test_multiple_unique_calls_are_serialized_and_replay(self):
        def call(i):
            return self.logger.capture(sensitivity="public", rights="self", caller="local", request_key=f"e{i}",
                                       source="agent", original=f"event {i}".encode())
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            results = list(pool.map(call, range(8)))
        self.assertEqual({r["status"] for r in results}, {"accepted_record_only"})
        records = self.logger.list(caller="local")["records"]
        self.assertEqual(len(records), 8)
        self.assertEqual([r["sequence"] for r in records], list(range(1, 9)))

    def test_access_and_missing_artifact_are_not_empty_results(self):
        with self.assertRaises(PermissionError):
            self.questions.list(caller="other")
        with self.assertRaises(FileNotFoundError):
            self.writer.artifact(caller="local", reference="sha256:" + "0" * 64)

    def test_history_tampering_is_detected(self):
        self.questions.capture(sensitivity="public", rights="self", caller="local", request_key="q", source="source", original=b"hello")
        path = self.writer.log.path
        raw = path.read_bytes().replace(b"COMMIT", b"COMMiT", 1)
        path.write_bytes(raw)
        with self.assertRaises(RuntimeError):
            self.questions.list(caller="local")

    def test_kernel_duplicate_and_flagged_retry_are_distinct(self):
        k = self.writer._fold()[0]
        from assemble.reference import reported_digest_act
        act = reported_digest_act(self.writer.k, actor="local", source="source",
                                  board=self.writer.board, owner="root", digest="1" * 64,
                                  form="question", request_key="q")
        first = k.apply(act)
        self.assertTrue(first.accepted)
        self.assertEqual(k.apply(act).code, 611)
        act.data["idempotent_retry"] = True
        v = k.apply(act)
        self.assertTrue(v.accepted)
        self.assertTrue(v.noop)

    def test_bridge_vectors_against_reference_kernel(self):
        from assemble.reference import genesis, reported_digest_act
        kmod = self.writer.k
        def candidate():
            return reported_digest_act(kmod, actor="local", source="source", board=self.writer.board,
                                       owner="root", digest="a" * 64, form="question", request_key="v")
        def verdict(act):
            return genesis(kmod, self.writer.board, "root").apply(act)
        good = candidate()
        self.assertTrue(verdict(good).accepted)
        self.assertEqual(kmod.compiled_coordinate(good), 66)
        wrong_owner = candidate()
        wrong_owner.declared_o = 1
        self.assertEqual(verdict(wrong_owner).code, 500)
        missing_value = candidate()
        del missing_value.roles["m"]
        self.assertEqual(verdict(missing_value).code, 704)
        missing_source = candidate()
        del missing_source.roles["src"]
        self.assertEqual(verdict(missing_source).code, 704)
        malformed_digest = candidate()
        malformed_digest.roles["m"]["value"] = "not-a-digest"
        self.assertEqual(verdict(malformed_digest).code, 710)
        tagged_digest = candidate()
        tagged_digest.roles["m"]["value"] = "sha256:" + "a" * 64
        tagged_result = verdict(tagged_digest)
        if self.writer.pin['stream_revision'].startswith('f43a4b4'):
            self.assertTrue(tagged_result.accepted)
            bare = candidate(); bare.roles['m']['value'] = 'a' * 64
            self.assertEqual(verdict(bare).code, 710)
        else:
            self.assertEqual(tagged_result.code, 710)
        wrong_stratum = candidate()
        wrong_stratum.stratum = kmod.Stratum.ENACTED
        self.assertEqual(verdict(wrong_stratum).code, 500)

    def test_processes_serialize_and_lost_response_retries(self):
        def process(i):
            request = {"caller": "local", "request_key": f"p{i}", "source": "agent",
                       "original_base64": base64.b64encode(f"value {i}".encode()).decode(), "sensitivity": "public", "rights": "self"}
            run = subprocess.run([sys.executable, "-m", "assemble", "--db", self.db,
                                  "--kernel", KERNEL, "questions", "capture"],
                                 input=json.dumps(request), text=True, capture_output=True, check=True)
            return request, json.loads(run.stdout)["result"]
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            results = list(pool.map(process, range(4)))
        self.assertEqual(len({out["record"] for _, out in results}), 4)
        request, first = results[0]
        # The first response may be lost after commit. A new process recovers it.
        run = subprocess.run([sys.executable, "-m", "assemble", "--db", self.db,
                              "--kernel", KERNEL, "questions", "capture"],
                             input=json.dumps(request), text=True, capture_output=True, check=True)
        retry = json.loads(run.stdout)["result"]
        self.assertTrue(retry["replayed_receipt"])
        self.assertEqual(retry["record"], first["record"])
        self.assertEqual(len(self.questions.list(caller="local")["records"]), 4)

    def test_caller_cannot_claim_a_different_actor(self):
        digest = hashlib.sha256(b"hello").hexdigest()
        payload = {"actor": "other", "source": "source", "digest": digest,
                   "form": "question", "request_key": "q"}
        with self.assertRaises(PermissionError):
            self.writer.submit(caller="local", request_key="q", payload=payload, artifact=b"hello")

    def test_failure_before_receipt_commit_rolls_back_everything(self):
        # Inline commit failure is unknown; a later retry rejudges the request.
        with mock.patch.object(self.writer.log, "append", side_effect=OSError("simulated failure")):
            result = self.questions.capture(sensitivity="public", rights="self", caller="local", request_key="crash", source="author", original=b"bytes")
            self.assertEqual((result["status"], result["stage"]), ("unknown", "act_append"))
        self.assertEqual(self.questions.list(caller="local")["records"], [])
        self.assertEqual(len(self.writer.orphan_candidates(caller="local")), 0)
        recovered = self.questions.capture(sensitivity="public", rights="self", caller="local", request_key="crash", source="author", original=b"bytes")
        self.assertEqual(recovered["status"], "accepted_record_only")
        self.assertEqual(self.writer.orphan_candidates(caller="local"), [])

    def test_altered_artifact_is_detected(self):
        # The pinned kernel refuses tagged external acts; material verification is
        # tested at its store boundary until the corrected kernel is available.
        ref = self.writer.material.put(b"original")
        self.writer.material._path(ref).write_bytes(b"altered")
        self.assertEqual(self.writer.material.read(ref), ("corrupt", None))

    def test_cli_conflict_is_an_unsuccessful_outcome(self):
        self.questions.capture(sensitivity="public", rights="self", caller="local", request_key="q", source="a", original=b"one")
        request = {"caller": "local", "request_key": "q", "source": "a",
                   "original_base64": base64.b64encode(b"two").decode(), "sensitivity": "public", "rights": "self"}
        run = subprocess.run([sys.executable, "-m", "assemble", "--db", self.db,
                              "--kernel", KERNEL, "questions", "capture"],
                             input=json.dumps(request), text=True, capture_output=True)
        self.assertEqual(run.returncode, 2)
        output = json.loads(run.stdout)
        self.assertFalse(output["ok"])
        self.assertEqual(output["result"]["status"], "request_conflict")

    def test_reference_known_record_only_time_divergence(self):
        # This exposes reference behavior; it is not a spec-conformance pass.
        kmod = self.writer.k
        k = kmod.Kernel()
        opening = {"horizon": "bounded", "reason_relation": "serves", "purpose": "probe",
                   "pace": "slow", "suspension_mode": "consuming", "owner": "root",
                   "horizon_deadline": 5,
                   "owner_grant": {"actions": {kmod.OPEN},
                       "scope": kmod.Scope(kmod.OPEN, kmod.OPEN, "bounded-lab", kmod.OPEN, kmod.OPEN),
                       "placement": kmod.OPEN}}
        self.assertTrue(k.apply(kmod.Act("genesis", "root", "bounded-lab", data=opening)).accepted)
        self.assertTrue(k.apply(kmod.Act("anchor", "root", "bounded-lab", data={"jump": 10})).accepted)
        act = kmod.Act("act", "root", "bounded-lab", verb="JOURNAL",
                        stratum=kmod.Stratum.REPORTED, declared_o=0,
                        roles={"s": "root", "o": "test", "src": "source", "owner": "root",
                               "m": {"type": "text", "value": "observation"}})
        result = k.apply(act)
        if self.writer.pin['stream_revision'].startswith('f43a4b4'):
            self.assertTrue(result.accepted)
            self.assertIn('record only', result.clause)
        else:
            self.assertFalse(result.accepted)
            self.assertEqual(result.code, 705)
            self.assertIn('horizon', result.clause)

    def test_new_databases_get_distinct_persistent_synthetic_boards(self):
        second = ReferenceWriter(os.path.join(self.tmp.name, "second.sqlite"), KERNEL)
        self.assertNotEqual(self.writer.board, second.board)
        reopened = ReferenceWriter(self.db, KERNEL)
        self.assertEqual(reopened.board, self.writer.board)

    def test_profile_hash_is_pinned_before_first_record(self):
        from assemble.journal import encode
        import hashlib
        frame = self.writer.log.read()[0]
        self.assertEqual(frame["profile_hash"], self.writer.profile_hash)
        frame["profile_hash"] = "0" * 64
        body = encode(frame)
        self.writer.log.path.write_bytes(body + b"\tCOMMIT\t" + hashlib.sha256(body).hexdigest().encode() + b"\n")
        with self.assertRaises(RuntimeError):
            ReferenceWriter(self.db, KERNEL)

    def test_database_identity_cannot_silently_change(self):
        with self.assertRaises(RuntimeError):
            ReferenceWriter(self.db, KERNEL, board="other")


if __name__ == "__main__":
    unittest.main()
