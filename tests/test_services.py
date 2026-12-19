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
        original = b"  Why?\r\n\x00\xff  "
        result = self.questions.capture(caller="local", request_key="q1",
                                        source="person:source", original=original)
        self.assertEqual(result["status"], "accepted_record")
        again = Questions(ReferenceWriter(self.db, KERNEL))
        record = again.inspect(caller="local", record=result["record"])
        self.assertEqual(record["original"], original)
        self.assertEqual(record["record"]["source"], "person:source")
        self.assertEqual(record["record"]["actor"], "local")
        self.assertEqual(record["record"]["stratum"], "reported")
        self.assertEqual(result["profile_hash"], again.list(caller="local")["profile_hash"])
        self.assertEqual(len(result["profile_hash"]), 64)
        self.assertEqual(self.logger.list(caller="local")["records"], [])

    def test_service_retry_and_changed_payload_conflict(self):
        first = self.questions.capture(caller="local", request_key="q", source="source", original=b"hello")
        retry = self.questions.capture(caller="local", request_key="q", source="source", original=b"hello")
        self.assertEqual(first["record"], retry["record"])
        self.assertTrue(retry["replayed_receipt"])
        conflict = self.questions.capture(caller="local", request_key="q", source="source", original=b"changed")
        self.assertEqual(conflict["status"], "request_conflict")
        self.assertEqual(len(self.questions.list(caller="local")["records"]), 1)

    def test_writer_returns_actual_refusal_without_artifact(self):
        content = b"value"
        digest = hashlib.sha256(content).hexdigest()
        payload = {"actor": "local", "source": 123, "digest": digest, "form": "question", "request_key": "bad"}
        result = self.writer.submit(caller="local", request_key="bad", payload=payload, artifact=content)
        self.assertEqual(result["status"], "refused")
        self.assertFalse(result["verdict"]["accepted"])
        self.assertEqual(result["verdict"]["code"], 704)
        self.assertEqual(self.questions.list(caller="local")["records"], [])
        with self.assertRaises(FileNotFoundError):
            self.writer.artifact(caller="local", reference="sha256:" + digest)

    def test_same_board_concurrent_same_key_creates_one_record(self):
        def call(_):
            return Questions(ReferenceWriter(self.db, KERNEL)).capture(
                caller="local", request_key="race", source="source", original=b"same")
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
            results = list(pool.map(call, range(12)))
        self.assertEqual(len({r["record"] for r in results}), 1)
        self.assertEqual(sum(not r.get("replayed_receipt", False) for r in results), 1)
        self.assertEqual(len(self.questions.list(caller="local")["records"]), 1)

    def test_multiple_unique_calls_are_serialized_and_replay(self):
        def call(i):
            return self.logger.capture(caller="local", request_key=f"e{i}",
                                       source="agent", original=f"event {i}".encode())
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            results = list(pool.map(call, range(8)))
        self.assertEqual({r["status"] for r in results}, {"accepted_record"})
        records = self.logger.list(caller="local")["records"]
        self.assertEqual(len(records), 8)
        self.assertEqual([r["sequence"] for r in records], list(range(1, 9)))

    def test_access_and_missing_artifact_are_not_empty_results(self):
        with self.assertRaises(PermissionError):
            self.questions.list(caller="other")
        with self.assertRaises(FileNotFoundError):
            self.writer.artifact(caller="local", reference="sha256:" + "0" * 64)

    def test_history_tampering_is_detected(self):
        self.questions.capture(caller="local", request_key="q", source="source", original=b"hello")
        with sqlite3.connect(self.db) as db:
            db.execute("UPDATE events SET act_json = ?", (json.dumps({"invalid": True}),))
        with self.assertRaises((RuntimeError, ValueError)):
            self.questions.list(caller="local")

    def test_kernel_duplicate_and_flagged_retry_are_distinct(self):
        k = self.writer._fold(sqlite3.connect(self.db))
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
        # The lab kernel rejects a tagged value; this is a known compatibility gap.
        self.assertEqual(verdict(tagged_digest).code, 710)
        wrong_stratum = candidate()
        wrong_stratum.stratum = kmod.Stratum.ENACTED
        self.assertEqual(verdict(wrong_stratum).code, 500)

    def test_processes_serialize_and_lost_response_retries(self):
        def process(i):
            request = {"caller": "local", "request_key": f"p{i}", "source": "agent",
                       "original_base64": base64.b64encode(f"value {i}".encode()).decode()}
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
        import assemble.writer as module
        real_canonical = module.canonical
        def fail_receipt(value):
            if isinstance(value, dict) and value.get("status") == "accepted_record":
                raise RuntimeError("simulated failure before commit")
            return real_canonical(value)
        with mock.patch.object(module, "canonical", side_effect=fail_receipt):
            with self.assertRaisesRegex(RuntimeError, "simulated failure"):
                self.questions.capture(caller="local", request_key="crash",
                                       source="author", original=b"bytes")
        self.assertEqual(self.questions.list(caller="local")["records"], [])
        recovered = self.questions.capture(caller="local", request_key="crash",
                                           source="author", original=b"bytes")
        self.assertEqual(recovered["status"], "accepted_record")
        self.assertEqual(len(self.questions.list(caller="local")["records"]), 1)

    def test_altered_artifact_is_detected(self):
        result = self.questions.capture(caller="local", request_key="q", source="a", original=b"original")
        with sqlite3.connect(self.db) as db:
            db.execute("UPDATE artifacts SET body = ?", (b"altered",))
        with self.assertRaisesRegex(RuntimeError, "artifact digest mismatch"):
            self.questions.inspect(caller="local", record=result["record"])

    def test_cli_conflict_is_an_unsuccessful_outcome(self):
        self.questions.capture(caller="local", request_key="q", source="a", original=b"one")
        request = {"caller": "local", "request_key": "q", "source": "a",
                   "original_base64": base64.b64encode(b"two").decode()}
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
        self.assertFalse(result.accepted)
        self.assertEqual(result.code, 705)
        self.assertIn("horizon", result.clause)

    def test_new_databases_get_distinct_persistent_synthetic_boards(self):
        second = ReferenceWriter(os.path.join(self.tmp.name, "second.sqlite"), KERNEL)
        self.assertNotEqual(self.writer.board, second.board)
        reopened = ReferenceWriter(self.db, KERNEL)
        self.assertEqual(reopened.board, self.writer.board)

    def test_profile_hash_is_pinned_before_first_record(self):
        with sqlite3.connect(self.db) as db:
            identity = json.loads(db.execute("SELECT value FROM metadata WHERE key='identity'").fetchone()[0])
            self.assertEqual(identity["profile_hash"], self.writer.profile_hash)
            identity["profile_hash"] = "0" * 64
            db.execute("UPDATE metadata SET value=? WHERE key='identity'", (json.dumps(identity),))
        with self.assertRaises(ValueError):
            ReferenceWriter(self.db, KERNEL)

    def test_database_identity_cannot_silently_change(self):
        with self.assertRaises(ValueError):
            ReferenceWriter(self.db, KERNEL, board="other")


if __name__ == "__main__":
    unittest.main()
