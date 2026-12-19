import copy
import json
import pathlib
import re
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import support  # noqa: E402
import registry  # noqa: E402

DOCS = pathlib.Path(__file__).resolve().parents[2] / "docs" / "bridges"


class Registry(unittest.TestCase):
    def tampered(self, mutate):
        data = copy.deepcopy(registry.load())
        mutate(data)
        path = pathlib.Path(tempfile.mkdtemp()) / "d.json"
        path.write_text(json.dumps(data))
        return registry.verify(path)

    def test_shipped_declarations_verify(self):
        out = registry.verify()
        self.assertTrue(out["ok"], out)
        self.assertEqual(out["declarations"], 4)

    def test_hash_mismatch_authority_and_staleness_are_caught(self):
        def edit_status(d):
            d["declarations"][0]["operations"][0]["status"] = "partial"
        self.assertIn("hash mismatch service/dispatch",
                      self.tampered(edit_status)["problems"])

        def grant(d):
            d["declarations"][0]["authority"] = "granted"
            d["declarations"][0]["hash"] = registry.declaration_hash(
                d["declarations"][0])
        self.assertIn("authority not none service/dispatch",
                      self.tampered(grant)["problems"])

        def drop_join(d):
            d["declarations"][2]["operations"] = [
                o for o in d["declarations"][2]["operations"]
                if o["name"] != "join"]
            d["declarations"][2]["hash"] = registry.declaration_hash(
                d["declarations"][2])
        problems = self.tampered(drop_join)["problems"]
        self.assertIn("built but undeclared service/review.join", problems)

        def invent(d):
            d["declarations"][0]["operations"].append(
                {"name": "relate", "status": "available", "bridge": None})
            d["declarations"][0]["hash"] = registry.declaration_hash(
                d["declarations"][0])
        self.assertIn("declared but not built service/dispatch.relate",
                      self.tampered(invent)["problems"])

    def test_grammar_declaration_drift_is_caught(self):
        def drift(d):
            g = next(x for x in d["declarations"]
                     if x["id"] == "grammar/cocause")
            g["forms"] = g["forms"][:-1]
            g["hash"] = registry.declaration_hash(g)
        self.assertIn("stale grammar forms", self.tampered(drift)["problems"])

        def limits(d):
            g = next(x for x in d["declarations"]
                     if x["id"] == "grammar/cocause")
            g["limits"]["depth"] = 99
            g["hash"] = registry.declaration_hash(g)
        self.assertIn("stale grammar limits",
                      self.tampered(limits)["problems"])

    def test_describe_and_list_grant_nothing(self):
        d = registry.describe("service/returns")
        self.assertEqual((d["authority"], d["discovery_grants"],
                          d["hash_verified"]), ("none", "nothing", True))
        self.assertEqual(registry.list_declarations()["discovery_grants"],
                         "nothing")
        with self.assertRaises(registry.RegistryError):
            registry.describe("service/nope")

    def test_bridge_readme_table_agrees_with_declared_status(self):
        table = {m.group(1): m.group(2) for m in re.finditer(
            r"^\| ([a-z]+\.[a-z]+) \|.*?\| (available|partial)",
            (DOCS / "README.md").read_text(), re.M)}
        declared = {}
        for decl in registry.load()["declarations"]:
            svc = decl["id"].split("/")[1]
            for op in decl["operations"]:
                if op["name"] != "facet-assert" and op["status"] != "unmapped":
                    declared[f"{svc}.{op['name']}"] = op["status"]
        self.assertEqual(set(table), set(declared))
        for name, status in declared.items():
            self.assertEqual(table[name], status, name)

    def test_every_bridge_record_has_the_required_sections(self):
        required = ["**Purpose.**", "**Stream compilation.**",
                    "**Role sources", "**Grant and ingress basis.**",
                    "**Allowed data and fields.**", "**Declared loss",
                    "**Refusals.", "**Evidence status.**"]
        for op in ("dispatch.assign", "dispatch.list", "returns.submit",
                   "returns.list", "review.accept", "review.refuse",
                   "review.join", "review.list"):
            text = (DOCS / f"{op}.md").read_text()
            for section in required:
                self.assertIn(section, text, f"{op}: {section}")

    @unittest.skipUnless(support.stream_repo(), "needs STREAM_REPO")
    def test_hash_rule_matches_streams_own_registry_service(self):
        app = support.stream_repo() / "kernel/v0.1c/app"
        code = ("import sys, json; sys.path.insert(0, %r); "
                "import registry_service as r; d = json.load(open(%r)); "
                "print(json.dumps([r.declaration_hash(x) == x['hash'] "
                "for x in d['declarations']]))"
                % (str(app), str(registry.DECLARATIONS)))
        out = subprocess.run([sys.executable, "-c", code],
                             capture_output=True, text=True)
        self.assertEqual(json.loads(out.stdout), [True] * 4,
                         out.stderr[-300:])


if __name__ == "__main__":
    unittest.main()
