import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from core.journal import read_board
from core.outcomes import Stop


class Folded:
    def __init__(self, owner):
        self.owner = owner


class ReadBoard(unittest.TestCase):
    def read(self, reply, owner="morgan", **kwargs):
        self.sent = []

        def call(path, body):
            self.sent.append((path, body))
            return reply
        return read_board(call, "dispatch.list", "demo",
                          lambda text, start: [], lambda records: Folded(owner),
                          **kwargs)

    def test_viewer_envelope_reaches_the_writer_unchanged(self):
        envelope = {"signed": "yes"}
        folded, journal = self.read({"acts_log": "j"}, viewer_envelope=envelope)
        self.assertEqual(journal, "j")
        self.assertEqual(self.sent, [("/api/writer/export-assemble",
                                      {"board": "demo", "viewer_envelope": envelope})])

    def test_backend_refusal_is_reported_as_refused(self):
        with self.assertRaises(Stop) as stop:
            self.read({"_http_status": 401, "error": "private reveal refused"})
        self.assertEqual(stop.exception.outcome["status"], "refused")
        self.assertEqual(stop.exception.outcome["rule"], "http-401")

    def test_board_without_genesis_is_refused(self):
        with self.assertRaises(Stop) as stop:
            self.read({"acts_log": "j"}, owner=None)
        self.assertEqual(stop.exception.outcome["rule"], "svc.board-unknown")


if __name__ == "__main__":
    unittest.main()
