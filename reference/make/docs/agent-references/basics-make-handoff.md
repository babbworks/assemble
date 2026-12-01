> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../../docs/IMPORT-POLICY.md).

# Agent reference: carry a Tasktivity BASICS selection into MAKE

Use this when a WORK task includes a BASICS selection. It carries the exact
selection into MAKE and guides evidence preparation for selected checks. It
does not run checks automatically, authenticate the Tasktivity source, or grant
review authority.

## Resolve the selection

Read the specified Tasktivity task revision and locate the `basics_selections`
entry matching the requested `work_package_id`. Preserve the task ID, revision,
projection package ID, exact selection object and `selection_sha256`. Do not
derive a mode from the work type or infer `off` when there is no selection. A
missing selection is a missing decision; report it before freezing BASICS scope.

Tasktivity's returned hash covers canonical UTF-8 JSON with sorted keys and
compact separators. MAKE recalculates that hash before accepting the handoff.
This detects content changes, but does not authenticate Tasktivity, the task
revision, or `selected_by`; those remain caller-asserted until an authenticated
service boundary exists.

## Compose the preparation bundle

Supply a `tasktivity-basics-handoff/v1` object in the `basics_handoff` field of
`make-preparation-request/v1` `compose` fields, or use
`assembly preparation compose ... --basics-handoff HANDOFF.json`:

```json
{
  "contract": "tasktivity-basics-handoff/v1",
  "task_id": "TASKTIVITY_TASK_ID",
  "task_revision": 3,
  "selections": [
    {
      "work_package_id": "software-service",
      "selection": {"contract": "assemble-basics-selection/v1"},
      "selection_sha256": "HASH_FROM_TASKTIVITY"
    }
  ]
}
```

The abbreviated selection above is a shape illustration; MAKE verifies the
hash against the complete object returned by Tasktivity, so the placeholder
example cannot be applied as-is. Carry one projection per package, at most 100.
The full handoff is preserved in the immutable Preparation Bundle document and
in the frozen Dispatch preparation binding. Review its mode, reason, profile,
rule IDs and lifecycle points before finalization.

If no `basics_handoff` was supplied, the preparation and Dispatch summaries say
“not supplied”; this must never be read as BASICS `off`. A supplied `off`
selection is retained with its reason. `light` and `profile` selections are
retained exactly. This slice does not run checks, create assessments, fetch the
BASICS repository, resolve a newer profile, or block native MAKE review based
on BASICS findings.

Tasktivity remains the source of task state and BASICS selection. MAKE keeps a
content reference needed for reproducible Dispatch history, not a second task
store. A later Tasktivity selection change does not mutate an existing bundle or
Dispatch; prepare a new bundle to use the new revision.

## Prepare evidence for a selected assessment

Follow WORK's `docs/agent-references/basics-work-selection.md` for the complete
bounded procedure. In MAKE, apply only the exact mode, rule IDs and lifecycle
points carried by the frozen selection:

- `off`: preserve the selection and reason; produce no BASICS findings.
- `light`: check only its named task-specific criteria. Do not add software
  release or device-performance work unless selected.
- `profile`: use only the exact pinned profile revision and selected rules.
  If the revision or rule cannot be verified from an available local copy,
  record `not-assessed` with a short reason; do not fetch or substitute a newer
  version automatically.

For each selected rule at the current lifecycle point, identify the precise
target and hash, observable criterion, permitted deterministic check or
measurement, and evidence artifact. Record required/advisory status as declared
by the work contract; do not infer it from the rule's MUST/SHOULD text alone.
Run only checks within the Dispatch's permissions and scope. Keep logs and
measurements in separate bounded return artifacts and reference their hashes.
Use `pass` or `fail` only with evidence bound to the exact target; use
`not-applicable` or `not-assessed` with a reason. Do not treat source inspection
as a measured offline, low-bandwidth or older-device result.

Return an `assemble-basics-assessment/v1` object alongside the regular MAKE
return when the selected lifecycle point calls for one. Bind it to the
Tasktivity selection hash, exact Dispatch/artifact hash, selected rule IDs and
lifecycle point. This is a draft assessment artifact: the existing MAKE path
does not validate it against live Tasktivity state or attach it automatically.
The owner or authorized WORK service decides whether to record it; native
artifact review, Join authorization and publication remain separate decisions.
