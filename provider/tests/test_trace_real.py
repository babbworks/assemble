"""One software day, start to finish, against the real Stream Writer.

Question to report, with a device round trip, and the things that go wrong:
replies that never arrive, repeats, work refused because it is not ready, a
record the device got wrong and a destination that cannot be written.
"""
import csv
import os
import pathlib
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
sys.path.append(str(HERE.parent.parent))
import support  # noqa: E402
from backend import BackendUnavailable  # noqa: E402
from provider import handle  # noqa: E402
from device.sim import Device  # noqa: E402

ROOT = os.environ.get("STREAM_REPO")
DAY = "2026-12-30"


@unittest.skipUnless(ROOT, "needs STREAM_REPO")
class Trace(unittest.TestCase):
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
        for name, value in (
                ("ASSEMBLE_STATION_KEY", self.dir / "station.key"),
                ("ASSEMBLE_REGISTER_DIR", self.dir / "registers"),
                ("ASSEMBLE_REPORT_DIR", self.dir / "reports"),
                ("ASSEMBLE_VIEW_DIR", self.dir / "views")):
            os.environ[name] = str(value)
            self.addCleanup(os.environ.pop, name, None)
        self.board = "day-" + str(abs(hash(self.id())))[:8]
        self.assertEqual(self.w.call("/api/writer/provision", {
            "board": self.board, "owner": "morgen"})["status"], "accepted")
        self.lose = False

    def backend(self, path, body):
        reply = self.w.call(path, body)
        if self.lose and path == "/api/writer/submit":
            self.lose = False
            raise BackendUnavailable("reply lost")
        return reply

    def send(self, route, **body):
        body.setdefault("board", self.board)
        body.setdefault("viewer_envelope",
                        self.w.viewer_envelope(self.board))
        return handle({"path": f"/api/{route}", "body": body},
                      backend=self.backend)

    def act(self, route, key, **body):
        """Do one step with its first reply lost, then repeat it twice. Ends
        accepted with exactly one record of it."""
        body.update(request_key=key, principal=body.get("principal", "morgen"),
                    declare_kinds=True)
        if route == "returns/submit":
            del body["principal"], body["declare_kinds"]
        self.lose = True
        first = self.send(route, **dict(body))
        self.assertIn(first["status"], ("unknown", "partial"), first)
        done = self.send(route, **dict(body))
        self.assertEqual(done["status"], "accepted", done)
        n = len(self.w.log(self.board))
        again = self.send(route, **dict(body))
        self.assertEqual(again["status"], "accepted", again)
        self.assertEqual(len(self.w.log(self.board)), n, route)
        return done

    def thing(self, key, kind, name):
        return self.act("records/create", key, kind=kind, name=name)["thing"]

    def digest(self, result):
        return result["act"]["act_digest"]

    def test_the_owner_s_software_day(self):
        owner = self.thing("t1", "person", "Owner")
        company = self.thing("t2", "company", "Own Company")
        desk = self.thing("t3", "place", "Desk")
        tqt = self.thing("t4", "device", "tqt")
        device = Device(tqt, bytes([21]) * 32)
        self.act("records/pair", "pair", thing=tqt, holder=owner,
                 public_key=device.public_key, after_sync="clear")

        # a question, sharpened, reviewed, sent, answered and joined
        ids = []
        for n, text in enumerate(("which library?", "which CSV library?")):
            r = self.w.call("/api/questions/capture", {
                "board": self.board, "principal": "morgen", "text": text,
                "request_key": f"q{n}", "topic": "stream"})
            ids.append(r["capture"]["act_digest"])
        rough, sharp = ids
        self.act("preparation/revise", "rev", question=rough, revision=sharp)
        bundle = self.digest(self.act(
            "preparation/bundle", "bun", purpose="choose a library",
            outcomes="one named library",
            questions=[{"question": sharp, "framing": "no new dependency"}]))
        early = self.send("preparation/dispatch", bundle=bundle,
                          agent="claude", request_key="d0",
                          principal="morgen", declare_kinds=True)
        self.assertEqual(early["rule"], "preparation.not-ready")
        self.act("preparation/review_question", "rq", question=sharp,
                 decision="accept")
        self.act("preparation/review_bundle", "rb", bundle=bundle,
                 decision="accept")
        sent = self.send("preparation/dispatch", bundle=bundle, agent="claude",
                         request_key="d1", principal="morgen",
                         declare_kinds=True)
        self.assertEqual(sent["status"], "accepted", sent)
        dispatch = sent["made"][0]["act"]["act_digest"]
        answer = self.digest(self.act(
            "returns/submit", "ret", dispatch_digest=dispatch,
            agent="claude", text="the standard csv module"))
        verdict = self.digest(self.act(
            "review/accept", "acc", return_digest=answer, reason="agreed"))
        join = self.digest(self.act(
            "review/join", "join", return_digest=answer,
            review_digest=verdict, reason="decided"))
        self.act("register/apply", "reg", register="decisions", join=join,
                 changes=[{"id": "csv", "set": {"choice": "standard csv"}}])
        with open(self.dir / "registers" / self.board / "decisions.csv",
                  newline="") as f:
            self.assertEqual([r["choice"] for r in csv.DictReader(f)],
                             ["standard csv"])

        # a job goes out to the device and work comes back
        job = self.digest(self.act(
            "jobs/assign", "job", instruction="Write the CSV export",
            assignee=owner, customer=company, place=desk, due=DAY))
        out = self.act("sync/send", "send", device=tqt, start=DAY, end=DAY)
        self.assertEqual([j["id"] for j in out["payload"]["jobs"]], [job])
        device.record("report", kind="time", text="export", job=job,
                      start=f"{DAY}T09:00", end=f"{DAY}T11:30")
        device.record("report", job=job, kind="done", text="export works")
        device.record("report", job="sha256:" + "0" * 64, kind="note",
                      text="points nowhere")
        # the repeat holds only what was not proven the first time
        for attempt, status in (("first", "partial"), ("repeat", "refused")):
            got = self.send("sync/receive", device=tqt,
                            records=device.outbox(), principal="morgen",
                            request_key=attempt, declare_kinds=True)
            self.assertEqual(got["status"], status, got)
            device.accept(got["receipt"], got["receipt"]["body"]["station"])
        self.assertEqual([r["origin"]["text"] for r in device.outbox()],
                         ["points nowhere"])

        # the owner reviews what arrived, then reads the day
        waiting = self.send("register/digest")["reports_waiting"]
        self.assertEqual(len(waiting), 2)
        for n, report in enumerate(waiting):
            self.act("jobs/accept", f"ok{n}", report=report)
        jobs = self.send("jobs/list")["items"]
        self.assertEqual([(j["status"], j["minutes"]) for j in jobs],
                         [("done", 150)])
        (self.dir / "reports").write_text("in the way")
        blocked = self.send("report/make", start=DAY, end=DAY,
                            request_key="day", principal="morgen",
                            declare_kinds=True)
        self.assertEqual(blocked["status"], "partial", blocked)
        (self.dir / "reports").unlink()
        day = self.act("report/make", "day2", start=DAY, end=DAY)
        for line in ("Total: 2 h 30 min", "- Own Company: 2 h 30 min",
                     "Write the CSV export (Own Company): done"):
            self.assertIn(line, pathlib.Path(day["file"]).read_text())
        self.assertTrue(self.w.call("/api/writer/verify",
                                    {"board": self.board})["ok"])


if __name__ == "__main__":
    unittest.main()
