> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../../docs/IMPORT-POLICY.md).

# Agent reference: carry BASICS selection from Tasktivity into MAKE

Status: WORK contract guidance (2026-11-21). Tasktivity selection records and
MAKE's hash-verified Preparation/Dispatch handoff are implemented locally.
Tasktivity authentication, BASICS assessment generation and Operator-site
controls remain pending.

## Read the task contract

Before MAKE preparation, resolve the Tasktivity task and exact revision named by
WORK. Read its `basics_selections` projection and match the requested
`work_package_id`. Carry all of:

- Tasktivity task ID and revision;
- package ID (or `task` for the default);
- exact selection object and `selection_sha256`;
- BASICS repository, version, status and exact revision;
- mode, reason, profile, rule IDs and lifecycle points.

Do not infer a selection from the task title, service, profile, region, routing
tags or prior jobs. If no selection exists for the package, propose one through
the Tasktivity contract path only for a new agent-proposed task. Tasktivity v1
does not place BASICS revisions into a separate pending-review queue; do not use
`task.revise` to change a human-directed or human-approved task's selection
without explicit owner direction. Do not assume absence means `off`. If an
owner or explicit WORK contract declares BASICS applicable, record the missing
choice and pause that BASICS-scoped Dispatch until the owner supplies the
selection. Otherwise preserve “not supplied” and continue the native workflow
while Q-BS-02 remains open; do not infer applicability from a title, work type
or past run, and do not impose software-profile checks on news scans or other
work without an applicable selection.

## Freeze the selection into MAKE records

At preparation time, MAKE should record the Tasktivity IDs/revision and the
selection hash in its native Preparation Bundle. The frozen Dispatch should
carry that same reference and hash. This is a content reference, not a transfer
of authority or a second canonical Tasktivity store. The worker receives the
selected criteria, not the entire BASICS repository or unrelated profile rules.

If Tasktivity advances or the selection hash no longer matches the frozen
bundle, do not silently substitute the new selection. Prepare a new bundle or
record an explicit owner-directed amendment using MAKE's existing revision and
review rules.

## Apply only the chosen mode

- `off`: record the explicit selection and reason; skip BASICS assessment.
  Keep MAKE's native provenance, quality checks, review and Join controls.
- `light`: apply only the named checklist or criterion IDs at the declared
  lifecycle points. Do not add software-profile requirements by default.
- `profile`: load only the named profile and rule IDs from the exact pinned
  BASICS revision. If that revision or a selected rule cannot be resolved,
  report `not-assessed`; do not substitute the latest version.

Assessment evidence attaches to the exact target record and artifact hashes.
Use `pass`, `fail`, `not-applicable` or `not-assessed` per selected rule,
with evidence or a reason. Keep recommendations distinct from required
failures. A new artifact hash needs a new assessment.

### Software-profile evidence focus

When the selected profile is the BASICS Software Profile, first identify the
declared simplest maintained device and its actual resource limits. For
resilience/performance criteria, record the device tier, operating system,
available storage, connection conditions (including low bandwidth, latency,
loss or offline state as relevant), workload, method/command, software revision
and measured result. Do not replace these with an unspecified “passed” label.

Map only selected rule IDs to the lifecycle evidence they need. Relevant
examples include `BASICS-SW-004` and Shared Core `BASICS-SC-040/041` for the
simplest profile and degraded/offline behavior; `BASICS-SW-010..013` for local
changes, durable deferral, interruption recovery and visible sync failure; and
`BASICS-SW-050` with Shared Core `BASICS-SC-060/061` for measurable quality and
performance evidence. `BASICS-SW-040/041` belongs to release preparation for
SBOM and build provenance. These examples do not add rules absent from the
selection, establish a pass, or authorize a release.

Keep detailed command output in a bounded evidence artifact. Attach its hash,
the target artifact hash, device/network profile and concise measurements to
the assessment. Mark a check `not-assessed` when the target device or network
conditions are unavailable; do not infer resilience from source review alone.

## Preserve native authority and limits

BASICS findings inform MAKE's existing reviewer and owner decisions. They never
establish factual truth, accept a Join, approve an exception, or release an
edition. A required failure may block readiness only when the selection marks
that requirement; any exception remains an explicit owner decision.

For software-profile resilience claims, evidence names the device tier,
network/storage conditions, operation, measurement method and result. A
news-scan `light` selection does not trigger device benchmarks or software
supply-chain work. A selection by itself is not an assessment or a conformance
claim.
