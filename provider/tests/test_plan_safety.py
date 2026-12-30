"""Unimplemented plan/sign requests must never fall through to writes."""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import provider


class PlanSafety(unittest.TestCase):
    def test_preview_and_identity_refuse_before_any_backend_access(self):
        def forbidden(*args):
            self.fail("unsupported plan/sign reached the backend")
        for path in ("/api/publishing/publish", "/api/publishing/retract",
                     "/api/filing/file", "/api/filing/move",
                     "/api/tracking/decide"):
            for transport in ({"plan": True}, {"identity": {}}):
                with self.subTest(path=path, transport=transport):
                    result = provider.handle({"path": path, "body": transport},
                                             backend=forbidden)
                    self.assertEqual((result["status"], result["rule"]),
                                     ("refused", "plan-sign-unavailable"))


if __name__ == "__main__":
    unittest.main()
