"""Versioned pins for independently replaying the two lab histories."""
from .reference import (LEGACY_REVISION, LEGACY_SHA256, REFERENCE_REVISION,
                        REFERENCE_SHA256, SPEC_SHA256, PACK_MANIFEST_SHA256)

LEGACY_PIN = {"stream_revision": LEGACY_REVISION, "kernel_sha256": LEGACY_SHA256,
              "act_encoding": "reference-canonical-json-v1", "history": "reference-empty-chain-v2",
              "framing": "assemble-lab-framed-log-v1", "capture_schema": "assemble-lab/capture-v3"}
FREEZE_PIN = {"stream_revision": REFERENCE_REVISION, "kernel_sha256": REFERENCE_SHA256,
              "spec_sha256": SPEC_SHA256, "pack_manifest_sha256": PACK_MANIFEST_SHA256,
              "act_encoding": "reference-canonical-json-v1", "history": "reference-canonical-order-dag-v1",
              "framing": "assemble-lab-framed-log-v1", "capture_schema": "assemble-lab/capture-v3"}


def pin_for(kmod):
    digest = getattr(kmod, "ASSEMBLE_REFERENCE_SHA256", None)
    if digest == LEGACY_SHA256:
        return dict(LEGACY_PIN)
    if digest == REFERENCE_SHA256:
        return dict(FREEZE_PIN)
    raise ValueError("unrecognized kernel pin")


def history_digest(kernel):
    """Each pinned kernel computes its own versioned history construction."""
    return kernel.history_digest()
