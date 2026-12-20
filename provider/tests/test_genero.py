import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
import genero  # noqa: E402


class Genero(unittest.TestCase):
    def test_unverified_declassification_claim_is_ignored_at_route(self):
        # genero.accept/submit_return/review/join never fold or check
        # sensitivity themselves (confirmed by reading their code:
        # they only append the body as-is); route() is the one place
        # that folds sensitivity before routing. An unsigned caller
        # (this app's Genero tab has no plan/sign/Bonjour path at
        # all, so every write through this seam is unsigned today)
        # claiming "public" on an otherwise-private source must never
        # be trusted as a declassifying assertion, verified or not.
        log = genero.MemoryLog()
        src = "sha256:" + "a" * 64
        log.seed(src, sensitivity="public", assertor="root",
                 authorized=("root",), verified=False)
        svc = genero.Genero(log, [{"id": "r", "lane": "claude", "match": {}}])
        result = svc.route({"principal": "root", "lane": "claude",
                            "source_digest": src, "topic": "stream",
                            "request_key": "route-1"})
        self.assertEqual(result["status"], "accepted", result)
        self.assertEqual(result["sensitivity"], "private", result)
        self.assertEqual(result["sensitivity_source"], "log-fold", result)

    def test_route_and_accept_never_store_transport_only_fields(self):
        # route() builds act = {**body, ...}; accept()/_cite() (used
        # by github_event/submit_return/review) append body itself
        # as the act. None may carry viewer_envelope, identity or
        # plan into the permanent log.
        log = genero.MemoryLog()
        src = "sha256:" + "c" * 64
        log.seed(src)
        svc = genero.Genero(log, [{"id": "r", "lane": "claude", "match": {}}])
        routed = svc.route({
            "principal": "root", "lane": "claude", "source_digest": src,
            "topic": "stream", "request_key": "route-1",
            "viewer_envelope": {"principal": "root"},
            "identity": {"operator": "root"}, "plan": True})
        self.assertEqual(routed["status"], "accepted", routed)
        stored_route = next(a for d, a in log.acts()
                            if d == routed["act_digest"])
        for field in ("viewer_envelope", "identity", "plan"):
            self.assertNotIn(field, stored_route)

        accepted = svc.accept({
            "principal": "claude", "route_digest": routed["act_digest"],
            "request_key": "accept-1",
            "viewer_envelope": {"principal": "claude"},
            "identity": {"operator": "claude"}, "plan": True})
        self.assertEqual(accepted["status"], "accepted", accepted)
        stored_accept = next(a for d, a in log.acts()
                             if d == accepted["act_digest"])
        for field in ("viewer_envelope", "identity", "plan"):
            self.assertNotIn(field, stored_accept)


if __name__ == "__main__":
    unittest.main()
