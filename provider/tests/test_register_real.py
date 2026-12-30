"""Review digest and CSV register against the real Stream Writer."""
import csv
import os
import pathlib
import stat
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
sys.path.append(str(HERE.parent.parent))
import support  # noqa: E402
from provider import handle  # noqa: E402
from register.service import Register as Service  # noqa: E402

ROOT = os.environ.get("STREAM_REPO")


@unittest.skipUnless(ROOT, "needs STREAM_REPO")
class Register(unittest.TestCase):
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
        os.environ["ASSEMBLE_REGISTER_DIR"] = tmp.name
        self.addCleanup(os.environ.pop, "ASSEMBLE_REGISTER_DIR", None)
        self.board = "reg-" + str(abs(hash(self.id())))[:8]
        r = self.w.call("/api/writer/provision",
                        {"board": self.board, "owner": "morgen"})
        self.assertEqual(r["status"], "accepted", r)
        self.n = 0

    def call(self, path, reading=False, **body):
        body.setdefault("board", self.board)
        body.setdefault("viewer_envelope",
                        self.w.viewer_envelope(self.board))
        if not reading:
            self.n += 1
            body.setdefault("request_key", f"k{self.n}")
        return handle({"path": path, "body": body}, backend=self.w.call)

    def act(self, path, **body):
        r = self.call(path, **body)
        self.assertEqual(r["status"], "accepted", r)
        return r["act"]["act_digest"]

    def returned(self):
        self.n += 1
        text = f"finding {self.n}"
        cap = self.w.call("/api/questions/capture", {
            "board": self.board, "principal": "morgen", "text": f"what {self.n}?",
            "request_key": f"cap{self.n}", "topic": "stream"})
        dispatch = self.act("/api/dispatch/assign", principal="morgen",
                            capture_digest=cap["capture"]["act_digest"],
                            agent="claude", declare_kinds=True)
        return self.act("/api/returns/submit", dispatch_digest=dispatch,
                        agent="claude", text=text)

    def joined(self):
        ret = self.returned()
        review = self.act("/api/review/accept", principal="morgen",
                          return_digest=ret, reason="ok",
                          declare_kinds=True)
        return self.act("/api/review/join", principal="morgen",
                        return_digest=ret, review_digest=review,
                        reason="promote", declare_kinds=True)

    def apply(self, join, changes, register="suppliers", **kw):
        return self.call("/api/register/apply", principal="morgen",
                         register=register, join=join, changes=changes,
                         declare_kinds=True, **kw)

    def rows(self, register="suppliers"):
        path = self.dir / self.board / f"{register}.csv"
        with open(path, newline="") as f:
            return list(csv.DictReader(f))

    def digest(self):
        r = self.call("/api/register/digest", reading=True)
        self.assertEqual(r["status"], "read", r)
        return r

    def test_a_joined_change_is_written_to_the_csv(self):
        join = self.joined()
        r = self.apply(join, [{"id": "s1", "set": {"name": "Ada Ltd",
                                                   "town": "Erie"}}])
        self.assertEqual(r["status"], "accepted", r)
        self.assertEqual(self.rows(), [{"id": "s1", "name": "Ada Ltd",
                                        "town": "Erie", "source": join}])
        path = self.dir / self.board / "suppliers.csv"
        self.assertEqual(stat.S_IMODE(path.stat().st_mode), 0o600)

    def test_later_changes_update_and_remove_rows(self):
        first, second = self.joined(), self.joined()
        self.apply(first, [{"id": "s1", "set": {"name": "Ada"}},
                           {"id": "s2", "set": {"name": "Bo"}}])
        self.apply(second, [{"id": "s1", "set": {"town": "Erie"}},
                            {"id": "s2", "remove": True}])
        self.assertEqual(self.rows(), [{"id": "s1", "name": "Ada",
                                        "town": "Erie", "source": second}])

    def test_a_join_is_applied_once_and_a_repeat_writes_nothing(self):
        join = self.joined()
        change = [{"id": "s1", "set": {"name": "Ada"}}]
        self.apply(join, change, request_key="go")
        n = len(self.w.log(self.board))
        self.assertEqual(self.apply(join, change,
                                    request_key="go")["status"], "accepted")
        r = self.apply(join, change)
        self.assertEqual(r["rule"], "register.already-applied", r)
        self.assertEqual(len(self.w.log(self.board)), n)

    def test_only_a_real_join_and_well_formed_changes_are_taken(self):
        ret, join = self.returned(), self.joined()
        ok = [{"id": "s1", "set": {"name": "Ada"}}]
        for rule, args in (
                ("register.not-joined", (ret, ok)),
                ("register.name", (join, ok, "../x")),
                ("register.changes", (join, [{"id": "s1"}])),
                ("register.changes", (join, [{"id": "s1",
                                              "set": {"id": "other"}}])),
                ("register.changes", (join, []))):
            r = self.apply(*args)
            self.assertEqual(r.get("rule", r.get("reason")) if args[1]
                             else "register.changes", rule, r)
        self.assertFalse((self.dir / self.board).exists())

    def test_a_value_cannot_become_a_spreadsheet_formula(self):
        self.apply(self.joined(), [{"id": "=1+1", "set": {
            "name": "@cmd", "note": "-2+3", "balance": "-12.50"}}])
        row = self.rows()[0]
        self.assertEqual((row["id"], row["name"], row["note"],
                          row["balance"]),
                         ("'=1+1", "'@cmd", "'-2+3", "-12.50"))

    def test_a_formula_cannot_hide_behind_a_separator_or_space(self):
        self.apply(self.joined(), [{"id": "s1", "set": {
            "a": "x;=1+1", "b": "  =2+2", "c": "see, @cmd", "d": "a; fine"}}])
        row = self.rows()[0]
        self.assertEqual((row["a"], row["b"], row["c"], row["d"]),
                         ("x;'=1+1", "'  =2+2", "see, '@cmd", "a; fine"))
        r = self.apply(self.joined(), [{"id": "s2", "set": {"a": "x\n=1"}}])
        self.assertEqual(r.get("rule"), "register.changes", r)

    def test_no_reading_of_the_file_shows_a_formula(self):
        nasty = ['x";=1+1', 'x;"=1+1', 'x; " \' =1', '"=1', '" ;" @a', "a|+b",
                 'q",=1', '""; -x']
        self.apply(self.joined(), [{"id": f"s{i}", "set": {"v": v}}
                                   for i, v in enumerate(nasty)])
        text = (self.dir / self.board / "suppliers.csv").read_text()
        for delimiter in (",", ";", "|"):
            for row in csv.reader(text.splitlines(), delimiter=delimiter):
                for field in row:
                    self.assertNotIn(field.lstrip(' "')[:1],
                                     ("=", "+", "-", "@"), (delimiter, field))

    def test_an_act_written_straight_to_the_log_is_held_to_the_same_rules(
            self):
        join = self.joined()
        self.apply(self.joined(), [{"id": "s1", "set": {"name": "Ada"}}])
        for n, (register, changes) in enumerate((
                ("suppliers", [{"id": "s2", "set": {"=cmd": "x"}}]),
                ("suppliers", [{"id": "s3", "set": {"name": ["x"]}}]),
                ("suppliers", [{"id": ["s4"], "set": {"name": "x"}}]),
                ("../x", [{"id": "s5", "set": {"name": "x"}}]))):
            env = Service(None).envelope(
                "register.apply", "apply",
                {"principal": "morgen", "board": self.board}, f"raw{n}",
                "applied", [join], {"register": register, "join": join,
                                    "changes": changes})
            r = self.w.call("/api/writer/submit", {"envelope": env})
            self.assertEqual(r["status"], "accepted", r)
        r = self.call("/api/register/export", principal="morgen",
                      register="suppliers")
        self.assertEqual(r["status"], "accepted", r)
        self.assertEqual([(x["id"], x["name"]) for x in self.rows()],
                         [("s1", "Ada")])

    def test_the_file_is_rebuilt_from_the_log(self):
        self.apply(self.joined(), [{"id": "s1", "set": {"name": "Ada"}}])
        before = self.rows()
        (self.dir / self.board / "suppliers.csv").write_text("damaged")
        r = self.call("/api/register/export", principal="morgen",
                      register="suppliers")
        self.assertEqual(r["status"], "accepted", r)
        self.assertEqual(self.rows(), before)

    def test_the_digest_lists_what_waits_for_whom(self):
        waiting = self.returned()
        join = self.joined()
        seen = self.digest()
        self.assertEqual(seen["unreviewed_returns"], [waiting])
        self.assertEqual(seen["joins_not_applied"], [join])
        self.apply(join, [{"id": "s1", "set": {"name": "Ada"}}])
        after = self.digest()
        self.assertEqual(after["joins_not_applied"], [])
        self.assertNotEqual(after["digest"], seen["digest"])


if __name__ == "__main__":
    unittest.main()
