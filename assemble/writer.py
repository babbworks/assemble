"""Single-host reference-kernel lab Writer with replayable append-only acts.

Framing is an Assemble lab format. SQLite is a disposable projection, not the
record or receipt authority. This is not authentication or production Stream.
"""
from __future__ import annotations

import fcntl
import json
import os
import secrets
import sqlite3
from contextlib import closing, contextmanager
from pathlib import Path

from .bridge import compile_capture, fingerprint, flatten_data, plan, validate_act_schema
from .compatibility import pin_for, history_digest
from .journal import FramedJournal, JournalError, act_bytes, decoded_act, encoded_act
from .material import MaterialStore, _sync_dir
from .reference import genesis, lab_profile, load_kernel

CACHE_APPLICATION_ID = 0x41534D43  # ASMC; identifies disposable files only
FRAME_FIELDS = {"format", "sequence", "previous_frame", "type", "act_base64", "act_digest", "history_digest"}
OPENING_FIELDS = FRAME_FIELDS | {"board", "owner", "caller", "stream_principal", "profile_hash", "pin"}
ATTEMPT_FIELDS = {"format", "sequence", "previous_frame", "type", "caller", "request_key",
                  "fingerprint", "verdict", "board", "profile_hash"}


class ReferenceWriter:
    """One local journal under an OS lock. Caller labels are not authentication."""

    def __init__(self, database: str, kernel_path: str, *, board: str | None = None,
                 owner: str = "root", caller: str = "local", stream_principal: str = "lab-principal"):
        from .bridge import label
        label(owner, "owner")
        label(caller, "caller")
        label(stream_principal, "stream_principal")
        if board is not None:
            label(board, "board")
        self.path = Path(database)  # disposable SQLite cache
        self.root = Path(str(self.path) + ".records")
        self.k = load_kernel(kernel_path)
        self.pin = pin_for(self.k)
        self.profile_hash = lab_profile(self.k).hash
        self.owner, self.caller, self.stream_principal = owner, caller, stream_principal
        created = False
        try:
            self.root.mkdir(mode=0o700)
            created = True
            _sync_dir(self.root.parent)
        except FileExistsError:
            pass
        self.log = FramedJournal(self.root / "acts.log")
        self.attempts = FramedJournal(self.root / "attempts.log")
        self.lock_file = self.root / "writer.lock"
        with self._locked():
            if not self.log.path.exists():
                if not created or self.path.exists():
                    raise JournalError("missing act log; refusing implicit creation or SQLite migration")
                self.board = board or ("lab-" + secrets.token_hex(16))
                kernel = genesis(self.k, self.board, owner)
                opening = kernel.history[0]
                attempt_fd = os.open(self.attempts.path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
                try:
                    os.fsync(attempt_fd)
                finally:
                    os.close(attempt_fd)
                self.log.append({"type": "genesis", "board": self.board, "owner": owner,
                                 "caller": caller, "stream_principal": stream_principal,
                                 "profile_hash": self.profile_hash, "pin": self.pin,
                                 "act_base64": encoded_act(act_bytes(self.k, opening)),
                                 "act_digest": self.k.act_digest(opening),
                                 "history_digest": history_digest(kernel)}, [])
                _sync_dir(self.root)
            else:
                frames = self.log.read()
                if not frames or set(frames[0]) != OPENING_FIELDS or frames[0].get("type") != "genesis":
                    raise JournalError("missing or malformed explicit genesis")
                opened = frames[0]
                self.board = opened.get("board")
                if (not isinstance(self.board, str) or not self.board or opened.get("owner") != owner
                        or opened.get("caller") != caller or opened.get("stream_principal") != stream_principal
                        or opened.get("profile_hash") != self.profile_hash
                        or opened.get("pin") != self.pin or (board is not None and board != self.board)):
                    raise JournalError("opening identity, profile, board or kernel pin mismatch")
            self.material = MaterialStore(self.root / "materials")
            self._state()  # fail closed before serving any operation

    @contextmanager
    def _locked(self):
        fd = os.open(self.lock_file, os.O_CREAT | os.O_RDWR, 0o600)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX)
            yield
        finally:
            fcntl.flock(fd, fcntl.LOCK_UN)
            os.close(fd)

    def _check_caller(self, caller):
        if caller != self.caller:
            raise PermissionError("local caller is outside configured scope")

    def _decode_act(self, raw):
        try:
            obj = json.loads(raw.decode("utf-8"))
            if self.k.canonical_bytes(obj) != raw:
                raise ValueError("noncanonical pinned-kernel act")
            if set(obj) != {"kind", "actor", "board", "c", "phase", "stratum", "roles",
                            "grant", "cites", "declared_o", "reason", "data"}:
                raise ValueError("unknown canonical act fields")
            act = self.k.Act(obj["kind"], obj["actor"], obj["board"],
                             verb=self.k.verb_at(obj["c"]), phase=self.k.Phase(obj["phase"]),
                             stratum=self.k.Stratum(obj["stratum"]), roles=obj["roles"],
                             grant_id=obj["grant"], cites=tuple(obj["cites"]),
                             declared_o=obj["declared_o"], reason=obj["reason"], data=obj["data"])
            validate_act_schema(act)
            data = flatten_data(act.data)
            if (act.board != self.board or act.actor != self.stream_principal
                    or data.get("ingress_caller") != self.caller or act.grant_id is not None
                    or act.cites or act.reason is not None or act.phase != self.k.Phase.INSTANT
                    or act.stratum != self.k.Stratum.REPORTED):
                raise ValueError("unsupported record scope or mode")
            other = act.roles["owner"] != self.owner
            coord = self.k.coord_of(obj["c"])
            if ((coord.f, coord.s, coord.m, coord.o, coord.r, coord.d) != (1, 0, 0, int(other), 1, 0)
                    or act.declared_o != int(other)
                    or act.verb != ("NOTE" if other else "JOURNAL")
                    or (other and act.roles.get("noted_owner") != act.roles["owner"])
                    or act.roles["owner"] != (data["target_owner"] or self.owner)):
                raise ValueError("coordinate or owner derivation mismatch")
            reconstructed = {"actor": act.actor, "ingress_caller": data["ingress_caller"],
                             "source": act.roles["src"], "request_key": data["request_key"],
                             "form": data["application_form"], "digest": data["artifact_digest"],
                             "board": self.board, "profile_hash": self.profile_hash,
                             "storage": data["storage"],
                             "text": act.roles["m"]["value"] if data["storage"] == "inline" else None,
                             "sensitivity": data["sensitivity"], "rights": data["rights"],
                             "target_owner": data["target_owner"], "ingress": data["ingress"]}
            if fingerprint(self.k, reconstructed) != data["request_fingerprint"]:
                raise ValueError("request fingerprint does not bind declared input and policy")
            if act_bytes(self.k, act) != raw:
                raise ValueError("pinned-kernel act cannot be faithfully reconstructed")
            return act
        except (KeyError, IndexError, TypeError, ValueError, UnicodeError) as exc:
            raise JournalError("invalid or unsupported canonical act") from exc

    def _fold(self):
        frames = self.log.read()
        self.log.sync()
        if not frames or set(frames[0]) != OPENING_FIELDS or frames[0].get("type") != "genesis":
            raise JournalError("missing or malformed genesis")
        opening = frames[0]
        if (opening.get("board") != self.board or opening.get("owner") != self.owner
                or opening.get("caller") != self.caller or opening.get("stream_principal") != self.stream_principal
                or opening.get("pin") != self.pin
                or opening.get("profile_hash") != self.profile_hash):
            raise JournalError("opening identity or compatibility pin changed")
        kernel = genesis(self.k, self.board, self.owner)
        first = kernel.history[0]
        if (act_bytes(self.k, first) != decoded_act(opening["act_base64"])
                or self.k.act_digest(first) != opening["act_digest"]
                or history_digest(kernel) != opening["history_digest"]):
            raise JournalError("genesis cannot be faithfully replayed under the pin")
        records, requests = [], {}
        for frame in frames[1:]:
            if set(frame) != FRAME_FIELDS or frame.get("type") != "act":
                raise JournalError("unknown or malformed act frame")
            act = self._decode_act(decoded_act(frame["act_base64"]))
            verdict = kernel.apply(act)
            if (not verdict.accepted or verdict.noop or act_bytes(self.k, act) != decoded_act(frame["act_base64"])
                    or self.k.act_digest(act) != frame["act_digest"]
                    or history_digest(kernel) != frame["history_digest"]):
                raise JournalError("accepted act fails replay or digest check")
            data = flatten_data(act.data)
            key = (data["ingress_caller"], data["request_key"])
            if key in requests:
                raise JournalError("duplicate service request in accepted log")
            result = self._accepted(frame, act, verdict)
            requests[key] = (data["request_fingerprint"], result)
            records.append({"sequence": frame["sequence"], "record": frame["act_digest"],
                            "form": data["application_form"], "actor": act.actor,
                            "caller": data["ingress_caller"],
                            "source": act.roles["src"], "artifact": data["artifact_digest"],
                            "storage": data["storage"], "phase": "instant", "stratum": "reported",
                            "inline": act.roles["m"].get("value") if data["storage"] == "inline" else None})
        return kernel, frames, records, requests

    def _attempts(self):
        if not self.attempts.path.exists():
            raise JournalError("missing durable attempt journal")
        frames = self.attempts.read()
        self.attempts.sync()
        seen = set()
        for item in frames:
            if set(item) != ATTEMPT_FIELDS or item.get("type") != "refusal":
                raise JournalError("unknown or malformed attempt frame")
            key = (item.get("caller"), item.get("request_key"))
            fp = item.get("fingerprint")
            verdict = item.get("verdict")
            if (not all(isinstance(x, str) and x for x in key) or key in seen
                    or item.get("board") != self.board or item.get("profile_hash") != self.profile_hash
                    or not isinstance(fp, str) or len(fp) != 64
                    or any(c not in "0123456789abcdef" for c in fp)
                    or not isinstance(verdict, dict) or verdict.get("accepted") is not False):
                raise JournalError("invalid or duplicate durable refusal")
            seen.add(key)
        return frames

    def _state(self):
        kernel, frames, records, requests = self._fold()
        attempts = self._attempts()
        for attempt in attempts:
            key = (attempt["caller"], attempt["request_key"])
            if attempt["caller"] != self.caller or key in requests:
                raise JournalError("contradictory accepted and refused request records")
        return kernel, frames, records, requests, attempts

    def _accepted(self, frame, act, verdict):
        data = flatten_data(act.data)
        return {"status": "accepted_record_only", "request_key": data["request_key"],
                "record": frame["act_digest"], "artifact": data["artifact_digest"],
                "storage": data["storage"], "sequence": frame["sequence"],
                "verdict": {"accepted": verdict.accepted, "code": verdict.code,
                            "clause": verdict.clause, "detail": verdict.detail, "noop": verdict.noop},
                "kernel": self.pin["kernel_sha256"], "profile_hash": self.profile_hash, "experimental": True}

    def submit(self, *, caller, request_key, payload, artifact, sensitivity="unknown", rights="unknown",
               target_owner=None, ingress=None):
        self._check_caller(caller)
        if not isinstance(payload, dict) or set(payload) != {"actor", "source", "digest", "form", "request_key"}:
            raise ValueError("unexpected or missing candidate field")
        if payload["actor"] != self.stream_principal:
            raise PermissionError("candidate actor must match the declared Stream principal")
        if payload["request_key"] != request_key:
            raise ValueError("candidate request key mismatch")
        planned = plan(actor=self.stream_principal, ingress_caller=caller, source=payload["source"], request_key=request_key,
                       form=payload["form"], body=artifact, sensitivity=sensitivity, rights=rights,
                       target_owner=target_owner, board=self.board, profile_hash=self.profile_hash, ingress=ingress)
        if payload["digest"] != planned["digest"][7:]:
            raise ValueError("artifact digest mismatch")
        fp = fingerprint(self.k, planned)
        with self._locked():
            kernel, frames, records, requests, attempts = self._state()
            key = (caller, request_key)
            prior = requests.get(key)
            refused = [x for x in attempts if (x["caller"], x["request_key"]) == key]
            if len(refused) > 1 or (prior and refused):
                raise JournalError("ambiguous durable request outcome")
            if prior or refused:
                existing_fp = prior[0] if prior else refused[0]["fingerprint"]
                if existing_fp != fp:
                    return {"status": "request_conflict", "request_key": request_key}
                if prior:
                    return {**prior[1], "replayed_receipt": True}
                return {"status": "refused", "request_key": request_key,
                        "verdict": refused[0]["verdict"], "replayed_receipt": True,
                        "kernel": self.pin["kernel_sha256"], "experimental": True}
            if planned["storage"] == "external":
                self.material.put(artifact)  # durable before the act; refusal may leave an orphan
            act = compile_capture(self.k, board=self.board, owner=self.owner,
                                  plan_value=planned, request_fingerprint=fp)
            validate_act_schema(act)
            verdict = kernel.apply(act)
            vv = {"accepted": verdict.accepted, "code": verdict.code, "clause": verdict.clause,
                  "detail": verdict.detail, "noop": verdict.noop}
            if not verdict.accepted:
                try:
                    self.attempts.append({"type": "refusal", "caller": caller, "request_key": request_key,
                                          "fingerprint": fp, "verdict": vv, "board": self.board,
                                          "profile_hash": self.profile_hash}, attempts)
                    _sync_dir(self.root)
                except OSError:
                    return {"status": "unknown", "request_key": request_key, "stage": "refusal_receipt",
                            "observed_verdict": vv, "recovery": "inspect durable journals before retry",
                            "experimental": True}
                return {"status": "refused", "request_key": request_key, "verdict": vv,
                        "kernel": self.pin["kernel_sha256"], "experimental": True}
            if verdict.noop:
                raise JournalError("reference returned no-op without a recoverable accepted request")
            try:
                frame = self.log.append({"type": "act", "act_base64": encoded_act(act_bytes(self.k, act)),
                                         "act_digest": self.k.act_digest(act),
                                         "history_digest": history_digest(kernel)}, frames)
            except OSError:
                return {"status": "unknown", "request_key": request_key, "stage": "act_append",
                        "recovery": "inspect durable journals before retry", "experimental": True}
            return self._accepted(frame, act, verdict)

    def _rebuild_cache(self, records):
        """Disposable cache: answers are derived from replay, never read from SQLite."""
        try:
            created = False
            try:
                fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
                os.close(fd)
                created = True
            except FileExistsError:
                pass
            with closing(sqlite3.connect(str(self.path), timeout=15)) as db:
                if created:
                    db.execute(f"PRAGMA application_id={CACHE_APPLICATION_ID}")
                elif db.execute("PRAGMA application_id").fetchone()[0] != CACHE_APPLICATION_ID:
                    return "unavailable"
                db.execute("CREATE TABLE IF NOT EXISTS projection (seq INTEGER PRIMARY KEY, data TEXT NOT NULL)")
                db.execute("DELETE FROM projection")
                db.executemany("INSERT INTO projection VALUES (?, ?)",
                               [(r["sequence"], json.dumps(r, sort_keys=True)) for r in records])
                db.commit()
            return "rebuilt"
        except sqlite3.Error:
            return "unavailable"

    def records(self, *, caller, form=None):
        self._check_caller(caller)
        if form not in (None, "question", "activity"):
            raise ValueError("unknown form")
        with self._locked():
            kernel, _, records, _, _ = self._state()
            cache_state = self._rebuild_cache(records)
            items = [{k: v for k, v in r.items() if k != "inline"}
                     for r in records if form is None or r["form"] == form]
            return {"records": items, "scope": self.board, "history_digest": history_digest(kernel),
                    "profile_hash": self.profile_hash, "cache": cache_state, "experimental": True}

    def artifact(self, *, caller, reference):
        self._check_caller(caller)
        with self._locked():
            _, _, records, _, _ = self._state()
            matching = [r for r in records if r["artifact"] == reference]
            if not matching:
                raise FileNotFoundError("no accessible record cites this material")
            for item in matching:
                if item["storage"] == "inline":
                    return item["inline"].encode("utf-8")
            state, body = self.material.read(reference)
            if state == "missing":
                raise FileNotFoundError("material missing")
            if state != "present-verified":
                raise RuntimeError("material " + state)
            return body

    def material_state(self, *, caller, record):
        self._check_caller(caller)
        with self._locked():
            _, _, records, _, _ = self._state()
            item = next((x for x in records if x["record"] == record), None)
            if item is None:
                raise FileNotFoundError("record unavailable in this scope")
            if item["storage"] == "inline":
                return {"state": "present-verified", "basis": "inline bytes match logged digest"}
            state, _ = self.material.read(item["artifact"])
            return {"state": state, "basis": "local content-addressed store observation"}

    def orphan_candidates(self, *, caller):
        self._check_caller(caller)
        with self._locked():
            _, _, records, _, _ = self._state()
            return self.material.orphans({r["artifact"] for r in records if r["storage"] == "external"})
