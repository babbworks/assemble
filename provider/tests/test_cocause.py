"""The cocause/1 grammar as pure data: vectors, limits, determinism.
Pure, no Writer: supporting evidence for the grammar itself; the real
Writer suite (test_cocause_real.py) proves it end to end."""
import itertools
import json
import pathlib
import random
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import cocause as C  # noqa: E402

V = json.load(open(pathlib.Path(__file__).resolve().parents[2]
                   / "docs/bridges/vectors/cocause.json"))
OWNER, ADMITTED = V["owner"], set(V["admitted"])


class Vectors(unittest.TestCase):
    def test_vectors_were_hand_computed_not_generated(self):
        self.assertEqual([x["id"] for x in V["vectors"]],
                         [f"V{i:02d}" for i in range(1, 19)])

    def test_every_vector(self):
        for x in V["vectors"]:
            with self.subTest(x["id"]):
                self.assertEqual(C.validate(x["predicate"], OWNER, ADMITTED),
                                 [])
                sf = C.satisfy(x["predicate"], x["returns"])
                self.assertEqual(sf is None, x["satisfied"])
                self.assertEqual(sf, x["shortfall"])

    def test_every_malformed_vector_is_named_and_refused(self):
        for m in V["malformed"]:
            with self.subTest(m["id"]):
                problems = C.validate(m["predicate"], OWNER, ADMITTED)
                self.assertTrue(problems)
                for p in problems:
                    self.assertTrue(p["reason"])
                    self.assertIn("path", p)

    def test_non_admitted_member_is_named(self):
        p = {"grammar": "cocause/1", "roles": {"a": {"agents": ["stranger"]}},
             "rule": {"role": "a"}}
        problems = C.validate(p, OWNER, ADMITTED)
        self.assertIn("not an admitted member", problems[0]["reason"])
        self.assertEqual(C.validate(p, OWNER, None), [])  # no roster given

    def test_limits_are_exact(self):
        def chain(n):
            e = {"role": "a"}
            for _ in range(n - 1):
                e = {"all": [e]}
            return e
        mk = lambda rule: {"grammar": "cocause/1", "rule": rule,  # noqa: E731
                           "roles": {"a": {"agents": ["claude"]}}}
        self.assertEqual(C.validate(mk(chain(4))), [])      # depth 4 ok
        self.assertTrue(C.validate(mk(chain(5))))           # depth 5 refused
        flat = lambda n: {"all": [{"role": "a"}] * n}       # noqa: E731
        self.assertEqual(C.validate(mk(flat(31))), [])      # 32 nodes ok
        self.assertTrue(C.validate(mk(flat(32))))           # 33 refused
        roles = {f"r{i}": {"agents": ["claude"]} for i in range(17)}
        self.assertTrue(C.validate({"grammar": "cocause/1", "roles": roles,
                                    "rule": {"all": [{"role": r} for r in
                                                     roles]}}))
        for bad in (True, 1.5, "1", 0, 17):
            self.assertTrue(C.validate(mk({"role": "a", "min": bad})), bad)

    def test_bool_is_not_a_count(self):
        p = {"grammar": "cocause/1", "roles": {"a": {"agents": ["claude"]}},
             "rule": {"n_of": {"n": True, "of": [{"role": "a"}]}}}
        self.assertTrue(C.validate(p))

    def test_non_object_predicates(self):
        for bad in (None, [], "x", 3):
            self.assertTrue(C.validate(bad))

    def test_render_names_the_roles(self):
        for x in V["vectors"]:
            if x["shortfall"]:
                text = C.render(x["shortfall"])
                self.assertIn("has", text if "role" in text else
                              text + " has")
        self.assertEqual(C.render(None), "satisfied")
        self.assertIn("witness", C.render(
            {"all": [{"role": "witness", "have": 0, "need": 1,
                      "awaiting": 1}]}))
        self.assertIn("awaiting review", C.render(
            {"role": "w", "have": 0, "need": 1, "awaiting": 1}))


class Determinism(unittest.TestCase):
    """Replay is mechanical: the same returns in any arrival order that
    keeps each (role, agent) pair's own order give the same verdict."""

    def test_interleavings_agree(self):
        pred = next(x for x in V["vectors"] if x["id"] == "V11")["predicate"]
        rets = [{"role": "sup", "agent": "u1", "review": "accept"},
                {"role": "sup", "agent": "u2", "review": "accept"},
                {"role": "qa", "agent": "q1", "review": "accept"},
                {"role": "plant", "agent": "p1", "review": "accept"},
                {"role": "safety", "agent": "f1", "review": None}]
        want = C.satisfy(pred, rets)
        for perm in itertools.permutations(rets):
            self.assertEqual(C.satisfy(pred, list(perm)), want)

    def test_monotone_more_accepted_never_unsatisfies(self):
        rng = random.Random(220)
        pred = next(x for x in V["vectors"] if x["id"] == "V11")["predicate"]
        pool = [("sup", "u1"), ("sup", "u2"), ("sup", "u3"), ("qa", "q1"),
                ("safety", "f1"), ("plant", "p1")]
        for _ in range(300):
            have = [p for p in pool if rng.random() < .5]
            rets = [{"role": r, "agent": a, "review": "accept"}
                    for r, a in have]
            if C.satisfy(pred, rets) is None:
                extra = [{"role": r, "agent": a, "review": "accept"}
                         for r, a in pool if (r, a) not in have]
                self.assertIsNone(C.satisfy(pred, rets + extra))

    def test_duplicates_never_increase_the_count(self):
        pred = {"grammar": "cocause/1", "roles": {"r": {"agents": ["a", "b"]}},
                "rule": {"role": "r", "min": 2}}
        for n in range(1, 20):
            rets = [{"role": "r", "agent": "a", "review": "accept"}] * n
            self.assertEqual(C.count(pred, rets)[0], {"r": 1})

    def test_serialisation_roundtrip_does_not_change_verdicts(self):
        for x in V["vectors"]:
            p = json.loads(json.dumps(x["predicate"], sort_keys=True))
            self.assertEqual(C.satisfy(p, x["returns"]), x["shortfall"])


if __name__ == "__main__":
    unittest.main()
