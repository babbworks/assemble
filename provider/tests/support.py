"""Test support: a real Stream Writer backend on a disposable workspace.

RealWriter launches Stream's own app server (kernel/v0.1c/app/server.py)
from a Stream checkout given by STREAM_REPO, so tests exercise the real
Writer and the real gen-spec-2 kernel over HTTP. Nothing is mocked there.
Set STREAM_REPO to a checkout at or after Stream d737036.
"""
import json
import os
import pathlib
import shutil
import socket
import subprocess
import sys
import tempfile
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from backend import http_call  # noqa: E402

EXPECTED_STREAM_HEAD = "d7370365fccd1e674390d928e494b686292a4a40"


def stream_repo():
    path = os.environ.get("STREAM_REPO")
    if not path:
        return None
    root = pathlib.Path(path).expanduser()
    app = root / "kernel/v0.1c/app/server.py"
    return root if app.is_file() and \
        (root / "kernel/v0.1c/app/writer_boundary.py").is_file() else None


def stream_head(root):
    try:
        return subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"],
                              capture_output=True, text=True).stdout.strip()
    except OSError:
        return ""


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


OWNER_SEED = bytes([7]) * 32


class RealWriter:
    def __init__(self, root, extra_env=None):
        self.root = root
        self.extra_env = extra_env or {}
        # Private boards export only to authenticated owner; tests
        # sign viewer envelopes with this seed (morgen trusted).
        sys.path.insert(0, str(root / "kernel/v0.1c/app"))
        import bonjour_identity as _bi
        self._bi = _bi
        self.extra_env.setdefault(
            "STREAM_BONJOUR_TRUSTED_KEYS",
            f"morgen={_bi.public_key_hex(OWNER_SEED)}")
        self.workspace = pathlib.Path(tempfile.mkdtemp(prefix="assemble-ws-"))
        self.port = free_port()
        self.token = "test-token-" + os.urandom(8).hex()
        self.proc = None
        self.call = http_call(f"http://127.0.0.1:{self.port}", self.token,
                              timeout=20)

    def start(self):
        env = {**os.environ, "STREAM_READER_TOKEN": self.token,
               **self.extra_env}
        self.proc = subprocess.Popen(
            [sys.executable, "-I",
             str(self.root / "kernel/v0.1c/app/server.py"),
             str(self.workspace), "--port", str(self.port)],
            env=env, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        deadline = time.time() + 20
        while time.time() < deadline:
            if self.proc.poll() is not None:
                raise RuntimeError("Writer exited: " +
                                   self.proc.stderr.read().decode()[-400:])
            try:
                socket.create_connection(("127.0.0.1", self.port), 0.2).close()
                return self
            except OSError:
                time.sleep(0.1)
        raise RuntimeError("Writer did not start")

    def stop(self):
        if self.proc and self.proc.poll() is None:
            self.proc.terminate()
            self.proc.wait(10)
        if self.proc:
            self.proc.stderr.close()
        self.proc = None

    def cleanup(self):
        self.stop()
        shutil.rmtree(self.workspace, ignore_errors=True)

    def viewer_envelope(self, board, route="export-assemble",
                        target=None):
        import time as _time
        import viewer_auth
        env = viewer_auth.make_viewer_envelope(
            board, "morgen", route, target or {"board": board})
        now = int(_time.time())
        env["identity"] = self._bi.make_claim(
            env, operator="morgen", agent=None,
            operator_stance="operator", scope_pin=env["scope_pin"],
            session_id="assemble-test", issued_at=now - 5,
            expires_at=now + 600, os_uid=None, secret_seed=OWNER_SEED)
        return env

    # ground truth straight from the Writer's own files
    def log(self, board):
        path = self.workspace / ".writer" / board / "log.jsonl"
        if not path.exists():
            return []
        return [json.loads(l) for l in path.read_text().splitlines() if l]

    def refusals(self, board):
        path = self.workspace / ".writer" / board / "refusals.jsonl"
        if not path.exists():
            return []
        return [json.loads(l) for l in path.read_text().splitlines() if l]


class FakeWriter:
    """Synthetic in-memory backend: accepts every well-formed envelope,
    keeps a Stream-shaped journal. Supporting evidence only; it judges
    nothing, so it cannot prove law, only service plumbing."""

    def __init__(self):
        self.boards, self.receipts, self.down = {}, {}, False
        self.fail_after_append = False
        self.cas, self.cas_down = {}, False
        self.calls = []

    def _log(self, board):
        return self.boards.setdefault(board, [])

    def __call__(self, path, body):
        import base64
        import hashlib
        from backend import BackendUnavailable
        self.calls.append(path)
        if self.down:
            raise BackendUnavailable("connection refused")
        if path == "/api/registry/list":
            return {"facet_vocabularies": {
                "topic": {"values": ["dispatch", "review", "stream"]},
                "service": {"values": ["dispatch", "returns", "review"]},
                "sensitivity": {"values": ["private", "internal",
                                           "public"]}}}
        if path == "/api/writer/cas/put":
            if self.cas_down:
                raise BackendUnavailable("connection refused")
            data = body["text"].encode()
            digest = "sha256:" + hashlib.sha256(data).hexdigest()
            self.cas[digest] = body["text"]
            return {"digest": digest, "bytes": len(data),
                    "state": "present-verified"}
        if path == "/api/writer/cas/read":
            if body["digest"] not in self.cas:
                return {"digest": body["digest"], "state": "missing",
                        "text": None}
            return {"digest": body["digest"], "state": "present-verified",
                    "bytes": 0, "text": self.cas[body["digest"]]}
        if path == "/api/writer/preview":
            return {"accepted": True, "code": None, "reason": ""}
        if path == "/api/writer/receipt":
            return {"receipt": self.receipts.get(
                (body["board"], body["request_key"]))}
        if path == "/api/writer/export-assemble":
            frames, prev = [], "0" * 64
            lines = b""
            for i, rec in enumerate(self._log(body["board"])):
                canon = rec["canonical"]
                frame = {"format": "assemble-lab-framed-log-v1",
                         "sequence": i, "previous_frame": prev,
                         "type": "genesis" if i == 0 else "act",
                         "act_base64": base64.b64encode(canon).decode(),
                         "act_digest": hashlib.sha256(canon).hexdigest(),
                         "envelope": {k: v for k, v in rec["env"].items()
                                      if k != "act"}}
                enc = json.dumps(frame, sort_keys=True, ensure_ascii=False,
                                 separators=(",", ":")).encode()
                prev = hashlib.sha256(enc).hexdigest()
                lines += enc + b"\tCOMMIT\t" + prev.encode() + b"\n"
            return {"acts_log": lines.decode()}
        if path == "/api/writer/submit":
            env = body["envelope"]
            key = (env["board"], env["request_key"])
            fp = "sha256:" + hashlib.sha256(json.dumps(
                env, sort_keys=True, separators=(",", ":"),
                ensure_ascii=False).encode()).hexdigest()
            prior = self.receipts.get(key)
            if prior:
                if prior["envelope_digest"] != fp:
                    return {"error": "request_key reused with a different "
                            "envelope", "census": True, "_http_status": 400}
                if prior["status"] != "unknown":
                    return prior
                # like the real Writer: an unknown receipt is resolved
                # against the log; not in the log means it never landed
            a = env["act"]
            act = {"actor": env["principal"], "board": env["board"],
                   "c": a.get("c"), "cites": a.get("cites", []),
                   "data": (a.get("data") or {}).get("kernel", {}),
                   "declared_o": None, "grant": None,
                   "kind": a["kind"], "phase": 3, "reason": None,
                   "roles": {r: a[r] for r in ("s", "o", "k", "m", "for",
                                               "src") if r in a},
                   "stratum": a.get("stratum", "enacted")}
            canon = json.dumps(act, sort_keys=True, separators=(",", ":"),
                               ensure_ascii=False).encode()
            digest = "sha256:" + hashlib.sha256(canon).hexdigest()
            log = self._log(env["board"])
            if any(r["digest"] == digest for r in log):
                receipt = {"status": "refused", "code": 611,
                           "reason": "exact duplicate",
                           "request_key": env["request_key"],
                           "envelope_digest": fp,
                           "authentication": {"status": "label-only"}}
            else:
                log.append({"canonical": canon, "env": env,
                            "digest": digest})
                receipt = {"status": "accepted", "position": len(log),
                           "act_digest": digest,
                           "request_key": env["request_key"],
                           "envelope_digest": fp,
                           "authentication": {"status": "label-only"}}
            self.receipts[key] = receipt
            if self.fail_after_append:
                from backend import BackendUnavailable as BU
                self.fail_after_append = False
                raise BU("response lost after append")
            return receipt
        raise AssertionError(f"FakeWriter: unexpected path {path}")

    def seed_board(self, board, owner="morgen", members=("claude", "codex",
                   "muse"), kinds=()):
        """Genesis, admits and declarations, appended directly."""
        def put(act, principal):
            canon = json.dumps(act, sort_keys=True, separators=(",", ":"),
                               ensure_ascii=False).encode()
            import hashlib
            self._log(board).append({
                "canonical": canon, "digest": "sha256:" +
                hashlib.sha256(canon).hexdigest(),
                "env": {"principal": principal, "board": board,
                        "request_key": f"seed-{len(self._log(board))}",
                        "bridge": {"id": "seed"}}})
        put({"kind": "genesis", "actor": owner, "board": board,
             "data": {"owner": owner, "units": {}}}, owner)
        for m in members:
            put({"kind": "admit", "actor": owner, "board": board, "c": 8,
                 "data": {"member": m, "member_consent": True}}, owner)
        for k in kinds:
            put({"kind": "define_kind", "actor": owner, "board": board,
                 "c": 18, "data": {"name": k, "unit": "assertion",
                                   "axes": None}}, owner)
