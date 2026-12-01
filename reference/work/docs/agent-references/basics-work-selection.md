> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../../docs/IMPORT-POLICY.md).

# Agent reference: select and apply BASICS with bounded effort

Status: WORK guidance draft, owner direction 2026-11-20. Use with
[`basics-work-selection.md`](../basics-work-selection.md) and the exact pinned
BASICS-standard revision in the work contract. Operator controls are deferred
until system work is complete.

This reference helps an agent select the smallest useful BASICS scope, carry
that choice through a work package, and report evidence without creating a
general quality score. BASICS assesses declared commitments; native owners
retain decisions about facts, task acceptance, Joins and publication.

## Selection procedure

At intake, before breaking work into execution steps:

1. Identify the deliverable and its operating context: software or hardware
   product, research scan, editorial issue, internal process, or mixed work.
2. Name the commitments the work actually makes. Examples: software must
   remain usable offline; a news scan must show source provenance and coverage
   limits; a hardware design must meet declared interfaces and tolerances.
3. Select one mode for each independently reviewable work package:
   - `profile` when the deliverable is software and the Software Profile's
     declared controls apply. Name the exact rule IDs and lifecycle points.
   - `light` when a small task-specific set of checks is useful and a full
     profile would add irrelevant effort. For a news scan, consider scope,
     source provenance, coverage limits, uncertainty and review lineage.
   - `off` when BASICS checks add no useful evidence for this work. Give one
     concise reason. Keep all existing native safety, integrity and review
     controls in force.
4. If the work contains distinct outputs with different obligations, split
   the selection by work package. Do not make a news scan inherit software
   release rules merely because a software service runs it.
5. Record the mode, reason, exact standard revision, selected profile/rule
   IDs, lifecycle points and actor/time as an
   `assemble-basics-selection/v1` reference on the Tasktivity task. Set
   `work_package_id` when different packages need separate selections. The
   service validates the contract shape and returns its canonical hash.
   `selected_by` is caller-asserted, not proof of human approval. On a new
   agent-proposed task, the selection remains part of that proposal. Do not
   change the selection on a human-directed or human-approved task without
   explicit owner direction; Tasktivity v1 does not yet provide a pending
   review state specifically for BASICS changes.

The agent proposes; it does not silently choose a stricter profile, waive a
required control or represent a draft standard as formal certification.

## Before a selected assessment

Read only the exact Shared Core/profile revision and rule IDs named by the
contract. For each selected rule, record:

- what declared commitment the rule is checking;
- the lifecycle point and exact input/artifact hashes in scope;
- the observable evidence or deterministic command that can establish it;
- whether the rule is required or advisory under the selected work contract;
- the smallest necessary evidence location and any known limitation.

Do not copy the full standard into each Dispatch or prompt. Store the revision
pin and rule IDs once in the work contract; pass a short reference plus the
relevant criteria to the worker. If the pinned source is unavailable, changed,
or cannot be verified, stop the BASICS assessment and report that state rather
than substituting a newer profile silently.

## MAKE lifecycle handoff

Carry the selected WORK/Tasktivity contract through MAKE without making MAKE a
second owner of the selection:

| MAKE stage | Agent or service action | Evidence to retain | Authority boundary |
|---|---|---|---|
| Intake and preparation | Resolve the Tasktivity task and the selection for each `work_package_id`. Check the selection hash, pinned standard revision, mode, rules and lifecycle points. Do not infer `off` when a selection is absent; report the missing selection before freezing BASICS scope. | Task ID/revision, selection hash, and a compact per-package summary in the preparation record. | Only the WORK task owner may change the selection. The MAKE agent can propose a change, not apply it. |
| Dispatch freeze | Copy the exact selection reference/hash and applicable rule IDs into the immutable Dispatch contract. Give the worker only the selected criteria and evidence instructions. | Dispatch ID/hash, selection hash, rule IDs and expected evidence. | A worker cannot add stricter criteria, waive required criteria or substitute a newer BASICS revision. |
| Execution and return | Run checks only for selected rules at selected lifecycle points. Bind each assessment to the exact returned artifact hash and include compact findings plus hashed evidence references. Keep detailed measurements in separate artifacts. | Assessment contract, target hash, selection hash, assessor/time and evidence hashes. | An assessment reports declared-criteria conformance; it does not establish factual truth or accept a returned artifact. |
| Digest and Join review | Present selected findings, failed required checks, exceptions and evidence links beside the native digest or Join proposal. Preserve their exact source artifact and selection references. | Review projection linked to the immutable assessment and artifact hashes. | Native digest decisions, Join review/authorization and fact review stay with their existing owners. |
| Bay and publication preparation | Carry only eligible reviewed assessments into the issue/build evidence set. Reassess when the selected lifecycle point or exact target artifact changes. | Package/build manifest lists included assessment IDs and hashes. | BASICS does not include/exclude issue items, release an edition, send it or deploy it. |

For `off`, carry the selection hash and reason and perform no BASICS
assessment. For `light`, run only its named work-specific checks. For `profile`,
use only the pinned profile/rules. If a selection or evidence reference is
unavailable, preserve the native workflow state and report the BASICS gap; do
not silently switch modes or block a native decision unless the work contract
made a specific BASICS rule required.

## Evidence and low-overhead reporting

Prefer deterministic checks for measurable claims. Run them only when the
selection calls for them. For software resilience criteria, specify the
supported device tier, network/storage conditions, operation attempted,
measurement method and observed result. “Works offline” or “fast” without
those details is not evidence. For news scans, use the light criteria selected
at intake; do not run device benchmarks or software supply-chain checks.

Attach compact structured findings to the exact task/Dispatch/artifact:

```json
{
  "contract": "assemble-basics-assessment/v1",
  "work_package_id": "software-service",
  "selection_sha256": "EXACT_SELECTION_HASH",
  "lifecycle_point": "returned-artifact",
  "target": {
    "kind": "artifact",
    "id": "NATIVE_ID",
    "revision": null,
    "sha256": "ARTIFACT_HASH"
  },
  "findings": [{
    "rule_id": "BASICS-RULE-ID",
    "requirement": "required",
    "result": "pass",
    "evidence": [{"ref": "private-evidence://receipt/1", "sha256": "EVIDENCE_HASH"}]
  }],
  "assessor": {"kind": "agent", "id": "agent:codex"},
  "assessed_at": "2026-11-20T10:00:00Z"
}
```

The record's selection hash must resolve to the exact selection in the same or
an earlier Tasktivity task revision. The pinned standard revision is obtained
from that selection. Use only `pass`, `fail`, `not-applicable`, or
`not-assessed`; each finding declares `required` or `advisory`. A pass/fail
needs hashed evidence. `not-applicable` and `not-assessed` need short reasons.
The assessor's requirement classification remains an attributed interpretation,
not a BASICS authority or authenticated policy decision. Do not use an
aggregate score to conceal a failed required rule.

Put detailed logs, measurements or long explanations in separate durable
artifacts and reference their hashes. Keep routine Tasktivity/Operations
events compact: selection mode, rule IDs, target hash, outcome, evidence
reference and next action. Do not append chain-of-thought or duplicate full
logs to high-volume task/event streams.

## Record an assessment in Tasktivity

An agent may add a BASICS assessment to the current task without changing its
human-directed selection. First fetch the latest task revision and its complete
`references` array. Preserve every existing reference byte-for-byte, append the
validated assessment, and submit a `task.revise` request with that exact
`expected_revision`, a unique `request_key`, and the agent actor. Do not copy a
stale reference list from an earlier revision or include unrelated task edits.

Preview the request, inspect the returned task ID, revision and assessment
selection/target hashes, then apply the same request with the exact preview
`plan_sha256`:

```sh
tasktivity --store /path/to/external/tasktivity.sqlite3 service task.revise \
  --input add-basics-assessment.json
tasktivity --store /path/to/external/tasktivity.sqlite3 service task.revise \
  --input add-basics-assessment.json --apply --plan-sha256 PREVIEW_HASH
```

The request's `changes.references` contains the full preserved reference list
plus the new assessment. Tasktivity checks the selection hash against current or
historical task selections and validates the finding/evidence shape; it does
not verify that evidence is true, authenticate the actor or approve a failed
finding. If the task revision changed after the preview, fetch it again and
rebuild the request. A human owner remains responsible for task acceptance,
exceptions, Join decisions and publication.

## Exceptions and handoff

When a required criterion cannot be met, record the exact rule, affected
artifact, observable evidence, impact and proposed next action. An agent may
suggest a scoped exception, but it cannot approve the exception on behalf of
the owner. Do not relabel a failure as a pass. Keep a selected assessment's
result bound to the exact selection and target hashes; changed inputs or
artifacts require a new assessment.

At each lifecycle handoff, include only:

1. selected mode and selection revision/hash;
2. profile, rule IDs and lifecycle point (omit for `off`);
3. target record/artifact IDs and hashes;
4. compact findings/evidence references and unresolved required failures;
5. the next responsible reviewer or service.

The receiving agent must preserve the selection. If scope changes enough that
the selected mode no longer fits, propose a revised selection and wait for the
owner-directed contract update before applying additional checks.
