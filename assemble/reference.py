"""Pinned lab-kernel adapter; this is not a production Stream implementation."""
from __future__ import annotations

import hashlib
import importlib.util
import sys
from pathlib import Path

LEGACY_SHA256 = "18900846eb96242358f68cd9145b647b7a445a7bc878bbda5b9e03e02cce1f6c"
LEGACY_REVISION = "ddc065509a083446414c2e104a5d0e4613fac172"
REFERENCE_SHA256 = "564ef3b62960504c42f26d6c417257190756f23a00f2df870ce8e6a7acf8e3cb"
REFERENCE_REVISION = "f43a4b4ca72077f70c79d09838e2fc431224122d"
SPEC_SHA256 = "e1e5531a5dbb10b68623958faaa9998921537c0b9a1b2bb5879ccf2123758ef7"
PACK_MANIFEST_SHA256 = "0118340dc110423e191c180ac2da812f2b9535ae3567cf90188a75e35160913f"


def load_kernel(path: str):
    """Load only the exact inspected Stream reference file supplied by the caller.

    Loading a Python module executes code: this hash pins an experimental
    dependency but is not a general signature or a secure plugin mechanism.
    """
    source = Path(path).read_bytes()
    digest = hashlib.sha256(source).hexdigest()
    if digest not in {REFERENCE_SHA256, LEGACY_SHA256}:
        raise ValueError("reference kernel hash mismatch")
    name = "assemble_pinned_stream_reference_" + digest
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
        module.ASSEMBLE_REFERENCE_SHA256 = digest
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
    the selected pinned reference determines the digest value form. This is
    a kernel probe, not an application bridge or conformance claim.
    """
    return kmod.Act(
        "act", actor, board, verb="JOURNAL", phase=kmod.Phase.INSTANT,
        stratum=kmod.Stratum.REPORTED, declared_o=0,
        roles={"s": actor, "o": "sha256:" + digest, "owner": owner,
               "src": source, "m": {"type": "digest", "value": ("sha256:" + digest if kmod.ASSEMBLE_REFERENCE_SHA256 == REFERENCE_SHA256 else digest)}},
        data={"artifact_algorithm": "sha256", "application_form": form,
              "request_key": request_key, "bridge": "assemble-lab/reported-digest-v1"},
    )


def verify_freeze_pack(directory: str):
    """Verify the named freeze pack without importing or copying its code.

    A successful check establishes byte identity with the pinned manifest, not
    authenticity, adoption, legal correctness, or runtime authorization.
    """
    root = Path(directory).resolve(strict=True)
    manifest = (root / 'MANIFEST.sha256').read_bytes()
    if hashlib.sha256(manifest).hexdigest() != PACK_MANIFEST_SHA256:
        raise ValueError('freeze manifest hash mismatch')
    try:
        lines = manifest.decode('ascii').splitlines()
    except UnicodeDecodeError as exc:
        raise ValueError('invalid freeze manifest') from exc
    if len(lines) != 58:
        raise ValueError('unexpected freeze manifest denominator')
    entries = {}
    for line in lines:
        try:
            digest, relative = line.split('  ', 1)
        except ValueError as exc:
            raise ValueError('invalid freeze manifest row') from exc
        if (len(digest) != 64 or any(c not in '0123456789abcdef' for c in digest)
                or not relative or relative in entries or Path(relative).is_absolute()
                or '..' in Path(relative).parts):
            raise ValueError('invalid freeze manifest entry')
        path = (root / relative).resolve(strict=True)
        if not path.is_relative_to(root) or not path.is_file():
            raise ValueError('freeze manifest path escapes pack')
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError('freeze pack entry hash mismatch: ' + relative)
        entries[relative] = digest
    if entries.get('kernel/kernel.py') != REFERENCE_SHA256 or entries.get('spec/gen-spec-2.md') != SPEC_SHA256:
        raise ValueError('freeze manifest does not bind expected kernel and spec')
    return {'stream_revision': REFERENCE_REVISION, 'manifest_sha256': PACK_MANIFEST_SHA256,
            'kernel_sha256': REFERENCE_SHA256, 'spec_sha256': SPEC_SHA256,
            'verified_entries': len(entries), 'qualification': 'byte identity only'}
