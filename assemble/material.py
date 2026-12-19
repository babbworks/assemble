"""Exact material storage for the local experiment, never an access grant."""
from __future__ import annotations

import hashlib
import os
import re
import tempfile
from enum import Enum
from pathlib import Path

_DIGEST = re.compile(r"^sha256:([0-9a-f]{64})$")


class MaterialState(str, Enum):
    PRESENT_VERIFIED = "present-verified"
    MISSING = "missing"
    CORRUPT = "corrupt"
    UNAVAILABLE = "unavailable"
    WITHHELD = "withheld"
    DELETED = "deleted"
    PENDING = "pending"


# The latter three require evidence/policy mechanisms not implemented here.
UNMAPPED_EVIDENCE_STATES = (MaterialState.WITHHELD, MaterialState.DELETED, MaterialState.PENDING)


def reference(body: bytes) -> str:
    return "sha256:" + hashlib.sha256(body).hexdigest()


def _sync_dir(path: Path) -> None:
    fd = os.open(path, os.O_RDONLY | getattr(os, "O_DIRECTORY", 0))
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


class MaterialStore:
    """Local single-host CAS. Evidence states are deliberately conservative."""

    def __init__(self, root: str | Path):
        self.root = Path(root)
        if not self.root.exists():
            self.root.mkdir(parents=True, exist_ok=True, mode=0o700)
            _sync_dir(self.root.parent)
        self.objects = self.root / "sha256"
        if not self.objects.exists():
            self.objects.mkdir(mode=0o700)
            _sync_dir(self.root)

    def _path(self, digest: str) -> Path:
        match = _DIGEST.fullmatch(digest) if isinstance(digest, str) else None
        if not match:
            raise ValueError("material reference must be tagged sha256 lowercase hex")
        return self.objects / match.group(1)

    def put(self, body: bytes) -> str:
        if not isinstance(body, bytes) or not body:
            raise ValueError("material must be nonempty bytes")
        digest = reference(body)
        path = self._path(digest)
        if path.exists():
            state, existing = self.read(digest)
            if state != "present-verified" or existing != body:
                raise RuntimeError("existing material is corrupt or mismatched")
            return digest
        fd, name = tempfile.mkstemp(prefix=".pending-", dir=self.objects)
        try:
            with os.fdopen(fd, "wb") as out:
                out.write(body)
                out.flush()
                os.fsync(out.fileno())
            # The writer serializes calls. Existing objects are verified above.
            os.replace(name, path)
            _sync_dir(self.objects)
        finally:
            if os.path.exists(name):
                os.unlink(name)
        return digest

    def read(self, digest: str) -> tuple[str, bytes | None]:
        path = self._path(digest)
        try:
            body = path.read_bytes()
        except FileNotFoundError:
            return "missing", None
        except OSError:
            # An access error does not establish deliberate withholding/deletion.
            return "unavailable", None
        if reference(body) != digest:
            return "corrupt", None
        return "present-verified", body

    def orphans(self, referenced: set[str]) -> list[str]:
        """Return candidates only; deletion is a separate operation."""
        result = []
        for path in self.objects.iterdir():
            if path.is_file() and re.fullmatch(r"[0-9a-f]{64}", path.name):
                digest = "sha256:" + path.name
                if digest not in referenced:
                    result.append(digest)
        return sorted(result)
