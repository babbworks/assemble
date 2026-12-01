> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# MAKE Bay package history and telemetry proposal

Status: local implementation with synthetic lifecycle coverage, 2026-11-21.
The package revision chain, candidate-decision digest, per-item history and
Bay-event timing paths are implemented and exercised by MAKE's scratch suite.
No production Bay or live Operations/Stream feed was used. Operations-attempt
correlation and the authority for local Bay elapsed-time records remain open.
No Operator UI changes are included.

## Existing source of truth

MAKE's per-Bay append-only `make-bay-event/v1` journal is the operational
history. `assembly bay-log state` rebuilds its membership and telemetry
projection. Narrative reports and issue-package files are derived outputs;
they must not become an alternate event source.

The current event vocabulary already covers:

- Bay opening and purpose/scope (`bay.opened`);
- exact Join membership and observed native review (`join.attached`,
  `join.review-observed`);
- proposal-only revision and full Dispatch rerun lineage (`proposal.adjusted`,
  `rerun.linked`);
- immutable package snapshot creation (`issue-package.generated`);
- package-local include/exclude/defer choices (`issue-item.decided`);
- downstream delivery receipts, failures and retries (`handoff.recorded`,
  `operation.failed`, `operation.retried`, `operation.completed` with elapsed
  time for eligible apply paths);
- closing a Bay (`bay.closed`).

The journal has stable IDs and idempotency keys, actor/time attribution, exact
record refs, hash chaining and compact per-event data. Actor strings are
attribution, not authentication. Join owns Join review; this proposal does not
move that authority.

## Current implementation and remaining gaps

1. **Issue-item adjustments are implemented and synthetically covered.**
   `issue-item.adjusted` appends a hash-bound reference to an immutable display
   artifact. Only headline, note and details may change. Regenerated packages
   index the artifact and rebuild draft outputs. Changes never rewrite a Join
   or event row. See MAKE commit `a45e7e6` and the issue-item review contract.
2. **Per-item history and package lineage are implemented and synthetically
   covered.** Each
   issue snapshot carries ordered decision/adjustment event references. New
   revisions pin the previous package path and index hash, source Bay head, and
   a deterministic digest over sorted candidate, decision, adjustment and
   history references. Event append checks revision continuity and predecessor
   identity. Saved-plan replay verifies the prior event and every output file
   before returning without rebuilding. Multiple accepted Joins, duplicate
   candidates and separate included stories have synthetic integration
   coverage.
3. **Local elapsed-time evidence exists, but does not yet link to Operations.**
   Ordinary Bay event applies append `operation.completed`; package generation,
   item decisions and adjustments record their own completion measurement.
   These same-process monotonic values measure operation handling, not useful
   effort or a full provider interval. Bay closure has no subsequent event and
   therefore remains untimed. The measurement's authority remains unresolved:
   Bay currently retains local timing while the intended Operations contract
   also represents task attempts and outcomes. See Q-BAY-01.
4. **Cross-Join candidate composition is synthetically covered.** Active
   accepted Join members remain separate sources; same-event candidates can be
   grouped only under the existing content-hash match rule. Conflicting
   variants remain individually reviewable.

## Proposed operation timing and package lineage

Keep the existing journal as the source of Bay domain events. Current MAKE code
also stores bounded elapsed-time measurements in that journal, but this is not
yet linked to a WORK Operations attempt. Q-BAY-01 asks whether those local
measurements should remain as a Bay-specific diagnostic or whether Operations
should own the only attempt duration/outcome, with Bay events carrying an exact
attempt reference. Stream observations may add process-level timing; they are
not a substitute for an Operations attempt or proof of useful work.

- `issue-item.adjusted`: package-local item key, exact source item hash,
  immutable adjusted-artifact hash, exact changed-field paths, prior
  adjustment-event hash when revising, actor/time, and a short reason or
  separately hashed commentary reference.
- Once Q-BAY-01 and the shared attempt binding are settled, link each
  Bay-changing command attempt to a stable Operations attempt ID and exact
  input/member/package hashes. Keep process start/end, Bay apply duration and
  Operations receipt times distinct. A process interruption leaves an
  unmatched start visible and must not synthesize success.
- `issue-package.generated` now carries revision, predecessor path/hash,
  source event head and candidate-decision digest. The linked Operations
  attempt ID is still missing; add it when the shared attempt handoff contract
  is established. Keep exact package output hash and member snapshot hash.

Do not store query text, prompts, agent reasoning, full source content, or
unbounded error strings in the Bay journal. Keep detailed commentary in
separately hashed artifacts and place only a reference and compact reason code
in the event.

## Rebuildable projections and standard narratives

Build these from the event journal plus immutable package snapshots:

- **Bay activity summary:** members by native Join state; accepted, pending,
  rejected, returned and superseded counts; Dispatch and rerun links; operation
  attempts/outcomes and elapsed durations; failure/retry counts; last event
  time and journal head hash.
- **Issue package review ledger:** candidate key/hash, all decision event IDs
  and hashes in order, current decision, stale/superseded state, adjustment
  artifact refs, and originating accepted Join(s).
- **Package build receipt:** prior/current package hashes, Bay head, member
  snapshot hash, output artifact index, narrative artifact refs, and build
  outcome. Newsletter, web and email files remain drafts.

These are common narrative types with MAKE-specific extensions. The journal is
the durable telemetry; projections and narratives are reproducible views.
Generated output must say which Bay head and package snapshot it summarizes.

## Boundaries and sequencing

1. Keep one Bay for one confirmed subject/purpose; accepted and pending Joins
   coexist with their native review states.
2. Adjustment, rerun, per-item history, package revision lineage and
   candidate-state digest have synthetic test coverage. Operator UI remains
   parked.
3. Resolve Q-BAY-01 and implement exact Operations attempt correlation across
   MAKE Bay operations and Stream observations. Preserve unmatched starts and
   add attempt/package lineage to result events.
4. Continue scratch qualification on any changed event/receipt contract before
   using a production Bay. Publication remains a separate owner decision under
   Q-CL-02.

Native fact truth, Join approval, issue inclusion, and publication remain
separate decisions. A telemetry event can report that an action occurred; it
cannot infer that the resulting work is useful, correct, or released.
