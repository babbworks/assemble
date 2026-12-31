import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "provider"))
from provider import handle, ALLOWED

class Wiring(unittest.TestCase):
    def test_publishing_filing_genero_routes_mapped(self):
        for path in ("/api/publishing/publish", "/api/publishing/list",
                     "/api/filing/file", "/api/filing/list",
                     "/api/genero/route", "/api/genero/list"):
            self.assertIn(path, ALLOWED)
    def test_publishing_list_over_backend_export(self):
        def call(path, body):
            if path == "/api/writer/export-assemble":
                return {"acts_log": ""}
            if path == "/api/writer/verify":
                return {"ok": True}
            raise AssertionError(path)
        r = handle({"path": "/api/publishing/list",
                    "body": {"board": "babb-work"}}, backend=call)
        self.assertEqual(r, [])
    def test_genero_list_mapped(self):
        def call(path, body):
            return {"acts_log": ""} if "export" in path else {"ok": True}
        r = handle({"path": "/api/genero/list", "body": {"board": "demo"}},
                   backend=call)
        self.assertEqual(r["rule"], "svc.board-unknown", r)  # reached it
        # no board is assumed for a caller who names none
        r = handle({"path": "/api/genero/list", "body": {}}, backend=call)
        self.assertEqual(r["rule"], "genero.field-missing", r)
if __name__ == "__main__":
    unittest.main()
