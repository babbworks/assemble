"""Single-host synthetic Writer backed by a pinned reference kernel.

SQLite serializes transactions for this one local database. The reference
kernel is replayed inside each transaction; accepted acts, retained artifacts
and service receipts commit together. No multi-host or production claim.
"""
from __future__ import annotations

import hashlib
from contextlib import closing
import json
import os
import secrets
import sqlite3
from pathlib import Path

from .reference import REFERENCE_SHA256, genesis, lab_profile, load_kernel

SCHEMA = 1
MAX_ARTIFACT = 1024 * 1024


def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


class ReferenceWriter:
    """Local-process adapter for a single synthetic board on a local filesystem.

    caller is a configured local identity label, not authenticated proof.
    The OS account that can open the database is trusted.
    """

    def __init__(self, database: str, kernel_path: str, *, board: str | None = None,
                 owner: str = "root", caller: str = "local"):
        if not all(isinstance(v, str) and v for v in (owner, caller)):
            raise ValueError("owner and local caller must be explicit strings")
        if board is not None and (not isinstance(board, str) or not board):
            raise ValueError("board must be a nonempty string when supplied")
        self.path = Path(database)
        self.k = load_kernel(kernel_path)
        self.profile_hash = lab_profile(self.k).hash
        self.owner, self.caller = owner, caller
        # Create the database privately without changing permissions of an existing file.
        try:
            fd = os.open(str(self.path), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
            os.close(fd)
        except FileExistsError:
            pass
        with closing(self._connect()) as db:
            db.execute("CREATE TABLE IF NOT EXISTS metadata (key TEXT PRIMARY KEY, value TEXT NOT NULL)")
            db.execute("CREATE TABLE IF NOT EXISTS events (seq INTEGER PRIMARY KEY, act_json TEXT NOT NULL, act_digest TEXT NOT NULL UNIQUE, history_digest TEXT NOT NULL)")
            db.execute("CREATE TABLE IF NOT EXISTS artifacts (digest TEXT PRIMARY KEY, body BLOB NOT NULL)")
            db.execute("CREATE TABLE IF NOT EXISTS requests (caller TEXT NOT NULL, request_key TEXT NOT NULL, fingerprint TEXT NOT NULL, result TEXT NOT NULL, PRIMARY KEY(caller, request_key))")
            db.execute("BEGIN IMMEDIATE")
            old = db.execute("SELECT value FROM metadata WHERE key='identity'").fetchone()
            if old is None:
                selected_board = board or ("lab-" + secrets.token_hex(16))
                identity = {"schema": SCHEMA, "kernel": REFERENCE_SHA256, "board": selected_board,
                            "owner": owner, "caller": caller, "profile_hash": self.profile_hash}
                db.execute("INSERT INTO metadata VALUES ('identity', ?)", (canonical(identity),))
            else:
                identity = json.loads(old[0])
                selected_board = identity.get("board")
                if (identity != {"schema": SCHEMA, "kernel": REFERENCE_SHA256, "board": selected_board,
                                 "owner": owner, "caller": caller, "profile_hash": self.profile_hash}
                        or not isinstance(selected_board, str) or not selected_board
                        or (board is not None and selected_board != board)):
                    raise ValueError("database identity or pinned kernel does not match")
            self.board = selected_board
            db.commit()

    def _connect(self):
        db = sqlite3.connect(str(self.path), timeout=15, isolation_level=None)
        db.execute("PRAGMA busy_timeout=15000")
        return db

    def _check_caller(self, caller):
        if caller != self.caller:
            raise PermissionError("local caller is outside configured scope")

    def _act(self, payload):
        # Only JSON values accepted, avoiding silent per-instance conversions.
        if set(payload) != {"actor", "source", "digest", "form", "request_key"}:
            raise ValueError("unexpected or missing candidate field")
        from .reference import reported_digest_act
        return reported_digest_act(self.k, board=self.board, owner=self.owner, **payload)

    def _fold(self, db):
        kernel = genesis(self.k, self.board, self.owner)
        if kernel.boards[self.board].profile_hash != self.profile_hash:
            raise RuntimeError("synthetic profile identity changed")
        for body, expected_act, expected_history in db.execute(
                "SELECT act_json, act_digest, history_digest FROM events ORDER BY seq"):
            act = self._act(json.loads(body))
            verdict = kernel.apply(act)
            if (not verdict.accepted or verdict.noop or self.k.act_digest(act) != expected_act
                    or kernel.history_digest() != expected_history):
                raise RuntimeError("stored history does not replay against pinned reference kernel")
        return kernel

    def submit(self, *, caller: str, request_key: str, payload: dict, artifact: bytes):
        self._check_caller(caller)
        if not isinstance(request_key, str) or not request_key or len(request_key) > 200:
            raise ValueError("request_key must be a nonempty string of at most 200 characters")
        if not isinstance(artifact, bytes) or not artifact or len(artifact) > MAX_ARTIFACT:
            raise ValueError("artifact must be nonempty bytes up to 1 MiB")
        if not isinstance(payload, dict) or payload.get("request_key") != request_key:
            raise ValueError("candidate request key mismatch")
        if payload.get("actor") != caller:
            raise PermissionError("candidate actor must match local caller")
        digest = hashlib.sha256(artifact).hexdigest()
        if payload.get("digest") != digest:
            raise ValueError("artifact digest mismatch")
        body = canonical(payload)
        fingerprint = hashlib.sha256(canonical({"caller": caller, "candidate": payload}).encode()).hexdigest()
        with closing(self._connect()) as db:
            db.execute("BEGIN IMMEDIATE")
            prior = db.execute("SELECT fingerprint, result FROM requests WHERE caller=? AND request_key=?",
                               (caller, request_key)).fetchone()
            if prior is not None:
                if prior[0] != fingerprint:
                    db.rollback()
                    return {"status": "request_conflict", "request_key": request_key}
                result = json.loads(prior[1])
                db.rollback()
                return {**result, "replayed_receipt": True}
            kernel = self._fold(db)
            act = self._act(payload)
            verdict = kernel.apply(act)
            result = {"status": "accepted_noop" if verdict.noop else ("accepted_record" if verdict.accepted else "refused"),
                      "request_key": request_key,
                      "verdict": {"accepted": verdict.accepted, "code": verdict.code,
                                  "clause": verdict.clause, "detail": verdict.detail, "noop": verdict.noop},
                      "kernel": REFERENCE_SHA256,
                      "profile_hash": kernel.boards[self.board].profile_hash, "experimental": True}
            if verdict.accepted and not verdict.noop:
                cited = self.k.act_digest(act)
                old = db.execute("SELECT body FROM artifacts WHERE digest=?", (digest,)).fetchone()
                if old is not None and old[0] != artifact:
                    raise RuntimeError("artifact hash collision")
                db.execute("INSERT OR IGNORE INTO artifacts VALUES (?, ?)", (digest, artifact))
                cursor = db.execute("INSERT INTO events(act_json, act_digest, history_digest) VALUES (?, ?, ?)",
                                    (body, cited, kernel.history_digest()))
                result.update({"record": cited, "artifact": "sha256:" + digest, "sequence": cursor.lastrowid})
            db.execute("INSERT INTO requests VALUES (?, ?, ?, ?)",
                       (caller, request_key, fingerprint, canonical(result)))
            db.commit()
            return result

    def records(self, *, caller: str, form: str | None = None):
        self._check_caller(caller)
        if form not in (None, "question", "activity"):
            raise ValueError("unknown form")
        with closing(self._connect()) as db:
            db.execute("BEGIN")
            kernel = self._fold(db)
            items = []
            for seq, body, digest in db.execute("SELECT seq, act_json, act_digest FROM events ORDER BY seq"):
                item = json.loads(body)
                if form is None or item["form"] == form:
                    items.append({"sequence": seq, "record": digest, "form": item["form"],
                                  "actor": item["actor"], "source": item["source"],
                                  "artifact": "sha256:" + item["digest"],
                                  "phase": "instant", "stratum": "reported"})
            return {"records": items, "scope": self.board, "history_digest": kernel.history_digest(),
                    "profile_hash": kernel.boards[self.board].profile_hash, "experimental": True}

    def artifact(self, *, caller: str, reference: str):
        self._check_caller(caller)
        if not isinstance(reference, str) or not reference.startswith("sha256:") or len(reference) != 71:
            raise ValueError("expected sha256 artifact reference")
        digest = reference[7:]
        with closing(self._connect()) as db:
            db.execute("BEGIN")
            self._fold(db)
            row = db.execute("SELECT body FROM artifacts WHERE digest=?", (digest,)).fetchone()
            if row is None:
                raise FileNotFoundError("artifact unavailable")
            if hashlib.sha256(row[0]).hexdigest() != digest:
                raise RuntimeError("artifact digest mismatch")
            return row[0]
