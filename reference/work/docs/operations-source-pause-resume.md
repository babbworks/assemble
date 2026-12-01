> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Operations source activity pause/resume projection

**Status:** implemented locally in Workwarrior Operations, unqualified; no
tests, runtime calls, install or service enablement performed.

The optional Operations source-observation lenses now reconstruct explicit
`activity-started`, `activity-paused`, `activity-resumed`, and
`activity-finished` boundaries in event sequence order. Each transition must
retain the same producer, actor and object, and its source occurrence time may
not move backward. Duplicate starts, unmatched transitions, repeated pauses,
resume without pause, and transitions after finish are reported as invalid
history.

A pause declares one of `handoff`, `provider-reconnect`, `external-wait`,
`user-intervention`, or `unknown`. The projection emits the exact start,
pause, resume and finish event IDs, clipped active and paused segments, elapsed
wall seconds, active seconds, explicit paused seconds, and the activity state
at the requested snapshot. An activity still open at `as_of` is clipped to
that snapshot. Existing source activity totals continue to represent elapsed
wall time; active duration is a separate reported measure.

The implementation does not infer pauses from gaps between events and does not
infer useful effort from active segments. Provider tool-call events are direct
observations of tool boundaries; gaps between them may include hidden model
work, buffering, user waits, or unobserved activity and remain unknown until a
source explicitly reports a pause. Native Operations attempts and outcomes are
unchanged.

Static Python AST parsing and `git diff --check` passed. Tests were not run.
