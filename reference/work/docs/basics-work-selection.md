> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# BASICS selection for Assemble work

Status: owner-confirmed direction; Tasktivity validates selection and assessment
references locally (2026-11-20). Code is unqualified. MAKE propagation and
assessment generation against real artifacts remain pending.
Reference baseline: `BASICS-standard`, Shared Core and Software Profile v0.1.1
(Draft). This records an Assemble selection mechanism; it does not claim formal
BASICS conformance.

## Purpose

Apply BASICS only where it improves the work. The selected mode is part of the
WORK task / work-package contract and is carried into MAKE preparation,
Dispatch, returned-artifact assessment and release evidence. It never replaces
native review or publication authority.

## Modes

- `off`: no BASICS assessment for this work. Record the selection and concise
  reason when BASICS would otherwise be applicable. Existing native workflow,
  safety, integrity and review controls still apply.
- `light`: a small, task-specific checklist. For regional news scans this can
  cover scope, source provenance, coverage limits, uncertainty and review
  lineage. Do not import software-release controls into a scan.
- `profile`: apply a named profile and selected rules at the lifecycle points
  relevant to the work. Software creation/release normally selects the BASICS
  Software Profile; other profiles require an explicit fit to the task.

## Selection record

The proposed `assemble-basics-selection/v1` object contains:

```json
{
  "contract": "assemble-basics-selection/v1",
  "work_package_id": "regional-scan",
  "mode": "off",
  "reason": "This regional scan has no software deliverable requiring BASICS checks.",
  "standard": {
    "repository": "babbworks/BASICS-standard",
    "version": "0.1.1",
    "revision": "de4a3c3af71472b25e3e6e77fb7591e5247da4f7",
    "status": "Draft"
  },
  "profile": null,
  "rule_ids": [],
  "lifecycle_points": [],
  "selected_by": {"kind": "human", "id": "operator-ref"},
  "selected_at": "2026-11-20T10:00:00Z"
}
```

The selection is stored as a typed Tasktivity task reference and therefore
travels with a revision of the WORK task contract. Tasktivity returns it in
`basics_selections` with a canonical content hash. A task may hold one selection
per `work_package_id`; omit the field for the task-level default. This gives
MAKE a precise reference to consume without making Tasktivity or WORK the owner
of BASICS rules themselves.

For `profile`, `profile` names the profile and `rule_ids` names the applicable
criteria. For `light`, name a checklist profile or list the task-specific rule
IDs and lifecycle points. `off` has no profile, rule IDs or lifecycle points.
Pin the exact standard revision (commit or content hash); the version label
alone is not an integrity pin. The current local baseline is commit
`de4a3c3af71472b25e3e6e77fb7591e5247da4f7`. Changing the selection after work
begins creates a new task revision and records its reason; earlier assessments
remain bound to their original selection.

Tasktivity validates the selection shape and hash but does not authenticate
`selected_by` or decide whether the person had authority to choose that mode.
Those identities remain caller-asserted until an authenticated Operator/API
boundary exists. Agents may add or revise BASICS selections only on
agent-proposed, unauthorised tasks, and may not change a selection attributed
to a human or service. A human-directed or human-approved task's selection
requires owner direction to change. Tasktivity enforces that boundary in its
revision service; this is not a separate pending-review queue.

## Assessment and authority

An assessment is evidence attached to the owning native task, Dispatch,
artifact, or release record. Tasktivity can carry an assessment as a typed
`assemble-basics-assessment/v1` reference. It stores the exact selection hash,
selected lifecycle point, target identity/revision/hash, per-rule findings,
hashed evidence references, assessor attribution and time. The selection hash
must resolve to a selection in the same or an earlier revision of that task.
The earlier revision remains available in Tasktivity's append-only event
history when a task's active selection later changes.

```json
{
  "contract": "assemble-basics-assessment/v1",
  "work_package_id": "software-service",
  "selection_sha256": "EXACT_SELECTION_HASH",
  "lifecycle_point": "returned-artifact",
  "target": {
    "kind": "artifact",
    "id": "MAKE-ARTIFACT-ID",
    "revision": null,
    "sha256": "EXACT_ARTIFACT_HASH"
  },
  "findings": [{
    "rule_id": "BASICS-SW-010",
    "requirement": "required",
    "result": "pass",
    "evidence": [{"ref": "private-evidence://receipt/1", "sha256": "EVIDENCE_HASH"}]
  }],
  "assessor": {"kind": "agent", "id": "agent:codex"},
  "assessed_at": "2026-11-20T10:00:00Z"
}
```

Each finding uses `pass`, `fail`, `not-applicable`, or `not-assessed`, and
declares whether its criterion is `required` or `advisory`. A pass or fail must
point to exact evidence hashes; not-applicable and not-assessed require a
reason. The `requirement` value is an assessor's interpretation of the pinned
profile and is not authenticated by Tasktivity. No aggregate pass score is
stored. Detailed logs, measurements and explanations stay in separate durable
artifacts and are referenced by hash.

BASICS can assess conformance to declared criteria. It cannot decide factual
truth, accept a Join, approve a task, or release/publish an edition. A check may
block a workflow only when the selected contract marks that rule as required;
an owner-approved exception is retained as evidence, not hidden as a pass.

## Selection workflow and sequencing

During the current system-only phase, agent guidance proposes `off`, `light`,
or a named `profile` with a concise reason. The owner can direct a different
selection before Dispatch. Operator controls can expose the same fields later;
UI implementation remains parked. Selection should be low-friction and must
not trigger unselected checks or generate large reports.

Tasktivity now validates the selection and assessment envelopes and exposes
their canonical hashes. First MAKE implementation should consume the selection
through Preparation/Dispatch and produce one compact software-profile
assessment attached to exact artifacts. Qualification should measure the workload on the simplest
supported device and under degraded connectivity/storage, with bounded
payloads, local durable writes, visible failures and explicit recovery. A
regional scan should demonstrate `off` or `light` without software-profile
overhead.
