"""A simulated device's round trip against the real Stream Writer."""
import os
import pathlib
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
sys.path.append(str(HERE.parent.parent))
import support  # noqa: E402
from provider import handle  # noqa: E402
from core import identity  # noqa: E402
from device.sim import Device  # noqa: E402

ROOT = os.environ.get("STREAM_REPO")


@unittest.skipUnless(ROOT, "needs STREAM_REPO")
class Sync(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.w = support.RealWriter(pathlib.Path(ROOT)).start()
        cls.dir = tempfile.TemporaryDirectory()
        os.environ["ASSEMBLE_STATION_KEY"] = cls.dir.name + "/station.key"

    @classmethod
    def tearDownClass(cls):
        os.environ.pop("ASSEMBLE_STATION_KEY", None)
        cls.dir.cleanup()
        cls.w.stop()

    def setUp(self):
        self.board = "syn-" + str(abs(hash(self.id())))[:8]
        r = self.w.call("/api/writer/provision",
                        {"board": self.board, "owner": "morgen"})
        self.assertEqual(r["status"], "accepted", r)
        self.n = 0
        self.ada = self.thing("person", "Ada")
        self.cafe = self.thing("customer", "Orchard Cafe")
        self.yard = self.thing("place", "Yard")
        self.thing("customer", "Unrelated Ltd")
        self.tqt = self.thing("device", "tqt")
        self.device = Device(self.tqt, bytes([6]) * 32)
        self.pair("clear")

    def call(self, service, operation, **body):
        body.setdefault("board", self.board)
        body.setdefault("viewer_envelope",
                        self.w.viewer_envelope(self.board))
        if operation not in ("list", "reports", "get"):
            self.n += 1
            body.setdefault("request_key", f"k{self.n}")
            body.setdefault("principal", "morgen")
            body.setdefault("declare_kinds", True)
        return handle({"path": f"/api/{service}/{operation}", "body": body},
                      backend=self.w.call)

    def thing(self, kind, name):
        r = self.call("records", "create", kind=kind, name=name)
        self.assertEqual(r["status"], "accepted", r)
        return r["thing"]

    def pair(self, after_sync):
        r = self.call("records", "pair", thing=self.tqt, holder=self.ada,
                      public_key=self.device.public_key,
                      after_sync=after_sync)
        self.assertEqual(r["status"], "accepted", r)
        self.pairing = r["act"]["act_digest"]

    def assign(self, instruction="Fix the gate", due="2026-12-31",
               assignee=None):
        r = self.call("jobs", "assign", instruction=instruction,
                      assignee=assignee or self.ada, customer=self.cafe,
                      place=self.yard, due=due)
        self.assertEqual(r["status"], "accepted", r)
        return r["act"]["act_digest"]

    def send(self, **kw):
        r = self.call("sync", "send", device=self.tqt, start="2026-12-31",
                      end="2027-01-06", **kw)
        self.assertEqual(r["status"], "accepted", r)
        return r

    def receive(self, records=None):
        return self.call("sync", "receive", device=self.tqt,
                         records=self.device.outbox()
                         if records is None else records)

    def reports(self):
        return self.call("jobs", "reports")["items"]

    # -- sending -------------------------------------------------------
    def test_only_what_the_period_needs_is_sent(self):
        job = self.assign()
        self.assign("Later", due="2027-02-01")
        other = self.thing("person", "Bo")
        self.assign("Bo's", assignee=other)
        out = self.send()["payload"]
        self.assertEqual([j["id"] for j in out["jobs"]], [job])
        self.assertEqual(sorted(out["names"].values()),
                         ["Orchard Cafe", "Yard"])
        self.assertNotIn("Unrelated Ltd", str(out))
        log = str(self.w.log(self.board)[-1])
        self.assertNotIn("Orchard Cafe", log)

    def test_the_screen_preview_fits_and_says_what_it_cut(self):
        self.assign("Replace the broken hinge on the north gate")
        r = self.send(width=16, height=8)
        screen = r["screens"][0]
        self.assertTrue(all(len(line) <= 16 for line in screen["lines"]))
        self.assertLessEqual(len(screen["lines"]), 8)
        self.assertFalse(screen["cut"])
        self.assertTrue(self.send(width=16, height=2)["screens"][0]["cut"])

    # -- receiving -----------------------------------------------------
    def test_a_saved_screen_setup_shapes_the_preview_and_the_send(self):
        self.assign()
        r = self.call("records", "screen", width=20, height=2,
                      fields=["customer", "instruction"])
        self.assertEqual(r["status"], "accepted", r)
        sent = self.send()
        self.assertEqual(sent["screens"][0]["lines"],
                         ["Orchard Cafe", "Fix the gate"])
        self.assertEqual(sent["setup"]["width"], 20)
        r = self.call("records", "screen", width=40, height=1,
                      thing=self.tqt)
        self.assertEqual(r["status"], "accepted", r)
        self.assertEqual(self.send()["screens"][0],
                         {"job": self.send()["screens"][0]["job"],
                          "lines": ["Fix the gate"], "cut": True})

    def test_a_preview_tries_a_setup_and_writes_nothing(self):
        self.assign()
        before = len(self.w.log(self.board))
        r = handle({"path": "/api/sync/preview", "body": {
            "board": self.board, "device": self.tqt, "start": "2026-12-31",
            "end": "2026-12-31", "width": 30, "height": 1,
            "viewer_envelope": self.w.viewer_envelope(self.board)}},
            backend=self.w.call)
        self.assertEqual(r["status"], "read", r)
        self.assertEqual(r["screens"][0]["lines"], ["Fix the gate"])
        self.assertEqual(r["setup"]["width"], 30)
        self.assertEqual(len(self.w.log(self.board)), before)

    def test_a_screen_setup_must_be_sensible(self):
        for kw in (dict(width=4, height=2), dict(width=20, height=0),
                   dict(width=20, height=2, fields=["price"]),
                   dict(width=20, height=2, fields=[]),
                   dict(width=20, height=2, fields=["due", "due"]),
                   dict(width=20, height=2, fields="due"),
                   dict(width=20, height=2, thing=self.ada)):
            r = self.call("records", "screen", **kw)
            self.assertEqual((r["status"], r.get("rule")),
                             ("refused", "records.screen"), r)

    def test_field_work_arrives_with_a_new_place_named_in_the_batch(self):
        job = self.assign()
        self.send()
        shed = self.device.create("place", "Shed")
        self.device.record("report", kind="time", text="work",
                           start="2026-12-31T09:00", end="2026-12-31T10:00",
                           place=shed)
        self.device.record("report", job=job, kind="done", text="Done")
        r = self.receive()
        self.assertEqual(r["status"], "accepted", r)
        self.assertEqual(self.call("records", "get", thing=shed)
                         ["item"]["proven"], True)
        found = {x["kind"]: x for x in self.reports()}
        self.assertEqual(found["time"]["place"], shed)
        self.assertTrue(found["done"]["signed"])

    def test_the_device_clears_only_what_the_receipt_proves(self):
        job = self.assign()
        self.device.record("report", job=job, kind="note", text="ok")
        self.device.record("report", job="sha256:nope", kind="note",
                           text="lost")
        r = self.receive()
        self.assertEqual(r["status"], "partial", r)
        station = r["receipt"]["body"]["station"]
        forged = {**r["receipt"], "signature": "ab" * 64}
        self.assertEqual(self.device.accept(forged, station), 0)
        self.assertEqual(self.device.accept(r["receipt"], station), 1)
        self.assertEqual([x["origin"]["text"] for x in self.device.outbox()],
                         ["lost"])
        self.assertEqual(r["receipt"]["body"]["refused"][0]["rule"],
                         "jobs.job")

    def test_sending_again_writes_nothing_and_proves_the_same(self):
        job = self.assign()
        self.device.record("report", job=job, kind="note", text="ok")
        first = self.receive()
        n = len(self.w.log(self.board))
        again = self.receive()
        self.assertEqual(len(self.w.log(self.board)), n)
        self.assertEqual(again["receipt"]["body"]["verified"],
                         first["receipt"]["body"]["verified"])

    def test_a_keeping_device_clears_nothing(self):
        self.assertEqual(self.call("records", "unpair", pairing=self.pairing,
                                   last_counter=0)["status"], "accepted")
        self.device = Device(self.tqt, bytes([7]) * 32)
        self.pair("keep")
        job = self.assign()
        self.device.record("report", job=job, kind="note", text="ok")
        r = self.receive()
        self.assertEqual(r["status"], "accepted", r)
        self.assertEqual(
            self.device.accept(r["receipt"], r["receipt"]["body"]["station"]),
            0)
        self.assertEqual(len(self.device.history), 1)

    def test_a_wiped_device_with_a_new_key_counts_from_one_again(self):
        job = self.assign()
        self.device.record("report", job=job, kind="note", text="first")
        self.receive()
        self.call("records", "unpair", pairing=self.pairing)
        self.device = Device(self.tqt, bytes([9]) * 32)
        self.pair("clear")
        self.device.record("report", job=job, kind="note", text="second")
        r = self.receive()
        self.assertEqual(r["status"], "accepted", r)

    def test_only_the_assignee_device_acknowledges(self):
        bo = self.thing("person", "Bo")
        job = self.assign(assignee=bo)
        self.device.record("ack", job=job)
        r = self.receive()
        self.assertEqual(r["receipt"]["body"]["refused"][0]["rule"],
                         "jobs.not-assignee")

    def test_records_of_another_device_or_unsigned_are_refused(self):
        stranger = Device(self.tqt, bytes([8]) * 32)
        stranger.create("place", "Intruder")
        unsigned = [{"origin": {"device": self.tqt, "counter": 9,
                                "action": "create", "kind": "place",
                                "name": "x"}}]
        n = len(self.w.log(self.board))
        for records in (stranger.outbox(), unsigned):
            r = self.receive(records)
            self.assertEqual(r["status"], "refused", r)
            self.assertEqual(r["receipt"]["body"]["verified"], [])
        self.assertEqual(len(self.w.log(self.board)), n)


if __name__ == "__main__":
    unittest.main()
