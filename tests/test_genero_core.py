"""The router's rules and formats, with no Writer."""
import json
import pathlib
import unittest

import sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from core.ids import origin_id  # noqa: E402
from genero import core  # noqa: E402

VECTORS = json.loads((ROOT / "genero/vectors.json").read_text())
THING = "sha256:" + "ab" * 32
JOB = {"id": THING, "instruction": "Fix the gate", "due": "2026-12-31",
       "customer": "Demo Cafe", "place": "Yard"}


class Codes(unittest.TestCase):
    def test_codes_and_ids_are_bonjours(self):
        for row in VECTORS["codes"]:
            self.assertEqual(core.fingerprint(row["birth"]), row["id"])
            self.assertEqual(core.code_of(row["id"]), row["code"])

    def test_assemble_takes_a_bonjour_birth_record_unchanged(self):
        for row in VECTORS["codes"]:
            self.assertEqual(origin_id(row["birth"]), row["id"])

    def test_the_core_stands_alone(self):
        text = (ROOT / "genero/core.py").read_text()
        imports = [l.split()[1] for l in text.splitlines()
                   if l.startswith(("import ", "from "))]
        self.assertEqual(set(imports), {"hashlib", "json"})


class Rules(unittest.TestCase):
    def test_first_match_wins_and_no_match_is_said(self):
        rules = [{"when": {"kind": "job", "place": "p1"}, "to": "d1"},
                 {"when": {"kind": "job"}, "to": "assignee"}]
        self.assertIsNone(core.rules_problem(rules))
        self.assertEqual(core.match(rules, "job", {"place": "p1"})["to"], "d1")
        self.assertEqual(core.match(rules, "job", {})["to"], "assignee")
        self.assertIsNone(core.match(rules, "return", {}))

    def test_a_rule_that_cannot_work_is_named(self):
        for rules in ({}, [{"to": "d1"}], [{"when": {"kind": "job"}}],
                      [{"when": {"kind": "cake"}, "to": "d1"}],
                      [{"when": {"kind": "job", "colour": "x"}, "to": "d1"}],
                      [{"when": {"kind": "job"}, "to": "d1",
                        "detail": "loud"}]):
            self.assertIsNotNone(core.rules_problem(rules), rules)


class States(unittest.TestCase):
    def test_only_the_allowed_steps(self):
        self.assertEqual(core.step("routed", "sent"), "sent")
        self.assertEqual(core.step("sent", "received"), "received")
        self.assertEqual(core.step("received", "accepted"), "accepted")
        self.assertEqual(core.step("routed", "unknown"), "unknown")
        self.assertEqual(core.step("unknown", "received"), "received")
        for state, event in (("routed", "accepted"), ("accepted", "refused"),
                             ("withdrawn", "received"), ("sent", "unknown"),
                             ("accepted", "withdrawn")):
            self.assertIsNone(core.step(state, event), (state, event))

    def test_outside_takes_only_public(self):
        self.assertTrue(core.may_go(inside=True, public=False))
        self.assertFalse(core.may_go(inside=False, public=False))
        self.assertTrue(core.may_go(inside=False, public=True))


class Slips(unittest.TestCase):
    def test_detail_levels(self):
        code = core.slip("job", JOB, "code")
        self.assertEqual(set(code), {"form", "kind", "id", "code", "due"})
        names = core.slip("job", JOB, "names")
        self.assertEqual(set(names) - set(code), {"customer", "place"})
        full = core.slip("job", JOB, "full")
        self.assertEqual(set(full) - set(names), {"text"})

    def test_other_implementations_have_examples_to_match(self):
        self.assertEqual(VECTORS["slip"]["item"], JOB)
        for level in core.LEVELS:
            self.assertEqual(core.slip("job", JOB, level),
                             VECTORS["slip"][level], level)
        said = VECTORS["ack"]
        self.assertEqual(core.ack(said["route"], said["state"], said["time"]),
                         said)

    def test_what_does_not_fit_waits_and_nothing_is_cut(self):
        slips = [core.slip("job", {**JOB, "id": "sha256:" + c * 64,
                                   "due": due}, "full")
                 for c, due in (("1", "2027-01-03"), ("2", "2027-01-01"),
                                ("3", None))]
        sent, held = core.fit(slips, max_items=2)
        self.assertEqual([s["due"] for s in sent],
                         ["2027-01-01", "2027-01-03"])
        self.assertEqual(held, [slips[2]])
        sent, held = core.fit(slips, max_bytes=len(core.canonical(slips[1])))
        self.assertEqual(sent, [slips[1]])
        self.assertEqual(len(held), 2)


if __name__ == "__main__":
    unittest.main()
