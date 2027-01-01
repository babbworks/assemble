"""Time entered for another person, and two entries for one time."""
import unittest

from test_jobs_real import Jobs as Base, ROOT


@unittest.skipUnless(ROOT, "needs STREAM_REPO")
class Entries(Base):
    def setUp(self):
        super().setUp()
        self.ok("rule", review="auto")
        self.lead = self.thing("person", "Lead")
        self.crew = self.thing("profile", "Crew A")
        for member in (self.lead, self.ada):
            r = self.call("records", "include", profile=self.crew,
                          thing=member)
            self.assertEqual(r["status"], "accepted", r)

    def time(self, start, end, **kw):
        return self.ok("report", kind="time", text="work", start=start,
                       end=end, **kw)

    def rows(self):
        r = self.call("jobs", "reports", reading=True)
        return {x["id"]: x for x in r["items"]}

    def test_entering_for_another_needs_the_right_in_a_shared_group(self):
        kw = dict(kind="time", text="work", start="2026-12-30T07:00",
                  end="2026-12-30T08:00")
        self.refused("jobs.not-delegated", "report", by=self.lead,
                     **{"for": self.ada}, **kw)
        self.ok("delegate", person=self.lead, rights=["enter"],
                group=self.crew)
        outsider = self.thing("person", "Bo")
        self.refused("jobs.not-delegated", "report", by=self.lead,
                     **{"for": outsider}, **kw)
        ident = self.ok("report", by=self.lead, **{"for": self.ada}, **kw)
        row = self.rows()[ident]
        self.assertEqual((row["for"], row["by"], row["counts"]),
                         (self.ada, self.lead, True))

    def test_two_entries_for_one_time_count_once_until_chosen(self):
        self.ok("delegate", person=self.lead, rights=["enter"],
                group=self.crew)
        theirs = self.time("2026-12-30T07:00", "2026-12-30T12:00",
                           by=self.lead, **{"for": self.ada})
        self.assertTrue(self.rows()[theirs]["counts"])
        own = self.time("2026-12-30T07:20", "2026-12-30T12:00",
                        by=self.ada, **{"for": self.ada})
        rows = self.rows()
        self.assertEqual((rows[own]["counts"], rows[theirs]["counts"]),
                         (True, False))
        self.assertEqual(rows[own]["clash"], [theirs])
        self.assertEqual(rows[theirs]["clash"], [own])
        hours = self.call("jobs", "hours", reading=True, on="2026-12-30")
        self.assertEqual(hours["minutes"], 280, hours)
        # the one that lost is set aside, not waiting for anyone
        self.assertEqual(hours["waiting"], 0, hours)
        self.assertEqual((rows[theirs]["set_aside"], rows[own]["set_aside"]),
                         (True, False))

        self.ok("choose", report=theirs, over=own, by=self.ada)
        rows = self.rows()
        self.assertEqual((rows[own]["counts"], rows[theirs]["counts"]),
                         (False, True))
        self.assertEqual(rows[theirs]["clash"], [])
        self.ok("choose", report=own, over=theirs)  # and it can be redone
        rows = self.rows()
        self.assertEqual((rows[own]["counts"], rows[theirs]["counts"]),
                         (True, False))

    def test_who_may_choose(self):
        self.ok("delegate", person=self.lead, rights=["enter"],
                group=self.crew)
        theirs = self.time("2026-12-30T07:00", "2026-12-30T12:00",
                           by=self.lead, **{"for": self.ada})
        own = self.time("2026-12-30T08:00", "2026-12-30T12:00",
                        by=self.ada, **{"for": self.ada})
        self.refused("jobs.not-delegated", "choose", report=theirs, over=own,
                     by=self.lead)
        self.ok("delegate", person=self.lead, rights=["correct"],
                group=self.crew)
        self.ok("choose", report=theirs, over=own, by=self.lead)
        apart = self.time("2026-12-30T13:00", "2026-12-30T14:00",
                          by=self.ada, **{"for": self.ada})
        self.refused("jobs.no-clash", "choose", report=apart, over=own)


for _name in [n for n in vars(Base) if n.startswith("test_")]:
    setattr(Entries, _name, None)  # borrow the setup, not the tests
del Base

if __name__ == "__main__":
    unittest.main()
