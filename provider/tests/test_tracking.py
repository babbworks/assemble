import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
import tracking  # noqa: E402


class Tracking(unittest.TestCase):
    def test_forged_viewer_is_owner_flag_cannot_reveal_private_title(self):
        # viewer_is_owner is a raw, caller-supplied body flag with no
        # signed viewer_envelope behind it: this provider has no
        # local key material to verify one (one-shot subprocess,
        # real seam is the Stream Writer backend), so it must never
        # be trusted to reveal.
        log = tracking.MemoryLog()
        digest = "sha256:" + "a" * 64
        log.seed_act(digest, {"op": "genero.accept",
                              "subject_digest": digest,
                              "sensitivity": "private",
                              "title": "secret plan"})
        svc = tracking.Tracking(log)
        item = svc.list_items({"viewer_is_owner": True})["items"][0]
        self.assertIsNone(item["title"])
        self.assertTrue(item.get("redacted"))

    def test_a_malformed_record_does_not_stop_the_list(self):
        log = tracking.MemoryLog()
        good, bad = "sha256:" + "c" * 64, "sha256:" + "d" * 64
        log.seed_act(bad, {"op": ["no"], "subject_digest": {"not": "one"},
                           "sensitivity": {"no": 1}})
        log.seed_act(bad, {"op": {"no": 1}, "sensitivity": ["public"],
                           "title": {"no": 1}, "lane": ["x"]})
        log.seed_act(good, {"op": "genero.route", "subject_digest": good,
                            "sensitivity": "public"})
        out = tracking.Tracking(log).list_items()
        items = {i["subject_digest"]: i for i in out["items"]}
        self.assertEqual(items[good]["state"], "routed")
        self.assertEqual(items[bad]["sensitivity"], "private")
        self.assertNotIn("lane", items[bad])

    def test_decide_never_stores_transport_only_fields(self):
        # decide() spreads the whole request body into the appended
        # act ({**body, "sensitivity": sens}); viewer_envelope,
        # identity and plan are transport/authorization fields for
        # this one call, never permanent-log content.
        log = tracking.MemoryLog()
        subject = "sha256:" + "b" * 64
        log.seed_act(subject, {"op": "genero.accept"})
        svc = tracking.Tracking(log)
        receipt = svc.decide({
            "principal": "morgen", "request_key": "decide-1",
            "subject_digest": subject, "verdict": "adopt",
            "viewer_envelope": {"principal": "morgen", "identity": {}},
            "identity": {"operator": "morgen"}, "plan": True})
        self.assertEqual(receipt["status"], "accepted", receipt)
        stored = next(act for d, act in log.acts()
                      if d == receipt["act_digest"])
        self.assertNotIn("viewer_envelope", stored)
        self.assertNotIn("identity", stored)
        self.assertNotIn("plan", stored)


if __name__ == "__main__":
    unittest.main()
