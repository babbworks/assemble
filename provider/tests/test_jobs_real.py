"""Jobs, reports, delegation and schedules against the real Stream Writer."""
import os
import pathlib
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
sys.path.append(str(HERE.parent.parent))
import support  # noqa: E402
from provider import handle  # noqa: E402
from core import identity  # noqa: E402
from jobs.service import JobsService  # noqa: E402

ROOT = os.environ.get("STREAM_REPO")
SECRET = bytes([5]) * 32


@unittest.skipUnless(ROOT, "needs STREAM_REPO")
class Jobs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.w = support.RealWriter(pathlib.Path(ROOT)).start()

    @classmethod
    def tearDownClass(cls):
        cls.w.stop()

    def setUp(self):
        self.board = "job-" + str(abs(hash(self.id())))[:8]
        r = self.w.call("/api/writer/provision",
                        {"board": self.board, "owner": "morgen"})
        self.assertEqual(r["status"], "accepted", r)
        self.n = 0
        self.ada = self.thing("person", "Ada")
        self.cafe = self.thing("customer", "Orchard Cafe")
        self.yard = self.thing("place", "Yard")

    def call(self, service, operation, reading=False, **body):
        body.setdefault("board", self.board)
        body.setdefault("viewer_envelope",
                        self.w.viewer_envelope(body["board"]))
        if not reading:
            self.n += 1
            body.setdefault("request_key", f"k{self.n}")
            body.setdefault("principal", "morgen")
            body.setdefault("declare_kinds", True)
        return handle({"path": f"/api/{service}/{operation}", "body": body},
                      backend=self.w.call)

    def ok(self, operation, **body):
        r = self.call("jobs", operation, **body)
        self.assertEqual(r["status"], "accepted", r)
        return r["act"]["act_digest"]

    def refused(self, rule, operation, **body):
        n = len(self.w.log(self.board))
        r = self.call("jobs", operation, **body)
        self.assertEqual((r["status"], r.get("rule")), ("refused", rule), r)
        self.assertEqual(len(self.w.log(self.board)), n)

    def thing(self, kind, name):
        r = self.call("records", "create", kind=kind, name=name)
        self.assertEqual(r["status"], "accepted", r)
        return r["thing"]

    def assign(self, **kw):
        fields = dict(instruction="Fix the gate", assignee=self.ada,
                      customer=self.cafe, place=self.yard, due="2026-12-31")
        fields.update(kw)
        return self.ok("assign", **fields)

    def worked(self, start, end, job=None):
        kw = {"job": job} if job else {"customer": self.cafe}
        return self.ok("report", kind="time", text="work", start=start,
                       end=end, **kw)

    def hours(self, **kw):
        r = self.call("jobs", "hours", reading=True, **kw)
        self.assertEqual(r["status"], "read", r)
        return r

    def period(self, **kw):
        r = self.call("records", "period", **kw)
        self.assertEqual(r["status"], "accepted", r)

    def test_hours_are_totalled_over_a_week_from_monday_by_default(self):
        job = self.assign()
        self.worked("2026-12-28T09:00", "2026-12-28T10:30", job)  # Monday
        self.worked("2027-01-03T23:00", "2027-01-04T01:00")       # Sunday
        self.worked("2027-01-04T09:00", "2027-01-04T10:00")       # next week
        self.ok("rule", review="auto")
        r = self.hours(on="2026-12-30")
        self.assertEqual((r["start"], r["end"]),
                         ("2026-12-28", "2027-01-03"))
        self.assertEqual(r["waiting"], 210)  # not accepted yet: not counted
        self.assertEqual(r["minutes"], 0)
        for report in self.call("jobs", "reports", reading=True)["items"]:
            self.ok("accept", report=report["id"])
        r = self.hours(on="2026-12-30")
        self.assertEqual((r["minutes"], r["waiting"]), (210, 0))
        self.assertEqual(r["by_day"],
                         {"2026-12-28": 90, "2027-01-03": 120})
        self.assertEqual(r["by_customer"], {self.cafe: 210})
        self.assertEqual(r["by_person"], {self.ada: 90, "": 120})

    def test_a_week_may_start_on_another_day_or_a_period_be_days(self):
        self.period(days=7, anchor="2026-12-27")  # a Sunday
        r = self.hours(on="2027-01-02")
        self.assertEqual((r["start"], r["end"]),
                         ("2026-12-27", "2027-01-02"))
        self.period(days=3, anchor="2026-12-28")
        r = self.hours(on="2026-12-27")  # before the anchor
        self.assertEqual((r["start"], r["end"]),
                         ("2026-12-25", "2026-12-27"))

    def test_a_device_may_keep_its_own_period(self):
        watch = self.thing("device", "watch")
        self.period(days=3, anchor="2026-12-28", thing=watch)
        self.assertEqual(self.hours(on="2026-12-30", device=watch)["end"],
                         "2026-12-30")
        self.assertEqual(self.hours(on="2026-12-30")["end"], "2027-01-03")

    def test_a_period_needs_whole_days_and_a_real_date(self):
        for kw in ({"days": 0, "anchor": "2026-12-28"},
                   {"days": True, "anchor": "2026-12-28"},
                   {"days": 7, "anchor": "monday"},
                   {"days": 7, "anchor": "2026-12-28", "thing": self.ada}):
            r = self.call("records", "period", **kw)
            self.assertEqual((r["status"], r.get("rule")),
                             ("refused", "records.period"), r)
        r = self.call("jobs", "hours", reading=True, on="soon")
        self.assertEqual((r["status"], r.get("rule")),
                         ("refused", "jobs.date"), r)

    def jobs(self, **kw):
        r = self.call("jobs", "list", reading=True, **kw)
        self.assertEqual(r["status"], "read", r)
        return {j["id"]: j for j in r["items"]}

    def status(self, job):
        return self.jobs()[job]["status"]

    def pair(self, person, secret=SECRET):
        device = self.thing("device", "tqt")
        r = self.call("records", "pair", thing=device, holder=person,
                      public_key=identity.public_key_hex(secret))
        self.assertEqual(r["status"], "accepted", r)
        self.pairing = r["act"]["act_digest"]
        return device

    def signed(self, operation, device, counter, secret=SECRET, **fields):
        origin = {"device": device, "counter": counter,
                  "action": operation, **fields}
        return self.call("jobs", operation, origin=origin,
                         signature=identity.sign_record(secret, origin),
                         **fields)

    # -- assigning -----------------------------------------------------
    def test_a_job_names_who_what_when_for_whom_and_where(self):
        job = self.assign()
        item = self.jobs()[job]
        self.assertEqual(
            (item["instruction"], item["assignee"], item["customer"],
             item["place"], item["due"], item["status"]),
            ("Fix the gate", self.ada, self.cafe, self.yard, "2026-12-31",
             "assigned"))

    def test_every_named_thing_must_exist_and_be_the_right_kind(self):
        base = dict(instruction="x", assignee=self.ada, customer=self.cafe,
                    place=self.yard, due="2026-12-31")
        for change, rule in (
                (dict(customer=self.yard), "jobs.customer"),
                (dict(place=self.cafe), "jobs.place"),
                (dict(assignee=self.cafe), "jobs.assignee"),
                (dict(due="next week"), "jobs.date"),
                (dict(instruction="  "), "jobs.text")):
            self.refused(rule, "assign", **{**base, **change})

    def test_acknowledgement_is_asked_per_job(self):
        job = self.assign(ack_required=True)
        self.assertEqual(self.status(job), "awaiting-ack")
        self.ok("ack", job=job)
        self.assertEqual(self.status(job), "assigned")

    # -- reporting and review ------------------------------------------
    def test_a_report_counts_only_once_accepted(self):
        job = self.assign()
        report = self.ok("report", job=job, kind="done", text="Fixed")
        self.assertEqual(self.status(job), "reported")
        self.ok("accept", report=report)
        self.assertEqual(self.status(job), "done")

    def test_a_refused_report_leaves_the_job_open(self):
        job = self.assign()
        report = self.ok("report", job=job, kind="done", text="Fixed")
        self.ok("refuse_report", report=report, reason="still loose")
        self.assertEqual(self.status(job), "assigned")

    def test_a_board_set_to_auto_accepts_what_the_owner_enters(self):
        self.ok("rule", review="auto")
        job = self.assign()
        self.ok("report", job=job, kind="done", text="Fixed")
        self.assertEqual(self.status(job), "done")

    def test_under_auto_an_unsigned_device_report_still_waits(self):
        self.ok("rule", review="auto")
        device = self.pair(self.ada)
        job = self.assign()
        origin = {"device": device, "counter": 1, "action": "report",
                  "job": job, "kind": "done", "text": "Fixed"}
        self.ok("report", job=job, kind="done", text="Fixed", origin=origin)
        self.assertEqual(self.status(job), "reported")
        r = self.signed("report", device, 2, job=job, kind="done",
                        text="Fixed now")
        self.assertEqual(r["status"], "accepted", r)
        self.assertEqual(self.status(job), "done")

    def test_time_is_recorded_and_a_correction_replaces_it_when_accepted(self):
        job = self.assign()
        first = self.ok("report", job=job, kind="time", text="gate",
                        start="2026-12-30T09:00", end="2026-12-30T10:00")
        self.ok("accept", report=first)
        self.assertEqual(self.jobs()[job]["minutes"], 60)
        fix = self.ok("report", job=job, kind="time", text="gate",
                      start="2026-12-30T09:00", end="2026-12-30T09:30",
                      corrects=first)
        self.assertEqual(self.jobs()[job]["minutes"], 60)  # not yet
        self.ok("accept", report=fix)
        self.assertEqual(self.jobs()[job]["minutes"], 30)

    def test_a_device_cannot_correct_anothers_time_without_review(self):
        self.ok("rule", review="auto")
        ours = self.pair(self.ada)
        bo = self.thing("person", "Bo")
        other = bytes([6]) * 32
        theirs = self.thing("device", "other")
        self.assertEqual(self.call(
            "records", "pair", thing=theirs, holder=bo,
            public_key=identity.public_key_hex(other))["status"], "accepted")
        first = self.worked("2026-12-30T09:00", "2026-12-30T10:00")
        fix = dict(kind="time", text="x", start="2026-12-30T09:00",
                   end="2026-12-30T09:01", corrects=first)
        r = self.signed("report", theirs, 1, secret=other, **fix)
        self.assertEqual(r["status"], "accepted", r)
        total = self.hours(on="2026-12-30")
        self.assertEqual((total["minutes"], total["waiting"]), (60, 1))
        self.ok("accept", report=r["act"]["act_digest"])
        self.assertEqual(self.hours(on="2026-12-30")["minutes"], 1)

    def test_a_device_may_correct_its_holders_own_time(self):
        self.ok("rule", review="auto")
        ours = self.pair(self.ada)
        fields = dict(kind="time", text="x", start="2026-12-30T09:00",
                      end="2026-12-30T10:00", customer=self.cafe)
        first = self.signed("report", ours, 1, **fields)["act"]["act_digest"]
        r = self.signed("report", ours, 2, corrects=first,
                        **{**fields, "end": "2026-12-30T09:30"})
        self.assertEqual(r["status"], "accepted", r)
        self.assertEqual(self.hours(on="2026-12-30")["minutes"], 30)

    def test_a_correction_is_of_the_same_kind(self):
        first = self.worked("2026-12-30T09:00", "2026-12-30T10:00")
        self.refused("jobs.report", "report", kind="note", text="gone",
                     corrects=first)

    def test_times_are_written_one_way(self):
        for start, end in (("20261230T090000Z", "20261230T100000Z"),
                           ("2026-12-30 09:00", "2026-12-30 10:00")):
            self.refused("jobs.time", "report", customer=self.cafe,
                         kind="time", text="x", start=start, end=end)

    def test_a_period_at_the_edge_of_the_calendar_is_refused(self):
        for on in ("9999-12-31",):  # its week ends in year 10000
            r = self.call("jobs", "hours", reading=True, on=on)
            self.assertEqual((r["status"], r.get("rule")),
                             ("refused", "jobs.date"), r)

    def test_times_must_be_in_order(self):
        job = self.assign()
        self.refused("jobs.time", "report", job=job, kind="time", text="x",
                     start="2026-12-30T10:00", end="2026-12-30T09:00")

    def test_a_signed_report_must_match_what_the_device_signed(self):
        device = self.pair(self.ada)
        job = self.assign()
        origin = {"device": device, "counter": 1, "action": "report",
                  "job": job, "kind": "note", "text": "ok"}
        signature = identity.sign_record(SECRET, origin)
        self.refused("jobs.origin-mismatch", "report", job=job, kind="done",
                     text="ok", origin=origin, signature=signature)
        self.ok("report", job=job, kind="note", text="ok", origin=origin,
                signature=signature)
        # the same device record is not taken twice
        self.refused("jobs.counter-used", "report", job=job, kind="note",
                     text="ok", origin=origin, signature=signature)

    def test_revoking_a_key_does_not_undo_accepted_work(self):
        self.ok("rule", review="auto")
        device = self.pair(self.ada)
        job = self.assign()
        r = self.signed("report", device, 1, job=job, kind="done",
                        text="Fixed")
        self.assertEqual(r["status"], "accepted", r)
        self.assertEqual(self.status(job), "done")
        r = self.call("records", "unpair", pairing=self.pairing)
        self.assertEqual(r["status"], "accepted", r)
        self.assertEqual(self.status(job), "done")

    def test_a_malformed_report_in_the_log_does_not_stop_reading(self):
        job = self.assign()
        for n, data in enumerate((
                {"job": job, "kind": "time", "start": 5, "end": None},
                {"job": ["x"], "kind": "done"})):
            env = JobsService(None).envelope(
                "jobs.report", "report",
                {"principal": "morgen", "board": self.board}, f"raw{n}",
                "x", [], data)
            r = self.w.call("/api/writer/submit", {"envelope": env})
            self.assertEqual(r["status"], "accepted", r)
        self.ok("rule", review="auto")
        self.assertEqual(self.jobs()[job]["minutes"], 0)

    # -- delegation ----------------------------------------------------
    def test_a_delegate_may_accept_only_with_the_right_and_a_signature(self):
        device = self.pair(self.ada)
        job = self.assign()
        report = self.ok("report", job=job, kind="done", text="Fixed")
        r = self.signed("accept", device, 1, report=report, by=self.ada)
        self.assertEqual(r.get("rule"), "jobs.not-delegated", r)
        self.ok("rule", review="required", self_review="allowed")
        granted = self.ok("delegate", person=self.ada, rights=["accept"])
        self.refused("jobs.not-delegated", "accept", report=report,
                     by=self.ada)  # no signature
        r = self.signed("accept", device, 2, report=report, by=self.ada)
        self.assertEqual(r["status"], "accepted", r)
        self.assertEqual(self.status(job), "done")
        self.ok("undelegate", delegation=granted)
        r = self.signed("accept", device, 3, report=report, by=self.ada)
        self.assertEqual(r.get("rule"), "jobs.not-delegated", r)

    def delegate(self, name, secret):
        person = self.thing("person", name)
        device = self.pair(person, secret)
        self.ok("delegate", person=person, rights=["accept"])
        return person, device

    def test_a_delegate_does_not_review_their_own_work(self):
        key = bytes([11]) * 32
        ada_device = self.pair(self.ada)
        self.ok("delegate", person=self.ada, rights=["accept"])
        bo, bo_device = self.delegate("Bo", key)
        job = self.assign()
        report = self.ok("report", job=job, kind="done", text="Fixed")
        r = self.signed("accept", ada_device, 1, report=report, by=self.ada)
        self.assertEqual(r.get("rule"), "jobs.self-review", r)
        r = self.signed("accept", bo_device, 1, key, report=report, by=bo)
        self.assertEqual(r["status"], "accepted", r)

    def test_the_holder_of_an_assigned_device_counts_as_its_author(self):
        key = bytes([11]) * 32
        bo, device = self.delegate("Bo", key)
        job = self.assign(assignee=device)
        report = self.ok("report", job=job, kind="done", text="Fixed")
        r = self.signed("accept", device, 1, key, report=report, by=bo)
        self.assertEqual(r.get("rule"), "jobs.self-review", r)

    def test_an_unsigned_device_report_is_for_the_owner_to_review(self):
        key = bytes([11]) * 32
        bo, device = self.delegate("Bo", key)
        origin = {"device": device, "counter": 1, "action": "report",
                  "kind": "note", "text": "who wrote this"}
        report = self.ok("report", kind="note", text="who wrote this",
                         origin=origin)
        r = self.signed("accept", device, 2, key, report=report, by=bo)
        self.assertEqual(r.get("rule"), "jobs.self-review", r)
        self.ok("accept", report=report)

    def test_a_delegate_cannot_overturn_a_review(self):
        key = bytes([11]) * 32
        bo, bo_device = self.delegate("Bo", key)
        job = self.assign()
        report = self.ok("report", job=job, kind="done", text="Fixed")
        self.ok("refuse_report", report=report, reason="loose")
        r = self.signed("accept", bo_device, 1, key, report=report, by=bo)
        self.assertEqual(r.get("rule"), "jobs.reviewed", r)
        self.ok("accept", report=report)  # the owner may
        self.assertEqual(self.status(job), "done")

    def test_a_device_cannot_act_as_the_owner_by_leaving_out_who(self):
        device = self.pair(self.ada)
        job = self.assign()
        report = self.ok("report", job=job, kind="done", text="Fixed")
        n = len(self.w.log(self.board))
        r = self.signed("accept", device, 1, report=report)  # no `by`
        self.assertEqual(r.get("rule"), "jobs.not-delegated", r)
        origin = {"device": device, "counter": 2, "action": "accept",
                  "report": report}
        r = self.call("jobs", "accept", report=report, origin=origin)
        self.assertEqual(r.get("rule"), "jobs.not-delegated", r)
        self.assertEqual(len(self.w.log(self.board)), n)

    def test_a_delegated_record_must_name_who_the_request_names(self):
        device = self.pair(self.ada)
        job = self.assign()
        report = self.ok("report", job=job, kind="done", text="Fixed")
        origin = {"device": device, "counter": 1, "action": "report",
                  "job": job, "kind": "note", "text": "ok",
                  "corrects": report}
        self.refused("jobs.origin-mismatch", "report", job=job, kind="note",
                     text="ok", origin=origin,
                     signature=identity.sign_record(SECRET, origin))

    def test_only_a_report_may_arrive_from_a_device_unsigned(self):
        device = self.pair(self.ada)
        job = self.assign(ack_required=True)
        origin = {"device": device, "counter": 1, "action": "ack",
                  "job": job}
        self.refused("jobs.signature", "ack", job=job, origin=origin)

    # -- schedules -----------------------------------------------------
    def test_a_schedule_makes_each_job_once(self):
        sched = self.ok("schedule", instruction="Daily check",
                        assignee=self.ada, customer=self.cafe,
                        place=self.yard, every="day", start="2026-12-28")
        for _ in range(2):
            r = self.call("jobs", "generate", schedule=sched,
                          start="2026-12-28", end="2026-12-30")
            self.assertEqual(r["status"], "accepted", r)
        self.assertEqual(sorted(j["due"] for j in self.jobs().values()),
                         ["2026-12-28", "2026-12-29", "2026-12-30"])

    def test_a_weekly_schedule_keeps_its_weekday(self):
        sched = self.ok("schedule", instruction="Weekly visit",
                        assignee=self.ada, customer=self.cafe,
                        place=self.yard, every="week", start="2026-12-30")
        self.call("jobs", "generate", schedule=sched, start="2026-12-01",
                  end="2027-01-14")
        self.assertEqual(sorted(j["due"] for j in self.jobs().values()),
                         ["2026-12-30", "2027-01-06", "2027-01-13"])

    def test_list_filters_by_person_and_due_date(self):
        self.assign(due="2026-12-30")
        self.assign(due="2027-01-05")
        self.assertEqual([j["due"] for j in self.jobs(
            assignee=self.ada, start="2027-01-01", end="2027-01-07").values()],
            ["2027-01-05"])


if __name__ == "__main__":
    unittest.main()
