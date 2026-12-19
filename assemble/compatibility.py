"""The lab's mechanically replaceable reference-kernel compatibility pin.

This is not a claim that reference JSON or the reference history chain is the
adopted wire format. A re-pin requires a versioned migration and replay proof.
"""
from .reference import REFERENCE_REVISION, REFERENCE_SHA256

PIN = {"stream_revision": REFERENCE_REVISION, "kernel_sha256": REFERENCE_SHA256,
       "act_encoding": "reference-canonical-json-v1", "history": "reference-empty-chain-v2",
       "framing": "assemble-lab-framed-log-v1", "capture_schema": "assemble-lab/capture-v3"}


def history_digest(kernel):
    """Isolate the pinned kernel's chain, which differs from the adopted description."""
    return kernel.history_digest()
