> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# MAKE narrative artifact contract — owner review draft

Status: system-level draft; packaging, type extensions, lifecycle wording and
first vertical slice follow owner direction dated 2026-11-20. The first exporter
slice is implemented locally but not qualified.

## Purpose

MAKE processing should emit readable, uniquely identifiable narrative files at
each meaningful handoff. The narrative layer should make reports, summaries,
digests and issue briefs predictable to discover and read. It must coexist with
the unrestricted set of domain outputs (research evidence, images, CAD, tables,
HTML, archives and other files), and it must not replace native MAKE records or
their review authority.

## Proposed package shape

Each process result contains one JSON index and zero or more Markdown narratives:

```text
<result>/
  artifact-index.json  # contract: make-artifact-index/v2
  narratives/
    <artifact-key>.md
  outputs/
    ... any declared file types ...
```

The index is the discovery and integrity envelope. It carries each narrative's
identity and lineage, while Markdown files remain easy to open directly. Domain
outputs remain in their natural formats and may be referenced by any narrative.
Metadata describes location, media type, size, hash, role and relationships; it
does not certify factual correctness.

## Proposed common metadata

Every narrative entry in `artifact-index.json` uses
`make-narrative-artifact/v1` and includes:

- `artifact_key`: unique within the result package; never overwritten in place.
- `artifact_type`: a stable common type or a namespaced domain extension.
- `title`, `purpose`, `audience`, and `body` (relative path, `text/markdown`,
  SHA-256 and byte count).
- `stage`: the MAKE lifecycle element that produced it.
- `producer`: service/agent name and version; actor identity is attributed as
  supplied and does not itself prove authorization.
- `created_at` and a `status` limited to artifact lifecycle (`draft`, `final`,
  `superseded`); review decisions stay in their owning native records. `final`
  means the narrative bytes are complete for this process stage; it does not
  mean the linked facts or proposed changes were approved.
- `lineage`: exact native record references, each with record kind, ID,
  revision or manifest hash, relation to this narrative, and optional source
  artifact hash.
- `limitations`: explicit caveats that readers should see with the narrative.
- `related_artifacts`: zero or more typed files with relative path, media type,
  role, SHA-256, byte count and relation (evidence, data, image, model, source,
  execution log, or another declared extension). For returned-file references,
  MAKE preserves an explicit source `relation`; absent one, it records `evidence`.

The package index lists every narrative and every related output, including
files with media types not known to MAKE. It records missing, changed or
unavailable references as issues rather than silently omitting them. Exact
hashes and native refs make a result reproducible and let file viewers inspect
content without interpreting arbitrary paths.

## Candidate common narrative types and MAKE mapping

| Candidate type | MAKE element | Main content |
|---|---|---|
| `request-brief` | Bundle Request / question set | Submitted intent and actor, with selection and authorization left to later native stages. |
| `preparation-summary` | Preparation Bundle | Composition, native question-review state, pinned references, blockers and the snapshot's Dispatch-readiness projection. |
| `dispatch-brief` | Frozen Dispatch | Hash-bound scope, window, period, budgets, selected questions, work packages and recipe pin. Mutable assignment and Mach gate state remain in their native views. |
| `execution-report` | Worker run / sealed harness report | Actions, checkpoints, coverage, usage basis, returned artifacts and execution limitations. |
| `return-summary` | Arrival receipt | Files received, validation, counts, missing items, provenance and receipt lineage. |
| `digest-summary` | Digest / review | Candidate and coverage summary, limitations, decision state and exact review reference. |
| `join-proposal-summary` | Join proposal and review | Proposed change counts, exact proposal hash, native review outcome and authorization boundary. |
| `question-bank-report` | Question bank and hygiene | Opt-in export of duplicate candidates, routing coverage and cadence findings. Age, review distribution, ownership and staleness findings remain future report fields. |
| `regional-news.issue-package-brief` | Regional-news common Bay / issue package | Included accepted and pending Joins, per-item decisions, excluded items, rerun/rework links and editorial outputs. |
| `publication-summary` | Publish target | Declared outputs, destination, version/hash, publication state and any external delivery receipt. |

These are shared starting names, not a closed output set. Use shared types where
the purpose is the same across domains; add namespaced extensions where it is
not. For example `execution-report` is common, while
`regional-news.issue-package-brief` and
`industrial-atlas.parcel-assessment` are extensions. All use the same identity,
lineage, status and file-index envelope.

A MAKE stage may emit more than one narrative when audiences or decisions
differ; it should not force all readers through one long report.

## Authority and identity rules

- Narrative text is a derived, human-readable view. The linked native record or
  declared source remains authoritative for status and approval.
- A native review decision is referenced by its ID/revision/hash; it is never
  restated as a narrative's own approval flag.
- A narrative's package-local key is distinct from MAKE's question, Dispatch,
  digest, Join, Bay or publication IDs. It does not allocate those IDs.
- Body and output hashes bind exact bytes. Corrections produce a superseding
  artifact entry, preserving the earlier version and reason/lineage.
- A reusable template may define headings and ordering, but the narrative keeps
  stage-specific information and names missing context instead of inventing it.
- Every narrative is a text artifact. The index can also describe arbitrary
  non-text outputs without requiring a universal taxonomy for their contents.

## Bay records, logs and telemetry

A narrative is not a Bay event log. Current MAKE staging creates a separate
isolated folder and `join-receipt.json` for each accepted Join; the generic
`kinds/bay.json` shape is not used to create a shared issue Bay. It records the
staged Join's hashes and outputs, but not the later lifecycle of several Joins
inside one common Bay.

The common Bay has its own compact append-only event record and a rebuildable
state projection in `assembly/bay_events.py`. Local slices record opening,
shared membership, native review observations, proposal revisions, verified
rerun links, issue packages, and per-item decisions and editorial adjustments.
An issue package references each member's separate Join stage receipt; it does
not merge the per-Join folders. The event families are:

- Bay opened/closed with purpose, scope, grouping key and lifecycle actor.
- Join attached with exact `JN` ID, proposal SHA, `DP`/`DG` lineage and observed
  native review state (pending, accepted, rejected or returned for revision).
- Native review state observed again, always linked to the source Join revision
  and decision hash; Bay membership does not create or override acceptance.
- Proposal-only adjustment proposed/applied with selected item/element IDs,
  before/after hashes, actor or agent, compact reason reference and resulting
  Join proposal revision.
- Full rerun requested/linked, preserving the prior `DP` attempt and linking the
  new Dispatch and later Join back to the same Bay purpose.
- Issue package generated with exact member snapshots, item eligibility,
  decision/adjustment history and artifact-index hash; downstream publication
  or delivery receipts linked separately.
- Item decision or editorial adjustment bound to the exact package/item hash;
  decisions are `include`, `exclude` or `defer`, while display adjustments
  create a new immutable artifact and require package regeneration.
- Operation completion, failure or retry linked to the exact source event or
  failed event. Completion timing uses monotonic duration and does not encode
  human review time.

Events carry sequence, stable event ID/idempotency key, event type,
occurred/recorded timestamps, actor attribution, source record references and a
previous-event/hash-chain binding. Keep event payloads compact; longer AI or
operator commentary can be a separately hashed artifact. Derive counts, status
durations, adjustment/rerun rates, failed retries and output volume from this
log rather than using narrative text as the telemetry source. Package generation,
item decisions, editorial adjustments, and ordinary Bay event-plan applies now
record successful-operation timing. Bay closure has no later completion event
because the Bay is immutable. The local contract is described in
`docs/bay-event-log.md`. Synthetic qualification covers representative
ordinary and package operations plus timing-receipt contention; broader live
concurrency, crash recovery and field performance remain outside that evidence.

## First implementation boundary

The first end-to-end path is execution report → return summary → digest summary.
The initial exporter indexes existing bytes and creates concise narratives
without changing the frozen Dispatch, harness report, arrival receipt, digest,
Join or Bay contracts. Adopt the common envelope stage by stage. Do not rewrite
historical artifacts in place.

The existing bindings for this path are:

| Narrative | Existing source of truth | Preserve in lineage |
|---|---|---|
| `execution-report` | Sealed `regional-harness/v1` `report.json`; the verifier rebuilds it from the journal and checks every referenced file. | Frozen `DP` ID and manifest SHA, run/report SHA, report event head, each referenced artifact hash, declared usage basis and limitations. |
| `return-summary` | News Researcher arrival `result.json`, plus its `files[]`; the arrival includes the copied Dispatch, optional execution report and mapping/temporal artifacts. | `DP` ID/SHA, result SHA, every file path/hash/role, receipt status, counts, coverage and limitations. Keep `mapping.json` explicitly proposed, not approved. |
| `digest-summary` | Native `DG` control record and its exact manifest/result binding; decision and reviewer note remain in the native digest review event. | `DG` ID/revision, `DP` ID/SHA, digest input SHA, result/manifest SHA, decision reference/hash when present, and current review state as observed. |

Narrative generation reads these sources and emits separate files. It must not
replace `report.json`, `result.json`, the native `DG` record, or the owner’s
review. Missing source references or mismatched hashes block generation or
appear as explicit issues; the summary cannot smooth over them.

Confirmed owner direction (2026-11-20): use one package-level JSON index
(`make-artifact-index/v2`) with
Markdown narratives; shared narrative types may be extended with namespaced
domain types; completed narrative status is `final`, separate from native
review/approval; first slice is execution report → return summary → digest
summary. Bay event and issue-package contracts are now specified in
`docs/bay-event-log.md`; their local implementation remains unqualified.
