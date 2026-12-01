> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Initial MAKE and WORK task intake

Status: active preparation and implementation; no publication or remote action authorized.
Source: owner direction, 2026-11-19.
Tracking authority: WORK-owned files. Linear may be connected later, but is not required to create, inspect, update, or complete these tasks.

## Tasks

### `work-task-module`

Create a small, separately maintainable task-tracking module in WORK for operator/agent commitments, choices, custom actions, and work history. WORK-owned files must be sufficient to operate without Linear or Workwarrior, and include human-readable narratives plus linked IDs for inflection points, saves, checkpoints, and commits. Keep a future Linear adapter optional and plan for broader Linear-like correspondence over time. Evaluate optional Workwarrior integration by capability: TaskWarrior task views and/or Operations assignments, attempts, and activity may be connected when installed, but neither is required or silently authoritative. Include reliable file export/checkpoint paths for project-package resilience, and define field ownership before building synchronization.

Confirmed design decisions (2026-11-19): call the task service **Tasktivity**;
Tasktivity and Operations are separate WORK-owned services with separate
contracts and stores. Tasktivity owns accepted task state and provenance;
Operations owns assignments, attempts and recommendations. Start with task
records only, a SQLite store plus portable JSON export, and the status/outcome/
disposition values in `../docs/tasktivity-operations-contract.md`. Operations
may create Tasktivity tasks through idempotent requests and submit
revision-bound suggestions; human acceptance remains a Tasktivity decision.
Workwarrior stays an optional adapter target. The initial local Tasktivity code
is under `services/tasktivity/`; it is not yet qualified or installed.

The Workwarrior Operations package was the starting implementation; its
history-preserving ownership transfer to WORK is complete on local branches.
The WORK adoption path is in `../docs/operations-service-adoption.md` and the
receipt is in `../docs/operations-transfer-receipt.md`. Scope, store, IDs,
receipts and protocol strings are preserved. WORK now owns `TASK-OPS-002` and
the exact code-only package; Autos routes Operations to that package. Scratch
qualification passed; nothing has been installed.

### `operations-service-boundary`

Make Operations an independently versioned and installable WORK service, with
its own store and stable service contract. Preserve the existing Workwarrior
Operations implementation's IDs, scoped SQLite state, event receipts,
plan/apply checks and retry behavior. Add the agreed `partial`, `no_change` and
`returned` outcomes, Tasktivity task references and revision-bound agent
disposition suggestions. Split MAKE event delivery from the optional
Operations-to-Workwarrior adapter; `ww operations` must not remain the only
way to invoke the service. Tasktivity now exposes explicit idempotent handoff
operations for agent task creation and attempt-bound disposition suggestions.
Operations now stores task-create requests and delivery receipts in its own
outbox; `bin/tasktivity-operations-sync` explicitly sweeps that queue, links
created tasks back to assignments and retries by stable receipts. MAKE event
delivery and optional Workwarrior projection now have separate local sync paths
in MAKE. Operations history, tests and contract now live in WORK; Workwarrior
retains a compatibility forwarder and optional projection boundary. Scratch
qualification passed. Live enrollment and real-store migration remain
unqualified. Do not add a background schedule until its operating policy is
set.

### `make-dispatch-review`

Design a reliable full-lifecycle review home for MAKE Dispatches. Each lifecycle part needs its own room, with the Dispatch and lineage connecting them. Reviewers should be able to inspect the exact questions, scope, constraints, support, expected outputs, execution handoffs, returns, decisions, and downstream work without reconstructing status from scattered files. Map the experience to MAKE's native records and Operator surfaces; preserve existing review and execution authorities.

### `make-bay-aggregation`

Confirmed direction: one common Bay may contain multiple Join proposals/contents from processed Dispatches when their subject or purpose matches (for example, a week's regional scans for one regional news issue). Mark accepted Joins distinctly from pending ones. A pending Join can be rejected, revised from existing evidence, or sent back through a new Dispatch attempt for additional/changed evidence. Join rooms must expose both rework routes. Proposal-only revision may deselect items or elements or edit elements; an operator may do this manually, or an agent/script may prepare or apply a bounded adjustment. Record the exact item-level changes and decisions in the Bay/issue package, with human review of the resulting proposal kept distinct from agent preparation. Preserve all prior attempts and hashes; Bay membership is not Join acceptance or production promotion.

System-record requirement: maintain compact append-only Bay lifecycle events and
a rebuildable state/telemetry projection for Bay membership, observations of
native Join review state, proposal adjustments, rerun links, issue-package
generation and downstream receipts. Every event references exact native IDs,
revisions and hashes; narrative briefs are derived views and never the telemetry
source. Keep verbose agent/operator commentary separately hash-bound so routine
events remain inexpensive at scale. MAKE now has local, unqualified foundations
for shared membership, proposal adjustments, verified rerun links, an
issue-package snapshot and per-item decision planning. Broader handoffs and
package qualification remain open.

MAKE locally implements eligible per-item candidate extraction, hash-bound
`include`, `exclude`, and `defer` decisions, and regenerated
newsletter/web/email drafts. The owner-approved code remains unqualified.
`bay-grouping-guidance.md` (`source reference: ../../make/docs/bay-grouping-guidance.md`) defines
one owner-confirmed purpose per issue Bay and a versioned regional scope that
checks attached Dispatch region/window. Issue-local editorial adjustments,
package-level decision history, cross-Join editorial merge tools, handoffs and
qualification remain open. Issue choices stay separate from Join acceptance
and publication.

### `make-question-refinement-context`

Design a high-volume question-refinement workflow. MAKE now has a local,
unqualified append-only question context stream bound to exact question
revision/profile hashes, with compact typed context and idempotent plan/apply.
The existing Preparation Bundle proposal path stores full candidate wording as
a distinct native question; context events can link and hash-pin that candidate.
Remaining: establish company/product-owned banks, add versioned refinement
guidance and tuning controls, and maintain bank hygiene reports at scale.
Operator UI remains parked.

### `workwarrior-stream-reliability`

Bring `ww stream` through multiple rounds of work until it is usable and reliable. Round 1 static audit is recorded in `docs/ww-stream-reliability-round1.md`; owner confirmed append order in the physical log and timestamp-sorted views. The first implementation adds a shared locked writer, locked ingest deduplication, safe hook JSON, archived resets and chronological projections. Remaining rounds: stable event identity, recovery/export, cross-consumer review and qualification. Keep stream telemetry separate from WORK's authoritative commitment/choice history and from Operations/Tasktivity decisions.

### `workwarrior-stream-personal-productivity-signals`

Separately improve personal-productivity sensing in Workwarrior Stream. Revisit the owner's intended inputs—interactions such as clicks and scrolling, leaving and returning to a tool, and other work/context signals—without assuming that any one signal proves attention or productive work. Define the smallest useful event atoms, source/time/identity fields, grouping into sessions, optional capture controls, local retention/privacy, and which declared measurement methods may consume each event family. Compare the existing legacy Dey/Cooper/Felt/Board interpretations with the scoped Operations methods, but keep personal telemetry semantics owned by Workwarrior and distinct from Assemble's service-lifecycle activity log. No raw personal interaction capture is enabled by this task; first deliver an inspectable taxonomy and method crosswalk for owner review, then implement an explicitly selected slice.

### `basics-work-selection-and-agent-references`

Integrate BASICS as a selectable, work-scoped conformance framework. Support
`off`, `light`, and named profile selections; software work is the primary
profile fit and regional news scans can remain light or opt out. Carry the
exact standard revision, applicable rule IDs and lifecycle points through WORK
and MAKE contracts. The system-level agent reference for mode selection, rule
interpretation, minimal evidence, compact handoffs and exceptions is now
drafted at `docs/agent-references/basics-work-selection.md`. Next, wire its
selection envelope into WORK/MAKE contracts and add compact assessment records;
do not apply unselected checks. Keep Operator controls for later, after system
work. BASICS findings inform but do not replace factual, Join, task or
publication authority.

## Shared constraints

- These are coordination tasks, not native MAKE decisions. They do not accept questions, Dispatches, returns, Joins, Bays, or publication.
- Preserve native IDs, revisions, hashes, evidence, and review boundaries. Link to authoritative MAKE artifacts instead of copying their contents into task records.
- Keep the general task module independent of external project trackers. Adapters may synchronize declared fields when configured; they must not silently create competing authority.
- Treat high-volume agent activity as attributable, compact, and inspectable. Do not make a full narrative regeneration the only way to add context or record an adjustment.
