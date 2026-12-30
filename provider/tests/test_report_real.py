"""The private period report against the real Stream Writer."""
import os
import pathlib
import stat
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import support  # noqa: E402
from provider import handle  # noqa: E402

ROOT = os.environ.get("STREAM_REPO")


@unittest.skipUnless(ROOT, "needs STREAM_REPO")
class Report(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.w = support.RealWriter(pathlib.Path(ROOT)).start()

    @classmethod
    def tearDownClass(cls):
        cls.w.stop()

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = pathlib.Path(tmp.name)
        os.environ["ASSEMBLE_REPORT_DIR"] = tmp.name
        self.addCleanup(os.environ.pop, "ASSEMBLE_REPORT_DIR", None)
        self.board = "rpt-" + str(abs(hash(self.id())))[:8]
        r = self.w.call("/api/writer/provision",
                        {"board": self.board, "owner": "morgen"})
        self.assertEqual(r["status"], "accepted", r)
        self.n = 0
        self.ada = self.thing("person", "Ada")
        self.cafe = self.thing("customer", "Orchard Cafe")
        self.yard = self.thing("place", "Yard")

    def call(self, service, operation, **body):
        body.setdefault("board", self.board)
        body.setdefault("viewer_envelope",
                        self.w.viewer_envelope(self.board))
        self.n += 1
        body.setdefault("request_key", f"k{self.n}")
        body.setdefault("principal", "morgen")
        body.setdefault("declare_kinds", True)
        return handle({"path": f"/api/{service}/{operation}", "body": body},
                      backend=self.w.call)

    def ok(self, service, operation, **body):
        r = self.call(service, operation, **body)
        self.assertEqual(r["status"], "accepted", r)
        return r

    def thing(self, kind, name):
        return self.ok("records", "create", kind=kind, name=name)["thing"]

    def time(self, day, start, end, text, **kw):
        r = self.ok("jobs", "report", kind="time", text=text,
                    start=f"{day}T{start}", end=f"{day}T{end}", **kw)
        return r["act"]["act_digest"]

    def accept(self, report):
        self.ok("jobs", "accept", report=report)

    def make(self, start="2026-12-30", end="2026-12-30", **kw):
        return self.call("report", "make", start=start, end=end, **kw)

    def test_a_day_adds_up_accepted_time_by_customer(self):
        self.accept(self.time("2026-12-30", "09:00", "10:30", "gate",
                              customer=self.cafe, place=self.yard))
        self.accept(self.time("2026-12-30", "11:00", "11:20", "desk"))
        self.time("2026-12-30", "13:00", "14:00", "not yet seen")
        self.accept(self.time("2026-12-29", "09:00", "10:00", "other day"))
        r = self.make()
        self.assertEqual(r["status"], "accepted", r)
        text = pathlib.Path(r["file"]).read_text()
        self.assertEqual(r["text"], text)
        for line in ("Total: 1 h 50 min", "- Orchard Cafe: 1 h 30 min",
                     "- No customer: 0 h 20 min",
                     "2026-12-30 09:00-10:30 Orchard Cafe, Yard: gate"):
            self.assertIn(line, text)
        self.assertIn("## Waiting for review\n- 2026-12-30 13:00-14:00", text)
        self.assertNotIn("other day", text)
        self.assertEqual(stat.S_IMODE(os.stat(r["file"]).st_mode), 0o600)

    def test_a_week_lists_jobs_due_and_uses_corrected_time(self):
        job = self.ok("jobs", "assign", instruction="Fix the gate",
                      assignee=self.ada, customer=self.cafe, place=self.yard,
                      due="2027-01-02")["act"]["act_digest"]
        first = self.time("2026-12-30", "09:00", "11:00", "gate", job=job)
        self.accept(first)
        self.accept(self.time("2026-12-30", "09:00", "09:30", "gate",
                              job=job, corrects=first))
        r = self.make(end="2027-01-05")
        text = pathlib.Path(r["file"]).read_text()
        self.assertIn("Total: 0 h 30 min", text)
        self.assertIn("- 2027-01-02 Fix the gate (Orchard Cafe): assigned",
                      text)

    def test_a_repeat_makes_one_record(self):
        self.ok("report", "make", start="2026-12-30", end="2026-12-30",
                request_key="eod")
        n = len(self.w.log(self.board))
        self.ok("report", "make", start="2026-12-30", end="2026-12-30",
                request_key="eod")
        self.assertEqual(len(self.w.log(self.board)), n)

    def test_bad_periods_and_no_folder_write_nothing(self):
        n = len(self.w.log(self.board))
        for rule, kw in (("report.period", {"start": "2026-12-31"}),
                         ("report.period", {"end": "tomorrow"})):
            self.assertEqual(self.make(**kw).get("rule"), rule)
        del os.environ["ASSEMBLE_REPORT_DIR"]
        self.assertEqual(self.make().get("rule"), "report.no-directory")
        self.assertEqual(len(self.w.log(self.board)), n)


if __name__ == "__main__":
    unittest.main()
