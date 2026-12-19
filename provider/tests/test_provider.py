import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from provider import handle  # noqa: E402


class Provider(unittest.TestCase):
    def test_unmapped_refuses(self):
        self.assertEqual(handle({"path": "/nope"})["status"], "refused")

    def test_backend_forward(self):
        result = handle({"path": "/api/writer/status", "body": {}},
                        backend=lambda p, b: {"ok": True, "path": p})
        self.assertTrue(result["ok"])


if __name__ == "__main__":
    unittest.main()
