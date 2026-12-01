> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Bay lifecycle event log

Status: local first slice, unqualified. Related tracking: LEGACY-357. The log is a
separate system record; narrative artifacts are derived summaries and never
its telemetry source. This slice captures owner-directed shared-Bay membership
and review observation; timed opening and merge-to-store behavior in the older
ticket scope are not implemented here.
New regional issue Bays use the scope and grouping procedure in
[`bay-grouping-guidance.md`](bay-grouping-guidance.md).

## Storage and meaning

`assembly bay-log` stores a per-Bay append-only JSONL journal at
`<MAKE_DATA_ROOT>/bay-events/<B-ID>/events.jsonl`. It requires an existing
native `B` record. Each event has a stable event ID and idempotency key,
sequence, event type, actor attribution, timestamps, exact source record
references, compact structured data, previous-event hash and event hash.
Appending locks the Bay journal, checks the current chain head and refuses a
stale plan. Retrying the same key and content returns the original event;
reusing a key for different content is refused.

Actor strings are attribution, not authentication. Join records remain
authoritative for Join review decisions. A `join.review-observed` event records
the exact native proposal/review hashes and status so the Bay projection can
show pending, accepted, rejected and returned-for-revision members without
granting or changing those decisions.

## Events

- `bay.opened` begins the journal with a purpose key and non-empty scope.
- `join.attached` adds one exact Join/proposal revision with Dispatch and digest
  lineage plus the currently observed native review state.
- `join.review-observed` records a later native decision/status observation.
- `proposal.adjusted` records proposal-only edits and exact changed items or
  elements, links the old and new native Join attempts, and marks the earlier
  member superseded in the Bay projection. The old native Join and its history
  remain unchanged. The new Join starts as pending. A full rerun uses
  `rerun.linked` and retains both Dispatch attempts. `rerun-plan` derives this
  event from an already attached Join and two currently verified Dispatches;
  it refuses a stale prior Dispatch hash or a same-attempt link. The rerun is
  only a lineage event: preparing or executing the replacement Dispatch still
  uses the native Dispatch workflow, and its resulting Join is attached as a
  separate member when it exists.
- `issue-package.generated` pins the package and member snapshot hashes. New
  events also record the monotonic package revision, prior package path and
  artifact-index hash (both null for revision one), the Bay event-log head used
  for the build, and a digest of the sorted candidate-to-decision/adjustment
  map. Older events without these optional lineage fields remain readable.
- `issue-item.decided` binds `include`, `exclude` or `defer` to an eligible
  candidate key/hash, latest package revision and active accepted source Joins.
  A changed decision names the prior event hash. Decisions do not change native
  Join review, factual status or publication state.
- `issue-item.adjusted` appends a package-local editorial overlay for the exact
  source item hash. Only `display.headline`, `display.note` and
  `display.details` are editable. The immutable adjustment artifact is stored
  under the artifact root and copied into the next package snapshot/index.
  Revisions name the previous adjustment event. Rebuild before making a
  decision against the adjusted artifact; changed source content makes the
  prior adjustment stale.
- `handoff.recorded` pins a downstream destination and receipt.
- `operation.failed` records a compact failure code and retryability; raw error
  text is not copied into high-volume events.
- `operation.retried` links a later attempt to the exact failed event hash.
- `operation.completed` records a completed operation's request key, start wall
  time, monotonic elapsed seconds, success or replay outcome, and exact result
  event hash. `issue-package.apply` and `issue-item-adjustment.apply` are
  instrumented; this does not yet mean every Bay mutation has measured
  execution time. `recorded_at`
  remains the journal append time. Wall times are for ordering and display;
  duration comes only from one process's monotonic clock.
- `bay.closed` pins the final member snapshot and closes the journal. No later
  events are accepted; begin a new Bay for a new cycle.

Event data is limited to 16 KiB. Longer agent/operator commentary belongs in a
separately hashed artifact referenced by the event. `assembly bay-log state`
rebuilds membership, review-state counts and durations, complete per-item
decision/adjustment event histories, adjustment/rerun/package counts, operation
durations, failure/retry counts and downstream handoff counts
from the journal; it shows the last 20 events by default. Review-state durations
use event `recorded_at` wall-clock
boundaries, are not active-work time, and stop accumulating at the close event.
They are a rebuildable operational projection, not SLA evidence without a
declared clock-quality and service-level policy. This projection is disposable
and can be rebuilt.

## Commands

```sh
assembly --root "$MAKE_DATA_ROOT" bay-log state BAY_ID
assembly --root "$MAKE_DATA_ROOT" bay-log state BAY_ID --all-events
assembly --root "$MAKE_DATA_ROOT" bay-log plan BAY_ID \
  --event-type bay.opened --idempotency-key bay-open-BAY_ID \
  --actor owner --data @OPEN.json --source-refs @SOURCES.json
assembly --root "$MAKE_DATA_ROOT" bay-log apply OPEN_PLAN.json --plan-sha256 OPEN_PLAN_HASH
assembly --root "$MAKE_DATA_ROOT" bay-log attach-plan BAY_ID JOIN_ID --actor owner > PLAN.json
assembly --root "$MAKE_DATA_ROOT" bay-log review-plan BAY_ID JOIN_ID --actor owner
assembly --root "$MAKE_DATA_ROOT" bay-log rerun-plan BAY_ID JOIN_ID NEW_DP_ID --actor owner
assembly --root "$MAKE_DATA_ROOT" bay-log adjustment-plan BAY_ID OLD_JN_ID NEW_JN_ID --actor owner
assembly --root "$MAKE_DATA_ROOT" bay-log issue-package-plan BAY_ID \
  --artifact-root "$MAKE_ARTIFACT_ROOT" --out "$MAKE_ARTIFACT_ROOT/issues/ISSUE-KEY" \
  --region REGION --issue "ISSUE TITLE" --start YYYY-MM-DD --end YYYY-MM-DD --actor owner
assembly --root "$MAKE_DATA_ROOT" bay-log issue-package-apply ISSUE_PLAN.json --plan-sha256 HASH_FROM_PLAN
assembly --root "$MAKE_DATA_ROOT" bay-log issue-item-plan BAY_ID issues/ISSUE-KEY II-ITEMKEY \
  --artifact-root "$MAKE_ARTIFACT_ROOT" --decision include --actor owner --reason "Optional short note"
assembly --root "$MAKE_DATA_ROOT" bay-log issue-item-apply ITEM_PLAN.json --plan-sha256 HASH_FROM_PLAN
assembly --root "$MAKE_DATA_ROOT" bay-log issue-item-adjustment-plan BAY_ID issues/ISSUE-KEY II-ITEMKEY \
  --artifact-root "$MAKE_ARTIFACT_ROOT" --changes @DISPLAY-CHANGES.json --actor owner
assembly --root "$MAKE_DATA_ROOT" bay-log issue-item-adjustment-apply PLAN.json --plan-sha256 PLAN_HASH
assembly --root "$MAKE_DATA_ROOT" stage bay JOIN_ID --shared-bay BAY_ID --actor owner
assembly --root "$MAKE_DATA_ROOT" stage bay JOIN_ID --shared-bay BAY_ID --actor owner \
  --apply --membership-plan PLAN.json --membership-plan-sha256 HASH_FROM_PLAN
```

`DISPLAY-CHANGES.json` is a JSON object containing only the fields to change;
for example: `{"headline":"Edited public heading","note":"Short editorial note"}`.
To replace details, supply a bounded string array. Every adjustment preview is
hash-bound, and its apply command also records an `operation.completed` event
with monotonic elapsed time.

`plan` is read-only. Save its JSON output as `PLAN.json`, review the exact
payload and hash, then call `apply`. `OPEN.json` and `SOURCES.json` are caller
prepared JSON files; source refs must include exact record kind, native ID,
SHA-256 and relationship. `bay.opened` must be the first event. Example event
data is deliberately omitted here so no sample Bay or Join identities are
mistaken for native records.

First save and apply the opening plan using `bay-log apply`. `attach-plan` verifies the
native Join, digest and Dispatch, then derives an initial membership event with
profile hashes and proposal lineage. `review-plan` derives an observation only
when a native Join decision exists and still binds to the current proposal.
For a new accepted Join, save the `attach-plan` output. If a pending member is
later accepted, save the `review-plan` output instead. Preview
`stage bay --shared-bay`, then repeat with `--apply`, the saved plan file and
its exact hash; the stage command applies that membership/review event and
then stages the isolated Join artifact. For a pending Join, apply its
`attach-plan` directly with `bay-log apply`; no release or artifact staging
occurs. These operations do not modify Join records. The shared membership
append is hash-checked and idempotent; staging without `--shared-bay` keeps its
prior behavior. This logs common-Bay membership but does not yet combine
per-Join folders. Run `issue-package-plan` separately to produce the bounded
Bay snapshot package and its derived narrative/index.

For a proposal-only adjustment, copy the exact source proposal, edit only row
values inside its declared `writes` and recompute each affected output hash,
then register it as a distinct Join
attempt with the existing `pipeline propose-join` action. Save and review
`adjustment-plan` before applying it. The planner verifies the two Join records
share the accepted digest, Dispatch and request; it derives exact changed-field
paths from their proposal bytes. Applying the event supersedes the source
member in the Bay projection and adds the new Join as pending. It does not
accept, stage or release either proposal. Review and stage the new Join through
the normal native flow; a full re-execution uses `rerun-plan` instead.

`issue-package-plan` snapshots every Bay member, active or superseded, with its
current native review state, proposal hash, Dispatch/digest lineage and any
verified isolated stage receipt. It writes no data. Save the printed plan and
review the snapshot hash, then apply with its plan hash. The output contains
`issue-package.json`, a `regional-news.issue-package-brief`, and
`artifact-index.json`. The package references exact proposal/stage artifacts
within the configured artifact root; it does not duplicate databases or
rewrite native records. `issue-package.generated` is appended only after the
immutable folder is present and verified. Reapplying an identical saved plan
first checks the prior event and every planned output file by exact hash and
byte count, then returns that event without rebuilding against the now-advanced
Bay head. Changed Bay membership or source hashes requires a new plan and a new
output folder. Each new revision verifies the prior package index against its
event, links its relative path and hash, and records the source event head and
candidate decision digest. A package-generation event is idempotent for its
exact snapshot and output path; use a new folder for another package revision.
The output path must be inside the artifact root and cannot traverse a symlink.
The snapshot is bounded at 5000 members. Its telemetry section and
brief summarize stable counts and measured operation durations from the
append-only journal, bound to the event head. Clock-dependent open-state dwell
durations are omitted so a saved package plan stays reproducible; the state
command continues to expose them as an as-of projection.

The package contains eligible candidates and withheld rows. `issue-item-plan`
reads the latest generated package, verifies its index and every indexed
artifact, then derives an append-only decision plan. Apply it with
`bay-log issue-item-apply`; this records monotonic apply duration and links the
completion event to the exact decision event and plan hash. Regenerate the
package into a new folder to refresh the issue snapshot and draft outputs after
decisions; only uniquely
included candidates contribute to drafts when same-event duplicates exist.
Item choices and editorial display edits never imply fact acceptance, Join
acceptance or publication. After an adjustment, generate a new package before
reviewing the adjusted item hash.

Applying ordinary Bay event plans appends an `operation.completed` event with
the exact result-event hash and monotonic time spent in plan validation and
append. The completion append replans up to three times if another writer
advances the journal. If all retries contend, the original event remains
successful and the command result marks `operation_timing_recorded: false`
with the bounded reason `journal_changed_after_three_replans`. Issue-package
generation, issue-item decisions and editorial
adjustments use their artifact-aware apply paths and record their full apply
duration there. `bay.closed` has no following completion event because a closed
Bay is immutable. These durations describe command/apply work, not the human
time spent considering a decision.

`assembly stage bay` still creates one isolated folder per Join. The optional
shared-Bay event links those members and telemetry without merging their native
records. The issue package is a separate immutable snapshot that references the
per-Join folders and receipts; it does not consolidate their native stores.
Existing Bay staging receipts remain unchanged.
