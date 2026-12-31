"""What `bonjour send` writes is read by Assemble under the same ids.

Needs STREAM_REPO and BONJOUR_REPO; the Bonjour code is only imported."""
import contextlib
import io
import json
import os
import pathlib
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
sys.path.append(str(HERE.parent.parent))
import support  # noqa: E402
import provider  # noqa: E402
from genero import core  # noqa: E402

ROOT = os.environ.get("STREAM_REPO")
BONJOUR = os.environ.get("BONJOUR_REPO")


@unittest.skipUnless(ROOT and BONJOUR, "needs STREAM_REPO, BONJOUR_REPO")
class Join(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sys.path.append(str(pathlib.Path(BONJOUR) / "src"))
        from bonjour import cli
        cls.bonjour = staticmethod(cli.main)
        cls.w = support.RealWriter(pathlib.Path(ROOT)).start()

    @classmethod
    def tearDownClass(cls):
        cls.w.stop()

    def setUp(self):
        self.board = "bj-" + os.urandom(4).hex()
        self.assertEqual(self.w.call("/api/writer/provision", {
            "board": self.board, "owner": "morgen"})["status"], "accepted")
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.state = temp.name
        self.n = 0
        self.say("init", "--operator", "morgen")
        self.say("scope", "pin", self.board, "registry")
        # one operator name has one key: Bonjour signs with the station's
        pathlib.Path(self.state, "operator.key").write_bytes(
            support.OWNER_SEED)

    def say(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = self.bonjour(["--state", self.state, *args],
                                transport=self.w.call)
        self.assertFalse(code, out.getvalue())
        return json.loads(out.getvalue())

    def call(self, service, operation, **body):
        body.update(board=self.board,
                    viewer_envelope=self.w.viewer_envelope(self.board))
        if operation not in ("list", "participants"):
            self.n += 1
            body.update(request_key=f"k{self.n}", principal="morgen",
                        declare_kinds=True)
        r = provider.handle(
            {"path": f"/api/{service}/{operation}", "body": body},
            backend=self.w.call)
        self.assertIn(r["status"], ("accepted", "read"), r)
        return r

    def things(self):
        return {t["id"]: t for t in
                self.call("records", "list")["items"]}

    def test_new_named_and_same_arrive_under_bonjours_ids(self):
        ann = self.say("new", "person", "Ann")
        anne = self.say("new", "person", "Anne")
        nameless = self.say("new", "customer")
        bot = self.say("new", "agent", "helper")
        self.say("name", ann["number"], "Ann", "Reyes")
        self.say("same", ann["number"], anne["number"])
        sent = self.say("send")
        self.assertEqual((sent["waiting"], sent["problems"]), (0, []), sent)
        things = self.things()
        self.assertEqual(things[ann["id"]]["name"], "Ann Reyes")
        self.assertNotIn(anne["id"], things)
        self.assertEqual(things[ann["id"]]["merged"], [anne["id"]])
        self.assertEqual(things[nameless["id"]]["name"], nameless["number"])
        self.assertEqual(things[nameless["id"]]["kind"], "customer")
        self.assertEqual(core.code_of(bot["id"]), bot["code"])
        self.call("genero", "include", thing=bot["id"], inside=True)
        route = self.call("genero", "route", kind="note", text="Hello",
                          to=bot["id"])["routes"][0]
        self.assertTrue(route)


if __name__ == "__main__":
    unittest.main()
