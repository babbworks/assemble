> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# High-volume question review queue proposal

**Status:** system design proposal; no queue service, bank write adapter, or
Operator UI change is authorized by this document.

## Existing contract to preserve

MAKE already has immutable linked question proposals, compact adjustment
context, and account-bound `review preview` / `review apply` operations. A
single decision binds the native question ID and revision, exact content hash,
decision, note, authenticated local reviewer, idempotency key, and receipt.
Native decisions are `accept`, `rework`, and `reject`. Keep those native
question records and decisions authoritative. Tasktivity can track review work
and provenance but cannot accept wording.

## Proposed queue read model

The queue is a derived index over owner-bank proposals, not a second store for
question wording or approval state. Return a compact row containing:

- owner `bank_id` and current bank revision;
- proposal ID, source question ID/revision/hash, and candidate revision/hash;
- refinement-guidance version and question-context chain head hash;
- originating WORK task, MAKE Dispatch, run, and attempt IDs when available;
- derived review state, created time, and last activity time.

Do not include full question text, prompt transcripts, or long commentary in
queue pages. `show <proposal-id>` retrieves the exact source and candidate
records, a field-level diff, and bounded relevant adjustment-context entries.
Missing lineage is reported as incomplete; routing tags do not establish bank
ownership.

Queue filters should include bank, derived state, age range, refinement source,
and exact source question. Group by owner bank and state. Each page uses a
stable cursor tied to the filter set and a queue snapshot, so new proposals do
not move items between pages. The response reports the snapshot time/hash and
omission count. Cursor expiry or changed source data requires a fresh snapshot,
not silent continuation.

## Decision path

1. `queue` lists compact rows and returns a stable snapshot cursor.
2. `show` presents one exact source/candidate comparison.
3. `review preview` prepares one native decision against the current candidate
   hash and source revision.
4. The owner inspects the preview, then `review apply` checks the authenticated
   session, current hash/revision, and idempotency key and returns the native
   receipt.

The first queue implementation should expose those single-item controls. For
high-volume batching, add an explicit two-phase batch contract: a batch contains
one bank, one decision, a bounded explicit list of proposal IDs, and the exact
source/candidate hashes shown in preview. Applying produces a receipt per item
and a batch summary. Each item is idempotent; a stale or conflicting item is
reported and skipped while unrelated valid items can complete. Never apply to
new rows that arrived after preview. Do not support “all matching” writes.

Batch `accept`, `rework`, or `reject` must be an explicit owner action. A
deferral/snooze is queue scheduling metadata, not a native question decision;
it should not be added until its owning service and retention behavior are
defined. Per-item edits still require a new linked candidate and fresh review.

## Operational limits and evidence

- Start with page size up to 50; allow smaller pages. Tune only from measured
  operator and service load.
- Queue pages contain hashes and metadata so thousands of proposals can be
  triaged without loading thousands of question bodies into an agent context.
- Every preview/apply includes the bank ID, proposal ID, expected hashes,
  reviewer identity, request key, and a stable receipt reference.
- A report can show pending count, age bands, stale/conflicting count, and
  decision totals by bank and guidance version. Reports are derived and cannot
  change proposal or question state.
- No background acceptance, inferred approval, or automatic bulk action.

## Decisions still needed

Before freezing the queue schema, resolve Q-AB-01 and Q-AB-03: canonical bank
ownership and cross-scope reuse, plus which refinement guidance is global or
bank-specific. For Q-AB-02, the recommended first release is read-only grouped
queue plus single-item decisions; the proposed next increment is explicit,
same-bank/same-decision batches of up to 50 with per-item receipts and conflicts
reported. Confirm whether that bounded batch behavior is desirable, or whether
the first release should remain single-item only. Operator UI remains parked.
