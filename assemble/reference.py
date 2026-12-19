"""Pinned lab-kernel adapter; this is not a production Stream implementation."""
from __future__ import annotations

import hashlib
import importlib.util
import sys
from pathlib import Path

REFERENCE_SHA256 = "18900846eb96242358f68cd9145b647b7a445a7bc878bbda5b9e03e02cce1f6c"
REFERENCE_REVISION = "ddc065509a083446414c2e104a5d0e4613fac172"


def load_kernel(path: str):
    """Load only the exact inspected Stream reference file supplied by the caller.

    Loading a Python module executes code: this hash pins an experimental
    dependency but is not a general signature or a secure plugin mechanism.
    """
    source = Path(path).read_bytes()
    if hashlib.sha256(source).hexdigest() != REFERENCE_SHA256:
        raise ValueError("reference kernel hash mismatch")
    name = "assemble_pinned_stream_reference"
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ValueError("reference kernel cannot be loaded")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    try:
        # Execute exactly the bytes that were checked, not a second path read.
        exec(compile(source, str(path), "exec"), module.__dict__)
    except BaseException:
        del sys.modules[name]
        raise
    return module


def lab_profile(kmod):
    return kmod.Profile("assemble-lab-records", "0.1", "assemble")


def genesis(kmod, board: str, owner: str):
    """Synthetic only: a standing board with an explicit owner grant."""
    profile = lab_profile(kmod)
    opened = {
        "profile": profile, "profile_hash": profile.hash, "params": {},
        "horizon": "standing-with-review", "reason_relation": "serves",
        "purpose": "assemble synthetic service lab", "pace": "on-demand",
        "suspension_mode": "holding", "owner": owner,
        "horizon_deadline": kmod.OPEN,
        "owner_grant": {"actions": {kmod.OPEN},
                        "scope": kmod.Scope(kmod.OPEN, kmod.OPEN, board, kmod.OPEN, kmod.OPEN),
                        "placement": kmod.OPEN},
    }
    kernel = kmod.Kernel()
    verdict = kernel.apply(kmod.Act("genesis", owner, board, data=opened))
    if not verdict.accepted or verdict.noop:
        raise RuntimeError("reference genesis refused: " + repr(verdict))
    return kernel


def reported_digest_act(kmod, *, actor: str, source: str, board: str,
                        owner: str, digest: str, form: str, request_key: str):
    """Experimental generic bridge to JOURNAL/c66, reported instant.

    The SHA-256 algorithm identifier and domain form are digest-bound in data;
    the reference kernel's digest value encoding is bare hex. This adapter
    does not assert that its treatment of kinds, profiles or typed digests
    fully conforms to the adopted spec.
    """
    return kmod.Act(
        "act", actor, board, verb="JOURNAL", phase=kmod.Phase.INSTANT,
        stratum=kmod.Stratum.REPORTED, declared_o=0,
        roles={"s": actor, "o": "sha256:" + digest, "owner": owner,
               "src": source, "m": {"type": "digest", "value": digest}},
        data={"artifact_algorithm": "sha256", "application_form": form,
              "request_key": request_key, "bridge": "assemble-lab/reported-digest-v1"},
    )
