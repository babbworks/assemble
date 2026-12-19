"""The provider as Bonjour runs it: one JSON on stdin, one JSON on stdout,
against the real Writer. Needs STREAM_REPO."""
import json
import os
import pathlib
import subprocess
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import support  # noqa: E402

PROVIDER = pathlib.Path(__file__).resolve().parents[1] / "provider.py"
ROOT = support.stream_repo()


@unittest.skipUnless(ROOT, "needs STREAM_REPO")
class ProviderProcess(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.w = support.RealWriter(ROOT).start()
        cls.env = {**os.environ,
                   "ASSEMBLE_BACKEND_URL": f"http://127.0.0.1:{cls.w.port}",
                   "ASSEMBLE_BACKEND_TOKEN": cls.w.token,
                   "ASSEMBLE_WRITER_WORKSPACE": str(cls.w.workspace)}

    @classmethod
    def tearDownClass(cls):
        cls.w.cleanup()

    def run_provider(self, path, body, env=None):
        proc = subprocess.run([sys.executable, str(PROVIDER)],
                              input=json.dumps({"path": path, "body": body}),
                              capture_output=True, text=True,
                              env=env or self.env, timeout=60)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return json.loads(proc.stdout)

    def test_loop_through_the_subprocess_contract(self):
        board = "proc-board"
        r = self.run_provider("/api/writer/provision",
                              {"board": board, "owner": "morgen"})
        self.assertEqual(r["status"], "accepted", r)
        cap = self.w.call("/api/questions/capture", {
            "board": board, "principal": "morgen", "text": "who owns X?",
            "request_key": "c1", "topic": "stream"})["capture"]["act_digest"]
        viewer = self.w.viewer_envelope(board)
        a = self.run_provider("/api/dispatch/assign", {
            "board": board, "capture_digest": cap, "agent": "muse",
            "principal": "morgen", "request_key": "p-a",
            "declare_kinds": True, "viewer_envelope": viewer})
        self.assertEqual(a["status"], "accepted", a)
        d = a["act"]["act_digest"]
        r = self.run_provider("/api/returns/submit", {
            "board": board, "dispatch_digest": d, "agent": "muse",
            "text": "Morgen does", "request_key": "p-r",
            "viewer_envelope": viewer})
        self.assertEqual(r["status"], "accepted", r)
        listed = self.run_provider("/api/returns/list",
                                   {"board": board,
                                    "viewer_envelope": viewer})
        self.assertEqual(listed["items"][0]["status"], "returned")
        self.assertEqual(listed["items"][0]["text"], "Morgen does")

    def test_unmapped_path_refuses_without_touching_the_backend(self):
        out = self.run_provider("/api/review/list", {})
        self.assertEqual(out["status"], "refused")
        self.assertIn("unmapped", out["reason"])

    def test_unreachable_backend_is_unknown_never_success(self):
        env = {**self.env, "ASSEMBLE_BACKEND_URL": "http://127.0.0.1:9"}
        for path, body in (("/api/dispatch/list", {"board": "b"}),
                           ("/api/writer/status", {"board": "b"})):
            out = self.run_provider(path, body, env)
            self.assertEqual(out["status"], "unknown", out)

    def test_wrong_token_is_a_definite_refusal_not_unknown(self):
        env = {**self.env, "ASSEMBLE_BACKEND_TOKEN": "wrong"}
        for path, body in (("/api/writer/status", {"board": "b"}),
                           ("/api/dispatch/list", {"board": "b"}),
                           ("/api/dispatch/assign", {
                               "board": "b", "capture_digest": "sha256:" + "a" * 64,
                               "agent": "claude", "principal": "morgen",
                               "request_key": "k"})):
            out = self.run_provider(path, body, env)
            self.assertEqual((out["status"], out["layer"]),
                             ("refused", "backend-access"), out)


if __name__ == "__main__":
    unittest.main()
