"""Money entries, journals and balances against the real Stream Writer."""
import os
import pathlib
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import support  # noqa: E402
from provider import handle  # noqa: E402
from money.phrases import PHRASES  # noqa: E402

ROOT = os.environ.get("STREAM_REPO")


class Phrases(unittest.TestCase):
    def test_every_phrase_moves_one_debit_and_one_credit(self):
        from money.fold import legs
        self.assertEqual(len(PHRASES), 56)
        for ident in PHRASES:
            self.assertEqual(sorted(leg["side"] for leg in legs(ident, 5)),
                             ["credit", "debit"], ident)


@unittest.skipUnless(ROOT, "needs STREAM_REPO")
class Money(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.w = support.RealWriter(pathlib.Path(ROOT)).start()

    @classmethod
    def tearDownClass(cls):
        cls.w.stop()

    def setUp(self):
        self.board = "cash-" + str(abs(hash(self.id())))[:8]
        r = self.w.call("/api/writer/provision",
                        {"board": self.board, "owner": "morgen"})
        self.assertEqual(r["status"], "accepted", r)
        self.n = 0

    def call(self, path, reading=False, **body):
        body.setdefault("board", self.board)
        body.setdefault("viewer_envelope",
                        self.w.viewer_envelope(body["board"]))
        if not reading:
            self.n += 1
            body.setdefault("request_key", f"k{self.n}")
            body.setdefault("principal", "morgen")
            body.setdefault("declare_kinds", True)
        return handle({"path": f"/api/{path}", "body": body},
                      backend=self.w.call)

    def ok(self, operation, **body):
        r = self.call(f"money/{operation}", **body)
        self.assertEqual(r["status"], "accepted", r)
        return r["act"]["act_digest"]

    def refused(self, rule, operation, **body):
        n = len(self.w.log(self.board))
        r = self.call(f"money/{operation}", **body)
        self.assertEqual((r["status"], r.get("rule")), ("refused", rule), r)
        self.assertEqual(len(self.w.log(self.board)), n)

    def journal(self, **kw):
        r = self.call("money/journal", reading=True, **kw)
        self.assertEqual(r["status"], "read", r)
        return r

    def spend(self, amount=1250, **kw):
        fields = dict(phrase="X01-U", amount=amount, date="2026-12-30",
                      note="seed")
        fields.update(kw)
        return self.ok("enter", **fields)

    def test_an_entry_becomes_a_journal_with_balances(self):
        self.ok("currency", code="CAD")
        self.ok("enter", phrase="X05-U", amount=10000, date="2026-12-29",
                note="mowing", second_account="Bank")
        self.spend(second_account="Bank")
        self.spend(second_account="Bank")  # the same purchase twice
        r = self.journal()
        self.assertEqual(r["currency"], "CAD")
        self.assertEqual([e["date"] for e in r["entries"]],
                         ["2026-12-29", "2026-12-30", "2026-12-30"])
        self.assertEqual(
            [(leg["side"], leg["category"], leg["account"], leg["amount"])
             for leg in r["entries"][1]["legs"]],
            [("debit", "Operating expense", "", 1250),
             ("credit", "Asset", "Bank", 1250)])
        self.assertEqual(r["balances"], [
            {"category": "Asset", "account": "Bank", "balance": 7500},
            {"category": "Operating expense", "account": "", "balance": 2500},
            {"category": "Operating income", "account": "",
             "balance": 10000}])

    def test_a_reversal_cancels_and_stays_visible(self):
        self.ok("currency", code="CAD")
        entry = self.spend()
        back = self.ok("reverse", entry=entry, reason="entered twice")
        r = self.journal()
        self.assertEqual([e["reverses"] for e in r["entries"]], [None, entry])
        self.assertEqual({b["balance"] for b in r["balances"]}, {0})
        self.refused("money.reversed", "reverse", entry=entry, reason="again")
        self.refused("money.reversed", "reverse", entry=back, reason="undo")

    def test_the_journal_can_be_limited_to_days(self):
        self.ok("currency", code="CAD")
        self.spend(date="2026-12-01")
        self.spend(amount=300)
        r = self.journal(start="2026-12-28", end="2027-01-03")
        self.assertEqual([e["amount"] for e in r["entries"]], [300])
        self.assertEqual(r["balances"][-1]["balance"], 300)

    def test_a_retry_records_once(self):
        self.ok("currency", code="CAD")
        a = self.spend(request_key="same")
        b = self.spend(request_key="same")
        self.assertEqual(a, b)
        self.assertEqual(len(self.journal()["entries"]), 1)

    def test_what_is_not_a_money_entry_is_refused(self):
        good = dict(phrase="X01-U", amount=5, date="2026-12-30", note="x")
        self.refused("money.currency", "enter", **good)  # none chosen yet
        self.refused("money.currency", "currency", code="dollars")
        self.ok("currency", code="CAD")
        for rule, change in (
                ("phrase", {"phrase": "Z99-U"}), ("phrase", {"phrase": ["X"]}),
                ("amount", {"amount": 0}), ("amount", {"amount": -5}),
                ("amount", {"amount": 12.5}), ("amount", {"amount": True}),
                ("amount", {"amount": 10 ** 16}),
                ("date", {"date": "yesterday"}),
                ("text", {"note": "a\nb"}),
                ("text", {"first_account": "x" * 200}),
                ("party", {"party": "sha256:" + "0" * 64})):
            self.refused(f"money.{rule}", "enter", **{**good, **change})

    def test_the_currency_stays_once_money_is_entered(self):
        self.ok("currency", code="CAD")
        self.ok("currency", code="USD")
        self.spend()
        self.refused("money.currency", "currency", code="CAD")


if __name__ == "__main__":
    unittest.main()
