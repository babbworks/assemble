"""Assemble services on child boards, against the real Stream Writer.
Needs a Stream that can open child boards. Demo data only."""
import os
import pathlib
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import support  # noqa: E402
import provider  # noqa: E402

ROOT = os.environ.get("STREAM_REPO")


def has_child_boards():
    return ROOT and "parent=None" in (pathlib.Path(ROOT) /
        "kernel/v0.1c/app/provision_service.py").read_text()


@unittest.skipUnless(has_child_boards(), "needs a Stream with child boards")
class ChildBoards(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.w = support.RealWriter(pathlib.Path(ROOT)).start()
        for body in ({"board": "co"}, {"board": "drains", "parent": "co"},
                     {"board": "west", "parent": "co", "own_log": True}):
            r = cls.w.call("/api/writer/provision",
                           {"owner": "morgen", **body})
            assert r["status"] == "accepted", r

    @classmethod
    def tearDownClass(cls):
        cls.w.stop()

    def req(self, board, path, **body):
        body.update(board=board,
                    viewer_envelope=self.w.viewer_envelope(board))
        return provider.handle({"path": path, "body": body},
                               backend=self.w.call)

    def test_each_board_keeps_its_own_services(self):
        for board in ("co", "drains", "west"):
            r = self.req(board, "/api/bank/add", text=f"About {board}?",
                         principal="morgen", request_key=f"q-{board}",
                         declare_kinds=True)
            self.assertEqual(r["status"], "accepted", (board, r))
            made = self.req(board, "/api/records/create", kind="place",
                            name=f"Demo {board}", principal="morgen",
                            request_key=f"r-{board}", declare_kinds=True)
            self.assertEqual(made["status"], "accepted", (board, made))
        for board in ("co", "drains", "west"):
            r = self.req(board, "/api/bank/list")
            self.assertEqual([q["text"] for q in r["items"]],
                             [f"About {board}?"], r)


if __name__ == "__main__":
    unittest.main()
