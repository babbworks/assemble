> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Operator preparation requests

MAKE owns composition, suggestions, reference rules, native identity, revisions and
readiness. Operator presents native previews and transports draft intent through
Inbox. This increment authorizes draft preparation only.

## Native interface

```sh
assembly preparation plan --from INPUT.json
assembly preparation receive --from PLAN.json --sha256 EXACT_SHA
assembly preparation receive --from PLAN.json --sha256 EXACT_SHA --apply
assembly preparation snapshot
```

`--from -` reads stdin. All return `make-request-result/v1` JSON. Save the plan's
`result` object as PLAN.json. Input is `{action,fields,key?}`; an omitted key gets a
transport retry key, never a native identity. Supported actions are:

| Action | Fields | Native operation |
| --- | --- | --- |
| request | text | capture_request |
| compose | request (BR), question_ids, question_revisions, title/framing/outcomes, references, optional selection_reasons, reference_keys/catalog_sha256 and `basics_handoff` | compose |
| revise | id (PB), rev, complete document, question_revisions for new/refreshed members | revise |
| attach-references | id (PB), rev, reference_keys, catalog_sha256 | attach_references |

The immutable transport is `make-preparation-request/v1`; its hash binds the action
and every field. Native receive preview checks membership revisions, reference
integrity, scope and bundle revisions without writing. Only the enrolled writer
may apply. References are data; their locations are never fetched by these forms.
The library path comes only from host configuration `ASSEMBLY_PREPARATION_CATALOG`,
not browser input. Library versions and selected keys are pinned by hash.

Receipts are stored in external ROOT/preparation-receipts. Identical requests
recover their receipt; changed content under a retained key refuses. Native retry
keys protect creation. A pending preview is retained before mutation; interrupted
revision receipts reconcile the actual native revision/content instead of applying
again. Other intervening changes stop for reconciliation. Durable receipts are
historical; reread the current native view before a new edit.

## Browser workflow and shared views

1. Select questions in Question bank and start a bundle request; their IDs and
   original wording prefill its text. Capture that request through native receipt.
2. Open the resulting BR and explicitly choose membership. Native suggestions show
   metadata/text matching reasons and unresolved scope. Add framing, intended
   outcomes, selection reasons and manual or declared-library references.
3. Preview the composition. On Example Host A, Save draft applies the exact queued request;
   on Mac, Send draft queues it for Example Host A's separate preview/receipt.
4. Open the PB to revise membership, framing, reasons and references. Existing
   question snapshots and member order stay intact. Refreshing a question snapshot
   is explicit and revision-pinned. Native original request and commentary remain.
5. Refresh shared exports after receipt, then refresh the view. Native blockers
   show question acceptance, stale membership and composition readiness.

Reporting periods and resource limits in the framing are proposals. This increment
does not add executable date/budget fields to mutable preparation. Finalization
must separately bind actual recipe, dates and budget under existing rules.

MAKE exports `preparation.json` in the same hash-verified generation as records and
artifact indexes. It contains native request/bundle views, suggestions, current
derived question-review state and blockers. Missing catalog connections or invalid
artifacts remain visible. Operator does not calculate a competing approval state.

An optional `basics_handoff` is hash-validated and copied as selection
provenance; it does not invoke BASICS or authenticate the Tasktivity source. See
the [agent handoff contract](agent-references/basics-make-handoff.md).

Shared requests/receipts live in `inbox/projects/operator-site/preparation-requests`.
No consumer or schedule is installed. This interface exposes no review, acceptance,
Dispatch finalization, research execution, Join or release operation.

Tracking: https://example.invalid/private-tracker
