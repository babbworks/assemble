"""Question revision and preparation against the real Stream Writer."""
import os
import pathlib
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import support  # noqa: E402
from provider import handle  # noqa: E402

ROOT = os.environ.get("STREAM_REPO")


@unittest.skipUnless(ROOT, "needs STREAM_REPO")
class Preparation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.w = support.RealWriter(pathlib.Path(ROOT)).start()

    @classmethod
    def tearDownClass(cls):
        cls.w.stop()

    def setUp(self):
        self.board = "pre-" + str(abs(hash(self.id())))[:8]
        r = self.w.call("/api/writer/provision",
                        {"board": self.board, "owner": "morgen"})
        self.assertEqual(r["status"], "accepted", r)
        self.n = 0

    def call(self, path, **body):
        body.setdefault("board", self.board)
        body.setdefault("viewer_envelope",
                        self.w.viewer_envelope(self.board))
        if not path.endswith("/list"):
            self.n += 1
            body.setdefault("request_key", f"k{self.n}")
            body.setdefault("principal", "morgen")
            body.setdefault("declare_kinds", True)
        return handle({"path": path, "body": body}, backend=self.w.call)

    def capture(self, text):
        self.n += 1
        r = self.w.call("/api/questions/capture", {
            "board": self.board, "principal": "morgen", "text": text,
            "request_key": f"cap{self.n}", "topic": "stream"})
        self.assertEqual(r["status"], "accepted", r)
        return r["capture"]["act_digest"]

    def ok(self, operation, **body):
        r = self.call(f"/api/preparation/{operation}", **body)
        self.assertEqual(r["status"], "accepted", r)
        return r["act"]["act_digest"]

    def refused(self, rule, operation, **body):
        n = len(self.w.log(self.board))
        r = self.call(f"/api/preparation/{operation}", **body)
        self.assertEqual((r["status"], r.get("rule")), ("refused", rule), r)
        self.assertEqual(len(self.w.log(self.board)), n)

    def view(self):
        r = self.call("/api/preparation/list")
        self.assertEqual(r["status"], "read", r)
        return r

    def bundle(self, questions, **kw):
        return self.ok("bundle", purpose="what changed this week",
                       outcomes="a dated list", questions=questions, **kw)

    def item(self, q, why="core"):
        return {"question": q, "framing": why}

    def the(self, table, ident):
        return {x["id"]: x for x in self.view()[table]}[ident]

    def test_a_revision_links_to_the_original_and_leaves_it(self):
        first, second = self.capture("cutoff?"), self.capture("cutoff, UK?")
        self.ok("revise", question=first, revision=second)
        self.assertEqual(self.the("questions", second)["revises"], first)
        self.assertEqual(self.the("questions", first)["superseded_by"], second)
        self.refused("preparation.superseded", "revise", question=first,
                     revision=self.capture("third"))

    def test_review_is_of_the_exact_wording(self):
        first, second = self.capture("cutoff?"), self.capture("cutoff, UK?")
        self.ok("review_question", question=first, decision="accept")
        self.ok("revise", question=first, revision=second)
        self.assertEqual(self.the("questions", first)["review"], "accept")
        self.assertIsNone(self.the("questions", second)["review"])

    def test_a_bundle_is_ready_only_when_it_and_its_questions_are_accepted(
            self):
        q = self.capture("cutoff?")
        b = self.bundle([self.item(q)])
        self.assertFalse(self.the("bundles", b)["ready"])
        self.ok("review_bundle", bundle=b, decision="accept")
        self.assertFalse(self.the("bundles", b)["ready"])
        self.ok("review_question", question=q, decision="accept")
        self.assertTrue(self.the("bundles", b)["ready"])

    def test_revising_a_question_makes_the_bundle_stale(self):
        q = self.capture("cutoff?")
        b = self.bundle([self.item(q)])
        self.ok("review_bundle", bundle=b, decision="accept")
        self.ok("review_question", question=q, decision="accept")
        self.ok("revise", question=q, revision=self.capture("cutoff, UK?"))
        seen = self.the("bundles", b)
        self.assertEqual((seen["ready"], seen["stale"]), (False, [q]))

    def test_a_replaced_bundle_needs_its_own_review(self):
        q = self.capture("cutoff?")
        self.ok("review_question", question=q, decision="accept")
        b = self.bundle([self.item(q)])
        self.ok("review_bundle", bundle=b, decision="accept")
        newer = self.bundle([self.item(q, "narrower")], revises=b)
        self.assertFalse(self.the("bundles", newer)["ready"])
        self.assertFalse(self.the("bundles", b)["ready"])

    def test_what_cannot_be_bundled(self):
        q = self.capture("cutoff?")
        for questions in ([self.item("sha256:" + "0" * 64)],
                          [self.item(q), self.item(q)], [{"question": q}]):
            self.refused("preparation.questions", "bundle", purpose="p",
                         outcomes="o", questions=questions)

    def test_only_a_ready_bundle_is_dispatched_and_only_once(self):
        a, c = self.capture("one?"), self.capture("two?")
        b = self.bundle([self.item(a), self.item(c)])
        self.refused("preparation.not-ready", "dispatch", bundle=b,
                     agent="claude")
        for q in (a, c):
            self.ok("review_question", question=q, decision="accept")
        self.ok("review_bundle", bundle=b, decision="accept")
        for _ in range(2):
            r = self.call("/api/preparation/dispatch", bundle=b,
                          agent="claude", request_key="go")
            self.assertEqual(r["status"], "accepted", r)
        listed = self.call("/api/dispatch/list")["items"]
        self.assertEqual(sorted(d["capture"]["digest"] for d in listed),
                         sorted([a, c]))


if __name__ == "__main__":
    unittest.main()
