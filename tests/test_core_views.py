import json, pathlib, stat, sys, tempfile, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from core.journal import read_board
from core.outcomes import Stop
from core.views import RecordStore


def parse(text, start=0):
    """Toy journal: one line per record, "<sequence> <word>". Only a line
    feed ends a line, as in the real journal."""
    out = []
    for offset, line in enumerate(text.encode().splitlines()):
        number, word = line.decode().split(" ", 1)
        if int(number) != start + offset:
            raise ValueError("sequence mismatch")
        out.append({"position": int(number) + 1, "word": word})
    return out


class Folded:
    owner = "demo"

    def __init__(self, records):
        self.words = [r["word"] for r in records]


class Writer:
    def __init__(self, *words, ranged=True):
        self.words, self.ranged, self.asked, self.deny = \
            list(words), ranged, [], False

    def __call__(self, path, body):
        start = body.get("from_sequence", 0) if self.ranged else 0
        self.asked.append(body.get("from_sequence"))
        if self.deny:
            return {"_http_status": 401, "error": "no"}
        lines = [f"{i} {w}\n" for i, w in enumerate(self.words)]
        reply = {"acts_log": "".join(lines[start:])}
        if self.ranged:
            reply["from_sequence"] = start
        return reply


class SavedRecords(unittest.TestCase):
    def setUp(self):
        self.dir = pathlib.Path(tempfile.mkdtemp())

    def read(self, writer, board="demo"):
        folded, _ = read_board(writer, "dispatch.list", board, parse, Folded,
                               store=RecordStore(self.dir))
        return folded.words

    def test_second_read_asks_only_from_the_last_record_held(self):
        writer = Writer("a", "b")
        self.assertEqual(self.read(writer), ["a", "b"])
        writer.words += ["c"]
        self.assertEqual(self.read(writer), ["a", "b", "c"])
        self.assertEqual(writer.asked, [None, 1])

    def test_a_line_separator_inside_a_record_does_not_split_it(self):
        writer = Writer("a\u2028b", "c\x0cd")
        self.assertEqual(self.read(writer), ["a\u2028b", "c\x0cd"])
        writer.words += ["e"]
        self.assertEqual(self.read(writer), ["a\u2028b", "c\x0cd", "e"])
        self.assertEqual(writer.asked, [None, 1])

    def test_a_saved_view_that_no_longer_verifies_is_rebuilt(self):
        writer = Writer("a", "b")
        self.read(writer)
        store = RecordStore(self.dir)
        store.append("demo", 1, ["1 b\n"], [{"position": 9, "word": "junk"}])
        store.append("demo", 2, ["9 bad\n"], [{"position": 3, "word": "x"}])
        self.assertEqual(self.read(writer), ["a", "b"])

    def test_a_different_history_is_read_again_from_the_start(self):
        self.read(Writer("a", "b"))
        writer = Writer("a", "z", "y")
        self.assertEqual(self.read(writer), ["a", "z", "y"])
        self.assertEqual(writer.asked, [1, None])

    def test_a_shorter_log_is_read_again_from_the_start(self):
        self.read(Writer("a", "b", "c"))
        self.assertEqual(self.read(Writer("a")), ["a"])

    def test_a_writer_without_ranges_still_works(self):
        writer = Writer("a", ranged=False)
        self.read(writer)
        writer.words += ["b"]
        self.assertEqual(self.read(writer), ["a", "b"])

    def test_nothing_held_is_shown_when_the_writer_refuses(self):
        writer = Writer("a")
        self.read(writer)
        writer.deny = True
        with self.assertRaises(Stop):
            self.read(writer)

    def test_boards_are_kept_apart_and_files_are_private(self):
        self.read(Writer("a"), "one")
        self.assertEqual(self.read(Writer("b"), "two"), ["b"])
        for path in self.dir.iterdir():
            self.assertEqual(stat.S_IMODE(path.stat().st_mode), 0o600)

    def test_an_unreadable_store_is_rebuilt(self):
        self.read(Writer("a"))
        next(self.dir.iterdir()).write_bytes(b"not a database")
        self.assertEqual(self.read(Writer("a")), ["a"])


if __name__ == "__main__":
    unittest.main()
