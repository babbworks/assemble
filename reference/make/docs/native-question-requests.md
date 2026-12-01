> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Native question requests

MAKE owns question-request validation, native IDs, durable receipts and recovery.
Operator supplies the form and copies request/receipt projections through Inbox.
Terminal clients and agents use the same structured process interface.

## Commands

```sh
assembly request capabilities
assembly request preview --from INPUT.json
assembly request validate --from REQUEST.json
assembly request receive --from REQUEST.json --sha256 EXACT_SHA
assembly request receive --from REQUEST.json --sha256 EXACT_SHA --apply
assembly request receipt make-REQUEST_KEY
assembly request context
```

`--from -` reads JSON from stdin. Every command returns a `make-request-result/v1`
envelope with `ok` and either `result` or a structured `error`. Store the preview's
`result` object as REQUEST.json; it contains request, sha256 and effect. The receive
preview additionally shows native fields and steps. Only explicit --apply creates
native records or submits preparation work. Preview/validate need no live store.

Input: mode (`question` or `prepare`), requested region, lens, original text and
optional title/request_id. The current regional request catalogue retains the four
Operator desks. A requested region does not adopt geography or establish readiness.
The existing operator-make-request/v1 transport and its exact hashes are retained;
no request files or originals are rewritten during migration.

## Linked follow-up drafts

Optionally supply both `source_question` (native Q ID) and `source_revision`
(nonnegative integer, with zero meaning the original native revision). MAKE stores
`source_question` on the new question and retains the reviewed revision in the
request receipt. The source's wording, review and status remain unchanged; this
is not supersession. Existing inputs without these fields retain their exact hashes.

Native receive previews check the source revision. Applying a new request checks
it again under MAKE's transaction lock. If the source changed, refresh it and
preview a new request. An already recorded receipt remains recoverable after later
source revisions; it does not create another child. The request catalogue remains
regional-news scoped: unknown source geography requires an explicit region choice.

## Ownership and state

- `question` creates an unreviewed capture-only draft; no handoff or execution.
- `prepare` creates an unreviewed readiness-complete question and uses MAKE's
  handoff writer for a zero-network preparation task. Mach creates the actual run
  and stops at its own before-run gate. This is not frozen Dispatch execution.
- Preparation cannot accept questions/bundles, finalize Dispatches, run research,
  Join, promote production records or publish.
- Applying requires the existing enrolled writer configuration, an existing external
  native record root and the actual configured writer host. Operator does not supply
  or grant that authority. Mac remains a sender, not a native writer.
- Native receipts live at ROOT/request-receipts/KEY.json. They retain original
  request/hash, native question ID, occurrence time and any Mach submission receipt.
- The shared Inbox receipt is a projection of this native result. Current execution
  status still comes from Mach; its submission snapshot is historical.

## Recovery

MAKE serializes receipt and question operations with its existing transaction lock.
An identical key/content recovers the same native receipt. Changed content under an
existing key refuses before a second question can be created. If a crash left a
question but no receipt, its native request marker permits recovery. A retained
receipt remains readable after later question revisions.

A preparation submission first retains a host-local pending marker. Timeout or an
unreadable response blocks another submission until the actual Mach outcome is
reconciled. There is no inferred approval or automatic remote retry.

For a pre-migration Operator receipt, `receive --legacy-receipt FILE --apply`
checks the native question and, when present, the actual Mach identity, source and
working folder before adoption. It never submits an old run again. The old pending
marker location is retained. No compatibility daemon or second request engine is
introduced.

## Current limits

The requested-region catalogue and preparation procedure remain the existing
regional-news scope. Richer work types, cancellation/leases, automatic consumers,
authenticated browser reviews and full production/publishing controls are separate
work. Request hash confirmation binds intent; a universal versioned operation-plan
contract across all MAKE commands remains later work.

## Source and verification

`assembly/question_requests.py` implements the contract; `assembly/cli.py` exposes
it. `tests/test_question_requests.py` covers read-only preview, exact content,
concurrent/replayed receipt recovery, later native revisions, writer refusal,
prepared handoff, uncertain submission and old Mach receipt adoption. Operator's
adapter tests verify delegation and its existing HTTP boundaries.

See ownership map (`source reference: operator-interaction-map.md`). Tracking: LEGACY-389 / LEGACY-388 / LEGACY-367.
