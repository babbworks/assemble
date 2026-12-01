> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Tasktivity, Operations and MAKE gap map

Assessment date: 2026-11-20. Initial inspection used read-only `/fast` source
trees; implementation continues from independent main-disk copies under
`/example/home/main-disk-work/`. Qualification results should use disposable
synthetic fixtures in `/example/home/main-disk-work/scratch/`; live records and
providers are not used. Any accidental source-checkout test invocations are
called out in the dated checkpoints below.

**Tracking authority (owner decision 2026-11-21):** WORK/Tasktivity and
repo-owned registers are authoritative. Linear is optional integration only;
no Linear issue, account, service availability or quota is required to plan,
prioritize, code, qualify or commit. This supersedes all older Linear-gated
checkpoints in this file. Keep their dates as history, but never treat them as
active blockers.

Company-layer gaps are also tracked in the WORK-owned
[company-layer gap register](../registers/company-layer-gaps/index.csv); this
map remains the detailed implementation and acceptance checkpoint.

## Current evidence and gaps

| Area | What exists | Gap to close | First-release acceptance |
|---|---|---|---|
| Tasktivity | WORK now has a first local `tasktivity-service/v1` slice under `services/tasktivity`: external SQLite store, task revisions/status, append-only events, provenance facets, idempotent request receipts and a suggestion queue linked to Operations instance/attempt IDs. Explicit `operations.task-create` and `operations.suggest-disposition` handoff operations derive deterministic Tasktivity request keys. Tasktivity validates typed BASICS selections and hash-bound assessments. Agent BASICS selection edits are restricted to agent-proposed, unauthorised tasks and cannot change human/service-attributed selections; ten focused synthetic tests now cover permitted agent selection and these denial boundaries. Stale agent suggestions cannot be accepted, but a human may reject them only by binding rejection to the current task revision; the review event records that revision and stale flag (WORK commits `892bd46`, `ce8d90f`). Code-only packages for `tasktivity` and `tasktivity-operations-sync` are declared in `services/packages.json`; exact manifest file lists were extracted in scratch and both isolated entrypoints (`tasktivity capabilities`, `tasktivity-operations-sync --help`) ran without importing from the repository checkout. `bin/tasktivity` also resolves correctly through an installed command symlink (WORK commit `b667dba`). Autos' generic exact-package deployer recognizes both components (Autos commit `a170c67`). The JSON export writer creates a durable external snapshot using an atomic no-overwrite hard link (WORK commit `1cb5ba5`); SQLite checkpoint/verify/restore-to-new-path preserves the full store including receipts and now qualifies as standalone after fixing SQLite WAL-mode normalization (WORK commit `1414916`). Tasktivity enforces external stores throughout its service core (`670673a`). Twenty-nine synthetic service/sync/BASICS tests pass from the latest clean scratch export `/example/home/main-disk-work/scratch/tasktivity-atomic-rollback-914bbc4/` (WORK test commits `dccd0fd`, `914bbc4`); the added cases prove one task/event/receipt under eight concurrent duplicate creates and full rollback plus same-key retry after an injected event-write failure. Fresh-store Operations→Tasktivity preview/apply/ack/repeat integration also passes. An injected lost-ack retry across the exact code-only packages reuses one Tasktivity task and clears the Operations outbox (WORK commit `b5ce02f`; scratch evidence under `/example/home/main-disk-work/scratch/tasktivity-real-ack-replay/`). The integration exposed the nested CLI/idempotency response; the sync adapter now unwraps and validates both layers (`a5980f3`). | Tasktivity remains uninstalled; actor values are caller-asserted. Private `example-organization/work` exists, but the requested public `babbworks/work` repository returns 404; the local WORK checkout points at a local base repository. Public/system pinning is therefore pending the already-planned repo-copy/review/push phase. A one-shot sync command consumes the Operations outbox when invoked; no background schedule runs it. Operator authentication and broader Linear-like features remain. | Create, read, update, list and export tasks without Linear or Workwarrior; preserve provenance/history, receipts, and review suggestions against exact revisions. Create a standalone consistent checkpoint, verify SQLite/protocol/table integrity, and restore exact bytes to a new path without replacing the source. Install from a declared WORK code-only package once the approved public source and exact commit exist; keep independent stores and explicit manual sync. |
| Operations Service | WORK now owns the only maintained implementation at `services/operations/`, the `operations-service` entry point, versioned contract, scoped SQLite core, six attempt outcomes, Tasktivity references/outbox, bounded Mach/MAKE activity intake and versioned lenses. The selected history retains 31 relevant commits; source-to-filtered IDs and per-commit tree equality are recorded in [the transfer receipt](operations-transfer-receipt.md) and [history map](operations-history-map.csv). Workwarrior commit `b70e308` removes the backend and keeps only the `ww operations` forwarder. Exact WORK package commit `f1b0c46` passed 23 service tests, 27 support tests and three direct BATS checks in scratch; two Workwarrior forwarder checks also passed. | The code is not installed. Autos commit `9c88187` now routes the code-only package from WORK; the local pin is unpushed; no service-data move or live provider capture occurred. MAKE live enrollment/return, scheduled handoff, and optional Workwarrior projection/correlation remain open. | Operations can run with or without Workwarrior, keeps independent stores, accepts multiple attempts per task, and hands off Tasktivity requests idempotently while preserving native review authority. |
| MAKE → Operations → Tasktivity / optional Workwarrior adapter | MAKE has separate Operations and Workwarrior sync paths. Synthetic MAKE event replay and actual Fetcher/FetchActivity intake pass through the Operations CLI/store; Operations now owns the matching intake code. WORK and Autos pins now name the transferred package and its Autos recipe locally; neither branch is pushed. | Live assignment enrollment, attempt completion, and final return handoff are not qualified. Query-text retention remains open under Q-AB-05. Workwarrior stream correlation remains optional and requires explicit event identity/replay rules. | MAKE events reach Operations once by source identity; Tasktivity and Workwarrior deliveries retry independently; Workwarrior telemetry never becomes a second task or attempt authority. |
| MAKE Dispatch lifecycle | MAKE has native question → Preparation Bundle → Dispatch → return/digest → exact Join-review flow, installed Worker/Join interfaces, account-bound Dispatch/returns consoles, and bounded `make-service/v1` read/export. The existing synthetic `tests.test_smoke` chain passed in scratch (2 cases), reaching exact Join review/release against disposable fixture data. | The Operator-facing home with a distinct room for each lifecycle stage is not established as a single end-to-end review surface. Preserve native stage authorities. | A reviewer can navigate a Dispatch’s exact inputs, execution, return, reviews, Join and downstream handoffs with native IDs/hashes intact. |
| Bays and Join proposals | MAKE/Join supports exact hash-bound proposals, separate review/authorization, one isolated folder per staged Join and draft edition exports. Each isolated folder has a `join-receipt.json` with exact authorization/proposal/output hashes. `assembly bay-log` defines append-only hash-chained events and rebuildable membership/telemetry projections. Shared membership, native review observation, proposal-adjustment lineage, verified rerun links, issue candidates and hash-bound per-item `include`/`exclude`/`defer` decisions are implemented locally; issue packages rebuild newsletter/web/email drafts from uniquely included candidates. New regional issue Bays have a versioned purpose/scope contract and attachment checks for Dispatch region and window; grouping guidance is documented in `make/docs/bay-grouping-guidance.md`. WORK's [Bay package history and telemetry proposal](bay-package-history-and-telemetry-proposal.md) maps the existing event source and missing history/timing evidence. Synthetic event-core tests verify append/replay identity, hash-chain tamper detection, closed-state projection, and failed-operation/retry telemetry (MAKE commit `0da17ef`). Projection tests verify duplicate candidates remain out of drafts unless exactly one duplicate is included and that package narrative keeps Join/publication decisions distinct (MAKE commit `55f9660`). A further synthetic validation test checks `issue-item.decided` paths, unique source Join IDs, explicit choice values, package-local II IDs and bounded reasons (MAKE commit `55f6a3d`; 3 Bay-event tests pass in scratch). The legacy isolated-Bay stage/replay/edition chain also passed with a synthetic-only workspace at `55f6a3d`; details and scope limits are in [the qualification note](make-bay-isolated-edition-qualification.md). | LEGACY-357 now has scratch evidence for accepted attachment, applied pending attachment, native review observation, issue-package generation and decision/rebuild. MAKE commits `49dd71d`, `0bd09c0` and `c6e9b5b` use the native verified proposal hash throughout and qualify an included issue item in a rebuilt newsletter draft. Exact fix and suite limits are in [the defect note](make-shared-bay-hash-binding-defect.md). MAKE `LEGACY-357` now records successful `issue-package.apply` duration with monotonic time and links it to the exact generated event (MAKE `6169087`); ordinary Bay event plans now record apply timing; the 10-test focused synthetic qualification is recorded in the 2026-11-21 checkpoint below. The prior full scratch run had two failures outside the Bay patch; both are individually fixed (MAKE commits `3b37898`, `d33b8d3`), and the combined targeted suite passes 14 tests. A new integration test puts an accepted and pending Join in one common Bay and verifies the issue package preserves both native review states while deriving candidates only from the accepted Join (MAKE `29b99e8`; 13 focused Bay/event/projection/ownership tests pass). Shared-Bay tests now qualify multiple accepted Joins with duplicate-source decisions and multiple distinct included stories (MAKE `3a79d03`; seven Bay edition tests pass). The two routes now have synthetic end-to-end tests: proposal-only adjustment creates a pending replacement Join and returns it to native review; full rerun links a hash-verified replacement Dispatch without superseding the source Join (main-disk MAKE review branch). Operations attempt correlation remains open. The complete suite passed 144 tests at MAKE `9f519fb`; this increment adds coverage only. Issue-local editorial adjustments and ordered per-item decision/adjustment event histories are implemented. MAKE records package revision, prior package path/index hash, source Bay head and candidate-to-decision history digest in the snapshot, index and generation event; append enforces predecessor continuity, and saved-plan replay checks the exact logged event/output hashes. Per-Join stage folders remain separate. Narratives summarize Bay state but do not replace its event/telemetry source. | One owner-confirmed purpose per Bay; each member keeps native review authority, exact lineage, adjustments and rerun path. Eligible candidates come only from active accepted Joins and pass existing regional, period, provenance and publication eligibility checks. Issue choices bind exact candidate/package hashes and remain separate from Join acceptance and publication. Append-only events support logs/telemetry and derived counts/durations; aggregation never implies acceptance or production promotion. |
| Question refinement and hygiene | MAKE has immutable question/preparation records, authored refinement/review mechanisms and question-bank resources. The repo's question-refinement agent reference (`source reference: ../../make/docs/agent-references/question-refinement.md`) directs agents to page compact context, preserve owner constraints, create a linked candidate and leave review native. The `question-context` CLI records typed context in an append-only hash chain bound to the exact question profile hash and revision; plan/apply/state validate journals as streams and retain only compact replay metadata rather than every event body in memory. An explicit service-export option now emits `question-bank-hygiene.json` and a compact `question-bank-report` narrative linked to each active question's exact profile hash/revision. | Add company/product-owned bank scopes, versioned question-refinement/tuning guidance, a high-volume review queue and maintained snapshots. A CLI queue/batch proposal exists in [question-review-queue-proposal.md](question-review-queue-proposal.md). Hygiene export is opt-in and on demand; Q-AB-12 still gates event-driven refresh, schedule and persistent artifact lifecycle. Owner choices Q-AB-01/03, Q-AB-02 batch behavior, and current-bank mapping remain open. Operator UI stays parked. | An agent can propose a revision with compact attributable context; owner can tune guidance, inspect exact candidate text, accept/reject it, and inspect hygiene findings as a hash-bound artifact. Context and proposal remain separate and bind to the original exact question revision. |
| Common MAKE narratives and artifacts | `make-export/v1` exports a bounded structured projection and package-level `make-artifact-index/v2`. The current exporter emits request, preparation, Dispatch, execution, return, digest and Join narratives; question-bank hygiene is opt-in. The regional issue-package builder emits its namespaced narrative and links to Bay event telemetry. Owner direction sets common types plus namespaced extensions and `final` lifecycle wording. Full handoff mapping is in [MAKE artifact lifecycle map](make-artifact-lifecycle-map.md). Prior scratch tests cover execution/return/digest generation, native lineage, review boundaries, typed related files, tampered-source rejection (`f4bac74`) and a CAD-like unknown binary extension (`bb200d0`). Synthetic `narratives.build` coverage exercises all eight common types; a new full `exports.export` integration fixture confirms each type reaches the `make-artifact-index/v2` with exact native lineage and matching body hashes. | Downstream Operator rendering still needs qualification. Company/product question-bank scope and tuning remain Q-AB-01/03; hygiene refresh Q-AB-12. Bay telemetry stays in append-only events, and some successful Bay operations remain unmeasured. A `publication-summary` waits for Q-CL-02's destination and receipt contract. Operator-site UI remains parked. | Each native lifecycle handoff produces a discoverable, attributable `final` narrative in the common index, linked to exact native IDs/hashes and any supported file type; narratives never decide review, Join or release state. |
| Public-copy test-data hygiene | MAKE has a committed source-only exporter and explicit allowlist (`MAKE` commits `e3acb6d`, `5f17f01`, `65f6068`). It reads committed Git only, rejects symlinks, excludes resources/tests and operational-data directories, filters package inventories, and emits deterministic archives with per-file hashes. The current candidate is based on commit `55f6a3d`, includes 180 files, has no findings under built-in rules, and hashes to `09fe3cb98c927cc9bd62860d4fc9508742fa2eee0a4b951e2a63c7e95b323560`. However its identifier-rule list is empty. A separate six-rule review scan flags owner identity in `services/ownership.json` (70 matches), private NA issue IDs in 9 files, private organization references in 7 files, regional context in 13 files, and two company examples in `domains/regional_news/dispatch_planning.py`. The archive contains no test paths, CSVs, resource paths or service-data, but includes project-specific source and ownership metadata; it is not publishable. The bundled `scripts/public_smoke.py` parsed 159 Python files and checked three declared command inventories without executing application code; four synthetic exporter tests passed at that revision. MAKE commit `ed071f9` now requires a local private-identifier policy outside the source repository, hashes that policy, reports only path/rule/count, and refuses output on matches; seven synthetic exporter tests pass. The first current-tree run was blocked on 26 files / 135 findings. MAKE commit `56897fc` now excludes `services/ownership.json` and `domains/sector_research/maintenance`; an eight-test suite guards these exclusions. A fresh scan after the issue-reference cleanup uses 8 rules across 172 files; it is still blocked on 15 files / 56 findings, with no archive written. The report also flags the old email and chat destinations embedded in regional scheduling code. Scratch evidence is under `/example/home/main-disk-work/scratch/make-public-export-55f6a3d/`. | This is only a source-only candidate, not a safe public repository. The first candidate included owner metadata and project-specific code; commit `56897fc` excludes the owner mapping and sector-maintenance paths, while remaining selected regional source still flags under the required local scanner. The required external scan catches configured markers but does not establish a complete scrub. The archive reads committed HEAD only and does not clean Git history. WORK now has a Tasktivity-only package manifest, reusable history scanner, and a cross-repository exact-commit archive builder (public source exporter (`source reference: public-source-export.md)`). These are bounded preparation tools, not a complete WORK repository export; its private handoff and service-data remain excluded. Join/regional-news surfaces also fail standalone `--help` because the deliberately omitted `controlled-values.json` contains region-specific values. Q-PUB-01 must settle which schemas/vocabularies are generic public contracts versus external private/company dictionaries before altering the export boundary. | Public source contains no historical scan-return records, operational/company data, or user-activity-specific fixture text; generic tests remain meaningful with invented entities, `.invalid` URLs and disposable IDs. Before any push, close Q-PUB-01, generalize or externalize remaining region-specific source, use a reviewed local identifier policy, scan histories and inspect the exact sanitized archive; define a separate code-only WORK export that never selects the private handoff or service-data. |
| Assemble operational activity capture (Stream) | MAKE's activity-observation contract now defines a versioned event envelope, current MAKE/Operations coverage, query-to-outcome links, bounded local outbox and implementation stages. Mach emits local process lifecycle metadata with UTC timestamps and the contract's `elapsed_monotonic` field; provider adapters share an envelope writer while keeping provider-specific parsing and minimization separate (Mach commits `49c2dcc`, `479ed83`, `8899930`). WORK's provider fixture coverage plan (`source reference: stream-provider-fixture-coverage.md`) tracks exact synthetic cases and capability evidence. Private raw structured transcripts are owner-only and capped at 8 MiB per provider file; structured stdout capture is capped at 64 MiB and stderr at a 1 MiB tail (details in Mach transcript bound (`source reference: stream-mach-transcript-bound.md)`). Provider writes apply metadata allowlisting, bounded IDs and shared tool/outcome categories (Mach commits through `f28b545`). Cursor, Claude/Grok Messages, and Codex now use deterministic per-occurrence references for active provider-ID reuse, close the superseded call as incomplete, and persist opaque hashes rather than raw tool/item IDs (Mach `d9afad9`, `b7b65a0`, `19a7110`, `4b5e3ef`). Codex preserves explicit incomplete outcomes instead of collapsing them to unknown (Mach `a7bd85b`). Activity JSONL appends take an exclusive lock and refuse unsafe run IDs, paths outside local state, symlinked state components, and symlinked files (Mach commits `45c97dd`, `ad0bb70`). The current 21-test `test_run_records` suite passes, including reused-ID lifecycle/replay and direct bounded collector-time mapping across Claude, Grok, Codex and Cursor (Mach test commit `8c34ff3`, scratch qualification below); no provider was invoked. Operations source projections retain explicit pause/resume segments, event IDs, active seconds and elapsed wall seconds separately. Operations has offline, bounded, preview/apply intakes for minimized Mach JSONL and MAKE's shared `assemble.activity/v1` fetch journal. Synthetic integration through the actual CLI and isolated SQLite store qualifies Mach preview/apply/replay, duplicate suppression, and refusal of an unknown query-text field without echoing its value; the MAKE harness intake is separately qualified. No live feed is enabled. MAKE now records private capped fetch events and response completion timing, and Operations projects request/attempt intervals for Bundy. | Provider parsers remain provisional; sanitized versioned provider captures and exact CLI-version qualification remain pending. Synthetic fixtures qualify normalization and replay semantics, not behavior against installed provider versions or live process capture. Mach output is bounded, though parsing retains bounded copies in memory. The append-only log's repeat rule is now explicit: first row canonical, identical stable envelopes counted as duplicates downstream, same-ID conflicts quarantined; recorded/collector timestamps are excluded. The synthetic Mach and MAKE intake integrations are qualified through their actual CLI/store paths; live feeds, source scheduling, and production recovery are not. MAKE source/review linkage and broader runtime coverage remain incomplete; no Linear issue is a prerequisite. Gaps between events are not pauses; active seconds are not proof of useful effort. | Metadata-only normalized events bind to native run/Dispatch/attempt IDs and hashes, distinguish source occurrence from collector receipt, measure elapsed time with monotonic clocks, remain append-only with an explicit repeat/replay policy, and never infer successful completion or decision authority. Continue with native WORK/MAKE records; defer a machine daemon until local recorder recovery works. |
| Workwarrior `ww stream` | Static audits are in Round 1 (`source reference: ww-stream-reliability-round1.md`), Round 2 (`source reference: ww-stream-reliability-round2.md`), Round 3 (`source reference: ww-stream-reliability-round3.md`), Round 4 (`source reference: ww-stream-reliability-round4.md`), Round 5 (`source reference: ww-stream-reliability-round5.md`), Round 6 (`source reference: ww-stream-reliability-round6.md`) and Round 7 (`source reference: ww-stream-reliability-round7.md`). Owner chose append order in the physical log and chronological timestamp-sorted views. Rounds 1–6 qualify locking, event identity, FIFO pairing, snapshots, verification and safe restore. Round 7 adds a read-only full-history interval export with synthetic boundary/input-integrity cases. A new scratch scale check ran the actual CLI on 100,000 synthetic boundary events (8.85 MB): it emitted 50,000 intervals in 1.098 s, 12.15 MB JSON, and measured max child RSS 248,412 KiB on the current 16 GB example-host-a host. Direct projector tracing peaked at 96.4 MB. Source/copy hashes matched; no live Stream data was read. Reproduction: `/example/home/main-disk-work/scratch/profile_ww_stream_intervals.py`. | This is one host and one synthetic log size, not qualification on the constrained 7.4 GB ThinkPad or under concurrent memory pressure. Resource-exhaustion archives, simulated filesystem interruption, substantially larger logs, provider adapters and live data remain unqualified. A derived index or external sort should be considered only after representative target-device evidence; replacing/promoting a restored log remains approval-gated. | Identity, ordering/causality, duplicate/replay behavior, concurrent append, recovery, export and consumer workflow have explicit invariants and bounded qualification. Telemetry is attributable and linkable; it does not silently rewrite accepted task state or Operations outcomes. |
| Workwarrior personal-productivity signals | Historical WW Stream captures task/time/resource activity and contains a browser Dey sampler; legacy lenses include Felt, Dey, Cooper and Board. The newer scoped Operations lens methods define a separate measurement contract. WORK's reference proposals also describe focus/edit/checkpoint interactions, while explicitly warning that focus alone is not evidence of a change. A future design task is now logged as Workwarrior `TASK-STRM-007` (parked; local commit `929b43d`). | Define Workwarrior's own event atoms for personal productivity: decide which interaction/context signals (including click/scroll and leave/return) are useful, how they become bounded sessions, what is opt-in/local, and which versioned measures may consume them. Crosswalk legacy and newer math without importing Assemble's operational event semantics. No raw interaction capture is enabled. | Owner reviews a versioned taxonomy and method map that distinguishes direct actions, inferred context, session boundaries and derived measures; names identity/time/provenance, privacy/retention, sampling and limits. Only then select an implementation slice. No click, scroll, focus, idle or return signal is treated as productivity proof by itself. |
| BASICS selection and conformance evidence | Owner direction: apply BASICS at a selectable strength per work item. Software work is the primary fit; news scans may use `light` or `off`. Tasktivity validates `assemble-basics-selection/v1` and `assemble-basics-assessment/v1` with canonical hashes; assessments bind to an exact current or historical selection in that task's append-only history. Tasktivity enforces the owner boundary for agent-proposed unauthorised tasks. MAKE now accepts a `tasktivity-basics-handoff/v1` projection, verifies each exact canonical selection hash and freezes the Tasktivity task ID/revision and selections into Preparation Bundle and Dispatch; narratives summarize mode and hash. Seven synthetic tests now cover MAKE's handoff hash, scope, duplication and revision guards. Actor/task revision identity is still caller-asserted. See WORK's [selection contract](basics-work-selection.md), agent guidance and MAKE's handoff guide (`source reference: ../../make/docs/agent-references/basics-make-handoff.md`). | MAKE does not yet authenticate or fetch Tasktivity records, execute selected BASICS checks, create returned-artifact/release assessments, or record operational resilience/performance measurements. Missing handoff is explicitly “not supplied,” never inferred as `off`. Operator UI stays parked. | `off`, `light`, or named `profile` is carried with exact task/revision/hash and rule scope. No unselected assessment runs. BASICS never decides facts, Join acceptance, or publication. Software qualification includes simplest-device and degraded network/storage evidence. |

## Autos first-install readiness

Autos currently packages only the Example Region-specific manifest. It pins private
`service-data` and a private Example Region code set, so a stranger without access to
those repositories cannot use that as the default installation. The generic
source-only manifest path can install code without restoring data, but there is
no universal public preset or guided company/profile setup flow yet. The
manifest selects the advanced, functional Style B operator site; no evidence
has been found for the other empty operator site, so it remains excluded.

The install design should keep private service-data out of the public default
and offer it only as a separate, explicitly configured company-data restore.
The first guided setup should let an operator choose or create a personal,
company, product, project or work profile; select the Style B operator site;
choose optional Workwarrior integration; and configure local credentials and
paths. Installation and first activation remain separate steps, with doctor
and an explicit activation proposal between them. The unknown empty operator
site stays deferred until evidence of its intended purpose appears. These are
grounded in existing owner direction; Q-CL-04 remains for which prompts and
defaults are required in the first release. No setup UI, service activation,
or private data restore is implemented here.

## MAKE Dispatch review: current native rooms

The MAKE source and its console contracts show a real lifecycle, but separate
front doors and authorities. A unified Operator home should link these native
rooms by Dispatch ID and exact artifact hashes; it should not collapse their
write permissions.

| Room | Native record / authority | Existing interface | Review-home work still needed |
|---|---|---|---|
| Questions and request | Question-bank revisions and owner review | Preparation front door groups/refines questions; question records retain their own review state. | Show exact source revisions, proposed edits, owner decisions and which questions entered the bundle. |
| Preparation Bundle | Reviewed composition, recipe and support pins | Preparation workspace and native bundle finalizer preview the exact composition before freezing. | Link composition review to the resulting Dispatch and show blockers or stale pins before launch. |
| Dispatch | Frozen manifest/SHA, assignment and executor enrollment | Account-bound Dispatch console composes/finalizes, assigns, submits to Mach and reads actual gate/status. | Provide a Dispatch-centric timeline, immutable inputs, machine/executor assignment, gate history and recovery state. |
| Run / execution | Worker packet, harness journal/report, Mach run/gates | Worker commands adopt and submit; harness seals execution evidence; Mach retains actual run state. | Present handoffs, actions, usage, checkpoints, interruptions and artifacts together while keeping tool execution in Mach. |
| Return / digest | Validated arrival receipt and immutable digest decision | Returns console receives sealed returns; digest room inspects evidence and previews accept/rework/reject. | Connect each returned file and limitation to the source run, Dispatch and decision; keep batch digest decisions distinct from fact review. |
| Join | Exact proposal bytes/hash, review and authorization | Pipeline/Join service proposes, reviews and releases exact changes. | Make proposal revision, item-level changes, reviewer decision and downstream authorization navigable from the Dispatch. |
| Bay / issue package | Staged Bay membership and accepted/pending Join state | Existing flow can stage isolated authorized joins and export drafts. | Support one purpose-matched Bay with separately marked accepted and pending joins, proposal-only revisions, rerun handoffs and per-item decisions. |
| Publication | Declared artifacts and publication target receipt | Publish and destination surfaces are separate from MAKE's Join authorization. | Show generated narrative/artifact links and publication status without treating Join release as publication. |

This map is based on MAKE's `docs/preparation-bundles.md`,
`docs/dispatch-console.md`, `docs/returns-console.md`,
`docs/local-pipeline.md` and `services/README.md`. The separate make-site source
was not present in the main-disk working set, so its route-by-route UI and API
coverage still needs a direct audit before implementation scope is finalized.

## Harness design guidance retained from article review

Reviewed 2026-11-20: Marfin's [Harness Is the Machine](https://nitter.cf/marfinxx/article/2118313633381745064)
and Crláze's [Harness, Loops, Graphs](https://teapawt.net/crlaze/article/2119053099918659782),
checked against Anthropic's [long-running agent harness notes](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)
and [long-running app harness design](https://www.anthropic.com/research/harness-design-long-running-apps).
Use these as design input, not as implementation guarantees or benchmark evidence.

- **Harness first:** every MAKE/WORK operation should have a bounded contract:
  goal, source revisions, permitted actions, authority boundary, completion
  conditions, evidence, and retry/budget limits. Persist task/attempt state in
  the owning service; keep concise human-readable handoffs alongside structured
  records.
- **A check that can reject:** define deterministic checks for observable
  outputs and state transitions. A worker-authored `approved` receipt is not
  proof; bind evidence to the task/attempt, inputs, outputs and actual check
  results, and keep owner review as a distinct authority where required.
- **Bounded loop:** retry only against specific failures, with a maximum round
  count and explicit stop/escalation outcomes. Repeated failures should produce
  reusable rules, routines or evaluation cases, not repeated token-heavy
  explanations. Do not let a process self-promote its recommendation to an
  accepted Tasktivity, Join, factual or publication decision.
- **Graph only when needed:** begin with one worker and strong contracts/checks.
  Add parallel specialists or an independent read-only evaluator when scale,
  context load or self-review demonstrably fails; retain a trace of dependencies,
  handoffs, retries and joins. The evaluator should report evidence and defects,
  not silently edit or authorize its own review target.
- **Preserve the approvals boundary:** agents can finish a verified draft or
  package, but publication and other reserved owner actions remain separate
  explicit steps.

The articles' specific success-rate, pricing and model-stack claims are not
independently established here. Their sample scripts are illustrative, not
ready-to-adopt controls: for example, a check that passes when no fresh output
exists or a gate that trusts a worker-writable approval file can report success
without proving the intended work occurred.

## Sequencing

1. **Implemented and synthetically qualified locally:** Tasktivity task
   revisions, provenance, suggestions, BASICS records, receipts, exports and
   recovery; Operations handoffs are separate and use explicit one-shot sync.
History-preserving source transfer is complete locally. Installation, push and stranger-ready source pins remain gated on the public repository review.
   and the related Autos/source decisions.
2. **Implemented and synthetically qualified locally:** MAKE's observer has
   separate Operations and optional Workwarrior paths. Mach JSONL and MAKE
   fetch activity reach isolated Operations stores through actual CLI/store
   preview, apply and replay flows. Live enrollment/return remains gated by
Q-AB-05/06/13.
3. **In progress:** MAKE's native lifecycle, shared Bays, question context,
   narratives and BASICS handoff have broad synthetic coverage. Remaining
   owner gates are listed below; Q-BAY-01 resolves the authority/correlation
   boundary for Bay-local elapsed-time records and Operations attempts.
4. **In progress:** Stream/Mach local append and recovery paths have synthetic
   evidence. Exact provider envelopes, privacy defaults, interactive-session
   scope and correlation remain Q-AB-04/05/06/13/14. Keep Ollama deferred.
5. **Qualified as a separate reliability stream:** Workwarrior `ww stream`
   rounds 1–7 cover ordering, IDs, snapshots, restoration and interval
   projections. A 100,000-event synthetic interval CLI scale run is measured
   on example-host-a; Q-WW-01 asks for the target-device budget and ThinkPad qualification.
   Personal-productivity event taxonomy remains parked under Q-AB-11.
6. **Owner-gated:** public source/export boundaries (Q-PUB-01), internal
   publication destination (Q-CL-02), BASICS applicability and executable
   profile (Q-BS-02/03), Autos first-install defaults (Q-CL-04), ABC-to-MAKE/
   Join register contracts (Q-CL-01/03), and Operations ownership/sync choices
   (Q-OP-01/02). Provider privacy/scope and bank ownership/refresh choices are
   Q-AB-01/02/03/04/05/06/12/13/14. Do not implement Operator UI until the
   system work is complete.
7. **Deferred by direction:** Operator-site UI, Workwarrior personal
   productivity telemetry design/capture, and Ollama activity mapping.

## Continuation checkpoint — 2026-11-20

- Operations standalone package: Workwarrior's local `TASK-OPS-002` is now
  committed as `682fb8f`, including the direct `bin/operations-service`, exact
  code-only package manifest, six outcomes, revision-bound Tasktivity task and
  recommendation records, deterministic outbox delivery receipts, and
  assignment `link-task`. Static AST and package-path checks passed. The card
  remains in progress because its CLI/unit qualification is pending; nothing
  was installed or enabled. WORK's adoption record was updated.
- Autos Operations route: local Autos commit `2ad760d` deploys Operations from
  the exact Workwarrior code-only package, keeps a separate full Workwarrior
  deployment for optional resource tools, and pins the Example Region system to the
  current local Workwarrior commit. Static Python AST, system-JSON and diff
  checks passed; no tests, setup, or deployment were run.
- Tasktivity package boundary: WORK commit `b667dba` adds exact code-only
  inventories for Tasktivity and its explicit Operations outbox adapter, and
  fixes the Tasktivity launcher to resolve an installed command symlink. Autos
  commit `a170c67` supports deploying both exact packages after reading the
  manifest. Static AST, JSON and file-path checks passed; no tests or install
  ran. System-level Autos wiring remains open because the local WORK source has
  no stable repository remote/source pin. Read-only GitHub inspection confirms
  private `example-organization/work` exists and `babbworks/work` is not present yet;
  public source wiring waits for the repo-copy/push review phase. No repo was
  created or pushed.
- Operations source pause/resume: Workwarrior commit `45a70ae` adds explicit
  start/pause/resume/finish state reconstruction to the source-activity lens.
  It outputs boundary event IDs, active segments and elapsed-wall intervals
  independently; no gap is treated as a pause. Static AST and diff checks
  passed; no tests or runtime service calls. Details:
  [Operations pause/resume](operations-source-pause-resume.md).
- Operations pause validation: Workwarrior commit `9cf08ef` rejects a non-string
  pause reason and source-mode changes within one activity, preventing malformed
  events from escaping as a Python type error or mixing live/reconstructed time.
  Static AST and diff checks passed; no tests ran. Autos commit `fb5edc1` pins
  that exact Workwarrior revision.
- Question-review queue design: existing MAKE account-bound, exact-hash
  single-item review and native `accept`/`rework`/`reject` decisions are the
  authority to preserve. WORK now has a proposed compact, bank-grouped queue,
  stable snapshot pagination, full-content hydration on demand, and a bounded
  two-phase batch with per-item idempotent receipts. This is design only; no
  queue implementation or UI change. Q-AB-02 is now ready for owner input on
  whether to include explicit same-bank/same-decision batches of up to 50 after
  the single-item queue, or keep the initial release single-item only.
- Mach Stream reliability fix: provider-event appends from Cursor, Claude, Grok,
  and Codex now set `activity_capture_status=recorder-unavailable` when an
  append fails, preserving the failure through the final run save. Previously
  only process start/end writes affected that status. Commit `11808d0` in the
  main-disk Mach source copy. A follow-up keeps structured-provider argv and
  stderr out of routine run logs and reduces quota diagnostics to a category;
  full provider streams remain in a separate owner-only local transcript
  (commit `d882eca`, permission and recorder-failure handling `aa685d1`).
  Unparsed stdout lines are now represented by a count; their contents remain
  only in the local provider transcript (commit `da42fe8`). Python syntax parses
  and `git diff --check` passed; tests were not run.
  Provider parsing remains unqualified; sanitized fixtures and event coverage
  checks remain necessary.
- Operations interval lineage: native attempt Bundy rows and optional source-
  activity interval rows now retain the exact start and finish event IDs (open
  intervals have a null finish ID). Commit `595d96f` in the main-disk
  Workwarrior source copy. This is additive evidence only; it does not alter
  outcomes or interval arithmetic. Python syntax parses and `git diff --check`
  passed; no tests or live service runs were performed. The Operations package
  remains unqualified.
- Workwarrior Stream Round 7 adds `ww stream intervals [--from DATE --to DATE]`
  with `ww-stream-intervals/v1`, whole-log reconstruction before half-open
  window filtering, exact boundary IDs, and explicit unmatched starts/stops,
  nonpositive pairs, legacy-ID counts and an input-log hash. It is read-only and
  does not infer a duration for an open interval. Python AST parsing, Bash syntax
  and `git diff --check` passed; runtime qualification was not run. Workwarrior
  commit `660a288`; see Round 7 (`source reference: ww-stream-reliability-round7.md`).
- Tasktivity BASICS evidence slice: Tasktivity now recognizes typed
  `assemble-basics-assessment/v1` task references and exposes canonical hashes.
  Each assessment binds a lifecycle point and exact target/evidence hashes to a
  selection hash; the hash must resolve to a current or earlier selection in
  the task's append-only event history. This records evidence only and does not
  approve criteria, a task, facts, Joins or publication. Code and contract docs
  are local and unqualified; no tests ran. MAKE propagation and actual
  assessments remain pending; Q-BS-01 remains open.
- Mach private transcript storage: each structured-provider transcript now has
  an 8 MiB cap, locked append, UTF-8-safe truncation marker when space allows,
  and explicit truncation metadata. Full provider output remains in memory for
  response parsing, so this bounds disk growth only. Static Python AST parsing
  and `git diff --check` passed; no tests/runtime calls. Mach commit `c926526`;
  details in transcript bound (`source reference: stream-mach-transcript-bound.md`).
- Mach Stream envelope consolidation: Cursor, Claude/Grok and Codex provider
  adapters now pass minimized provider observations through one
  `assemble.activity/v1` envelope writer, preserving their existing event IDs,
  timestamps, categories and actor IDs. Provider parsing and coverage remain
  provider-specific and unqualified; no tests or provider commands ran. Mach
  commit `479ed83` (local only).
- Mach activity clock alignment: process and provider event envelopes now use
  UTC `Z` timestamps and the shared `elapsed_monotonic` field, matching MAKE's
  contract. Human-facing run metadata retains its local-time display fields.
  Python AST and diff checks passed; tests and provider commands were not run.
  Mach commit `49c2dcc` (local only).
- Provider adapter qualification plan: WORK now records per-provider event
  expectations and sanitized fixture cases for successful, failed, interrupted,
  incomplete, malformed, duplicate, recorder-failure, and bounded-transcript
  behavior. This is a qualification plan only; no fixtures, tests, or provider
  calls were run. See Stream provider fixture coverage (`source reference: stream-provider-fixture-coverage.md`).
- Company-layer gap register: WORK now has a five-row machine-readable sheet set
  for question-bank ownership, Join-to-admin-register writes, internal
  publication, ABC-to-MAKE routing, and Autos as the setup front door. Each row
  records current state, exact owner question, dependency, acceptance outcome,
  and detailed tracking link. It does not create native IDs or assert that an
  adapter or destination already exists. A concise [Autos setup-flow proposal]
  (autos-setup-flow-proposal.md) maps those install choices onto the current
  exact-manifest preview/apply contract.
- Tasktivity export durability: the external JSON snapshot writer now uses an
  atomic no-overwrite hard link after syncing file contents, then syncs the
  containing directory. This closes the exists-check/replace race while
  preserving the external-output restriction. Python AST and diff checks passed;
  no test or export against user data was run. WORK commit `1cb5ba5` (local only).
- Tasktivity sync retry path: inspection found that the sync adapter unwrapped
  Tasktivity's `result` envelope once in `tasktivity()` and then expected it a
  second time in both task-create and suggestion delivery. Both paths now use
  the already-unwrapped record before recording the Operations receipt. Static
  AST and diff checks passed; no test or live service call ran. WORK commit
  `0c77c74` (local only); the adapter remains unqualified.
- Bay package history and telemetry: WORK now maps MAKE's current append-only
  event source, package snapshot behavior, and the exact missing adjustment,
  package revision, and successful-operation timing evidence. The proposal
  keeps per-Join and issue-level authority separate and does not change MAKE
  code. See [Bay package history and telemetry proposal](bay-package-history-and-telemetry-proposal.md).
- Question refinement tuning: [guidance proposal](question-refinement-guidance-proposal.md)
  now gives a versioned envelope for intent, preservation constraints, scope
  limits, examples and exact source/guidance hash binding. It specifies agent
  behavior using the existing compact context stream and owner review boundary;
  no bank data or MAKE runtime was changed. Inheritance remains open under
  Q-AB-01/Q-AB-03, and current-bank mapping is still needed.
- MAKE artifact coverage: read-only source audit and cross-stage lineage are
  recorded in [MAKE artifact lifecycle map](make-artifact-lifecycle-map.md).
  It maps request through publication, separates native decisions from
  narrative projections and Bay telemetry, and records that no internal
  publication target/receipt was established in the inspected source. No MAKE
  runtime code changed.
- Operations interval projection: source-observation Bundy/Board views now
  reconstruct explicit pause/resume segments from append-only event sequence,
  retain each boundary event ID and report active seconds separately from
  elapsed wall seconds. No inactivity gap is classified as a pause. Static AST
  parsing and `git diff --check` passed; tests were not run. Workwarrior commit
  `45a70ae`; see [pause/resume projection](operations-source-pause-resume.md).
- MAKE BASICS handoff audit: Preparation Bundles already freeze exact question
  and reference snapshots, and the regional Dispatch planner validates a strict
  declared field set. The News Researcher harness then binds the plan by hash
  into the frozen Dispatch, run manifest, and task contexts. There is no existing
  BASICS selection field or Tasktivity lookup in these seams. Any adoption must
  therefore add an explicit, versioned optional contract and carry its exact
  selection hash through the same frozen-plan/context validation path; it must
  not infer a selection from question references. Research-system implementation
  remains blocked on the MAKE-required Linear NA Research Systems issue and its
  tests-first workflow; continue contract design and independent WORK slices
  without changing MAKE runtime code until those prerequisites are met.
- Provider capability review: Claude Code, Cursor and Grok local CLIs expose
  structured output; exact provider adapters still need schema-backed handling.
  Codex is included in the first adapter set. Ollama remains deferred.
- Mach source and its installed release payload have separate main-disk copies
  under `/example/home/main-disk-work/`. The editable source copy is on local branch
  `codex/assemble-agent-activity-capture`.
- Mach now has a first local-only, metadata-only process lifecycle slice:
  append/fsync `agent.process.started` and `.completed`/`.failed` records to
  `~/.local/state/mach/runs/<run-id>/activity.jsonl`, with wall-clock occurrence
  and receipt times, monotonic elapsed duration, opaque process ID and exit code.
  Recorder failure does not rerun or discard the provider command. Commit:
  `90a7f55` (not pushed; unqualified; no tests run).
- Mach's Cursor parser now records tool-call start/completion, reconnect
  interruption and stream-end incompleteness with no args or result bodies. It
  retains provider timestamps only when present; missing occurrence time stays
  null. This remains local metadata and is not yet delivered to Operations.
- Mach now has a provisional Claude Code `stream-json` adapter: the default CLI
  invocation requests verbose complete turn blocks; the parser extracts final
  response text and records session initialization plus tool request/return or
  incomplete metadata. Structured content remains excluded from activity
  records, occurrence time remains null, and raw output is held in a separate
  local transcript. The adapter is unqualified and has no sanitized fixture;
  tests were not run. The MAKE contract records the CLI and Agent SDK schema
  references. Commits: Mach `b62490a`; MAKE documentation `e82afc8` (both local,
  unpushed).
- Mach now has a provisional Codex `exec --json` adapter. It extracts the final
  completed agent message and records thread/turn lifecycle plus bounded item
  category and completion metadata; it excludes prompts, item text, command
  details, paths, reasoning, and raw JSONL from routine run logs. Item IDs are
  used as opaque activity references and event time remains unreported. The
  official SDK event schema is referenced in MAKE's contract. Still unqualified;
  no sanitized fixture and no tests. Commits: Mach `9c62da5`; MAKE documentation
  `05bb775` (both local, unpushed).
- Mach now routes Grok's installed `streaming-messages-json` output through the
  metadata-only complete-block parser and identifies the actor as Grok. Local
  `grok --help` (version 1.0.52) describes this as NDJSON in Anthropic Messages
  wire format; its native ACP `streaming-json` remains unparsed. The adapter is
  provisional with no sanitized fixture or tests, and the existing read-only
  behavior is now explicitly requested through the installed CLI's `plan`
  permission mode (write runs use `acceptEdits`). Tool names are reduced to
  bounded categories, including generic `mcp_tool` for custom MCP servers.
  Event-stream stdout and prompt command arguments are excluded from the routine
  run log; the separate transcript remains local. Commits: Mach `b35b795`; MAKE
  documentation `626964d` (both local, unpushed). Provider session references
  remain in local activity metadata rather than the synced Mach run record;
  follow-up fix `2fb5e63` and CLI documentation refresh `7a34703` are also local.
- MAKE's activity contract now contains the provider capability matrix and the
  Ollama deferral. Commit: `fa6a232` on the local review branch (not pushed).
- MAKE's on-demand `make-question-bank-hygiene/v1` report now groups existing
  routing references and lists unrouted questions alongside duplicate and
  cadence findings. It explicitly treats routing as association, not ownership.
  Commit: `9f2d008` on the local review branch (not pushed; unqualified; no tests
  run).
- Current Stream slice: Codex, Claude, Grok and Cursor have a shared envelope
  writer and UTC / `elapsed_monotonic` fields. Pause/resume intervals are now
  represented in Operations source projections; qualification is still pending.
  WORK's provider fixture coverage plan (`source reference: stream-provider-fixture-coverage.md`)
  specifies sanitized cases but does not claim they passed. No tests were added
  or run. Ollama remains deferred.
- MAKE fetch instrumentation has been mapped to the current code: the gather
  fetcher's `Fetcher.get()` observes cache hits, `_get()` owns robots/retry
  behavior, and `_once()` observes individual network attempts; gather invokes
  it for feeds, entry pages, sitemaps and candidate articles across concurrent
  workers. The bounded harness fetch is a separate existing journaled action.
  The MAKE activity contract now records a proposed privacy-safe request-ref to
  source/evidence-hash link and the concurrency/order requirements. Fetch
  instrumentation still needs implementation and qualification. MAKE's local
  contract now reflects the completed Mach and Operations slices and the
  remaining sequence (MAKE docs commit `ed017be`). Runtime changes require
  MAKE's named research-system issue and tests-first workflow; no such runtime
  change or test was made here.
- Existing Linear tracking was checked read-only: LEGACY-336 and LEGACY-358 cover the
  per-machine event feed and its notification/handback consumer, not MAKE's
  fetch/query capture or provider-parser qualification. Both showed Backlog on
  their last update (2026-10-27). The `NA Research Systems` project exists, but
  no new issue was created. Before changing MAKE research runtime, create or
  identify a specifically scoped issue in that project; static contract/design
  work can proceed independently.
- Works/Stream research found the public draft [`babbworks/Works-Standard`](https://github.com/babbworks/Works-Standard): `docs/00-concepts.md` defines a Log/Bus/Replay architecture, lens tiers including Frick, Bundy, Grant, Felt, Dey and Cooper, and a finite-difference cascade claim for Dey/Felt; `docs/02-stream-protocol.md` specifies a draft five-field event line and basic Dey samples. The recurrence alone does not specify enough initialization, sampling, calibration, window/boundary handling, uncertainty, or validation to reproduce the measures. This is not confirmed as the older “Works” project the owner remembers, so it must not be treated as proof of the mathematical lineage. The finding and comparison requirement are recorded on parked Workwarrior card `TASK-STRM-007`; personal telemetry design remains parked. Next: search the actual local/GitHub historical Works materials after system prep, then compare the source math against current Stream lenses.
- Workwarrior Stream Round 2 is locally implemented and committed as
  `0eb54ca`: additive `ctx.event_id`, generated UUIDs for new ID-less writes,
  deterministic identities from the TaskWarrior, Timewarrior, jrnl and ledger
  adapters and task hooks, ID-first replay deduplication, changed-payload
  collision errors, and a legacy tuple fallback. Existing rows remain untouched.
  Known migration limitation: an ID-bearing event matching an ID-less legacy
  tuple can still be suppressed ambiguously. Direct retrying callers must reuse
  their own event ID; generated UUIDs identify append occurrences. The source
  is unqualified; no tests ran. See Round 2 (`source reference: ww-stream-reliability-round2.md`).
- Workwarrior Stream Round 3 statically audited readers and fixed Bundy's
  interval pairing: starts now queue by resolved actor and object, matching
  FIFO against chronological stops instead of overwriting prior starts. The
  new `ww stream audit` command reports structural validity, event-ID duplicate
  and conflict counts, SHA256, and changes during inspection without repairing
  or exposing event-ID values. It scans incrementally but stores one digest per
  ID, so memory is O(unique IDs). The source is unqualified; no tests ran. See
  Round 3 (`source reference: ww-stream-reliability-round3.md`).
- Workwarrior Stream Round 4 adds `ww stream snapshot --output PATH`, which
  creates a mode-0600 no-overwrite archive of the current log and a compact
  manifest while holding the writer lock. It includes no previous reset
  archives and has no restore operation. AST parsing, Bash syntax checking and
  diff checks passed; no tests or data snapshots were run. See Round 4 (`source reference: ww-stream-reliability-round4.md`).
- Workwarrior Stream Round 5 adds `ww stream verify-snapshot --snapshot PATH`;
  it checks the archive's log bytes against the embedded manifest without
  extracting data and does not claim authenticity. Syntax and diff checks
  passed; no tests or archive inspections ran. See Round 5 (`source reference: ww-stream-reliability-round5.md`).
- Workwarrior Stream Round 6 adds `ww stream restore-snapshot --snapshot PATH
  --output PATH`, restoring verified bytes to a new mode-0600 path only. It
  cannot replace the active log. Syntax and diff checks passed; no tests,
  restores or live promotion ran. See Round 6 (`source reference: ww-stream-reliability-round6.md`).
- Workwarrior Stream Round 7's next qualification and any event-ID lookup-cost
  profiling remain separate WW reliability work. The user parked personal
  Workwarrior telemetry design and coding; do not resume that work as part of
  Assemble. Live promotion of a restored log remains approval-gated. The main
  Assemble Stream slice remains provider qualification, then MAKE fetch/harness
  observations and idempotent Operations delivery.
- Next independent system slices remain question-bank ownership/refinement and
  hygiene, common narratives, Bay issue-package telemetry, BASICS propagation,
  and Tasktivity/Operations qualification/deployment. A routing-coverage summary
  now exists in MAKE's on-demand hygiene report; no ownership or inheritance is
  inferred. UI stays parked.

- Continuation checkpoint refresh: the active Codex goal remains open. Continue
  independent WORK/MAKE/Mach slices using WORK/Tasktivity and repo-owned
  registers as authority; Linear is optional and is never a prerequisite for
  planning, coding, testing, committing or MAKE research-system work. No
  Operator-site UI, deployment, public copy, live service, or Workwarrior
  personal-telemetry implementation is authorized by this checkpoint.
- BASICS agent guidance: the WORK pickup document now routes an agent from the
  general selection rules to the Tasktivity-to-MAKE handoff before preparation
  or Dispatch, and states that a missing selection is not implicit `off`. This
  closes a reference-discovery gap only; MAKE propagation remains unwired.
- Public-copy test-data audit found five MAKE golden W42/SI-001 provider packet
  JSON files plus a dated cluster brief; the test calls them vendored packets,
  and twelve test files reference those names or brief. They appear tied to prior
  regional scans, not invented disposable records. Replace them with generic
  synthetic fixtures before public-copy prep. No fixture data or tests were
  edited in this audit.
- Tasktivity portable export is now streamed from one consistent SQLite read
  transaction into the atomic no-overwrite target (`a2cc54f`). The export is
  byte-hashed as it is written, so peak row materialization is bounded by the
  largest record rather than the full history. Static AST parsing and
  `git diff --check` passed; no tests or store access.
- Operations store isolation now rejects a checkout-contained store both at initialization and every later open. This closes the gap where an existing database could bypass the initialization guard. Workwarrior commits `c20a00d` and `400ca12`; Autos commit `a3eb31f` pins the latest exact Workwarrior revision. Static Python AST, JSON and diff checks only; no tests, store opens or deployment.
- Operations now rechecks the external-store boundary every time it opens the
  database, including when a previously constructed Store object is reused.
  Workwarrior commit `400ca12`; Autos commit `a3eb31f` pins that exact source.
  Static AST, JSON and diff checks only; no tests, store opens or deployment.
- Tasktivity export receipt hash now includes the exact trailing newline written
  to the target, so `result.sha256` hashes the file bytes rather than only the
  JSON payload. Static AST parsing and `git diff --check` passed; no export or
  store access was performed. Local WORK commit `b79bcbb`; still unqualified.
- Tasktivity now enforces its external-store boundary in the service core as well
  as the CLI, preventing direct Python service calls from opening or initializing
  a store inside its source checkout (`670673a`). Static AST parsing and
  `git diff --check` passed; no tests or store access.
- Stream/Mach in-memory capture bound is implemented in local Mach source:
  structured stdout 64 MiB, stderr tail 1 MiB, bounded reads of 256 Ki characters,
  and visible incomplete/failure status on stdout truncation. Static Python AST parsing and `git diff --check` passed;
  local Mach commits `8899930`, `385806c`, `d758747` and `da71d04`; process
  start/completion events record the configured capture limits. Parsers iterate by
  newline without materializing a line list, and transcript archival encodes in
  chunks rather than making a full-size encoded duplicate. No tests or provider runs; provider
  qualification remains outstanding.
- Tasktivity checkpoint/recovery slice (local WORK commits `cd8db9c`,
  `38a0577`, `94bb46a`): the CLI now previews and hash-binds a
  SQLite online checkpoint, verifies a standalone checkpoint read-only
  (SQLite integrity, foreign keys, protocol, required tables/counts, logical
  database hash and file hash), and restores verified bytes only to a new path.
  A consistent read transaction makes a same-count change in a live WAL
  invalidate the old preview. This preserves the
  complete database, including idempotency receipts, unlike the JSON projection
  export. Static AST parsing and `git diff --check` passed; no tests or store
  access ran. The no-store `capabilities` output lists the checkpoint commands
  and their effects. The code is local and unqualified; it must pass the normal service
  qualification before use.
- The JSON export now has a named `tasktivity-export/v1` schema and includes
  store identity plus idempotency receipts/results alongside task and
  suggestion histories. The CLI streams one consistent SQLite read transaction
  to the atomic output file, so memory follows the largest row rather than the
  whole dataset. This preserves retry identity for portable inspection or
  migration; exact recovery remains the SQLite checkpoint path. Local WORK
  commits `c137c5a` and `a2cc54f`. Static AST parsing and `git diff --check`
  only; no tests or store access.

Do not reopen settled decisions during these slices. Record newly discovered
cross-cutting needs as separate WORK tasks and only expand an active slice when
the gap blocks its acceptance condition.

## Owner questions to bring back at decision points

These are recorded for later discussion, not blockers for independent system
work. Ask them in the relevant cluster when a concrete implementation proposal
is ready; do not interrupt for them one by one.

| ID | Topic | Question to resolve with owner | Ask when |
|---|---|---|---|
| Q-AB-01 | Question-bank scopes | How should company, product, and any project-level banks inherit, override, or share questions, and which scope owns a reusable question when several areas use it? | Before implementing cross-scope bank identity and reuse |
| Q-AB-02 | High-volume question review | Should the first high-volume increment add explicit same-bank/same-decision batches of up to 50 with a preview and per-item receipts, or keep decisions single-item only? Deferral remains separate queue metadata, not an approval. | Ready for owner input now that the CLI proposal exists; UI remains parked |
| Q-AB-03 | Refinement guidance tuning | Which guidance should be global versus bank-specific, and what compact control should let an owner steer rewrites (examples, do/don't rules, constraints, weighting, or versioned rubric)? | Before freezing the first reusable bank-guidance schema |
| Q-AB-04 | Provider event scope | Should Mach observe only runs it launches, or also attach to supported interactive CLI sessions where the provider exposes events? Which sessions are explicitly excluded? | Before enabling provider capture by default |
| Q-AB-05 | Search-text retention | Confirm the privacy boundary for exact query text versus hashes/normalized keyword features: restricted run evidence only, or any additional retention needed for later keyword/outcome analysis? | Before implementing query event persistence |
| Q-AB-06 | Stream roll-out | After a metadata-only provider adapter is reviewable, what retention window and per-provider opt-in/default behavior should apply on a user's machine? | Before enabling collection outside an explicitly invoked MAKE/Mach run |
| Q-AB-07 | MAKE executable name | What should replace the `assembly` executable name, given GNU Make already owns `make`? | Before renaming or adding a compatibility command |
| Q-AB-08 | Data authority | Which service remains the single writer for the synthesized company warehouse, and where will its canonical records live? | Before externalizing or moving production company data |
| Q-AB-09 | GIS contracts and storage | What typed GIS/parcel contracts and bulk artifact storage/retention should apply before integrating or relocating HeavyMap data? | Before GIS production-data migration or public release |
| Q-AB-10 | GIS helper source | Where should the ten private GIS helper scripts absent from the audited HeavyMap checkout live? | Before any script is copied into a maintained or public repository |
| Q-AB-11 | Workwarrior personal telemetry | Which interaction/context signals (click, scroll, app leave/return, focus, and related timing) should its separate personal-productivity stream model, and under what opt-in, privacy, sampling, and retention rules? | A later Workwarrior-only design round; not part of Assemble capture |
| Q-AB-12 | Question-bank hygiene refresh | Should durable hygiene snapshots be refreshed on every accepted question-bank change, on a bounded schedule, or both? Recommended: refresh on native question create/review/retire/supersede events plus a low-frequency full reconciliation, with exact source revisions/hashes and no automatic edits. | Before enabling maintained snapshots or any schedule; the current report is fresh but on-demand only |
| Q-AB-13 | External CLI session correlation | How should a CLI session captured outside Mach connect to a WORK/Tasktivity task, Operations attempt or MAKE Dispatch? Recommended: retain an opaque unassigned session record until an explicit correlation event links it; never infer from command arguments, working-directory names or nearby timestamps. | Before routing externally observed sessions into an Operations attempt or Tasktivity task |
| Q-AB-14 | Claude model-turn timing | Should Mach add Claude `--include-partial-messages` and persist only bounded message-start/stop metadata to distinguish model response intervals from process and tool intervals? This increases structured output volume; recommend source-versioned sanitized fixtures and capture-limit review before enabling it. Grok needs a separate provider-specific event contract. | Before adding Claude message lifecycle events or claiming model-turn timing |
| Q-CL-01 | Join admin register | Which first company/product administrative register should Join propose changes to; which service owns its schema and native IDs; and which exact change classes require owner review before apply? | Before designing or wiring the first Join-to-register adapter |
| Q-CL-02 | Internal publication destination | What is the first internal target for MAKE editions: a controlled file/repository destination, an existing internal service, or a later Operator-site destination? Who can read it, how long are drafts/receipts retained, and what native receipt proves delivery? | Before selecting a destination adapter or implementing delivery; public release remains separate |
| Q-CL-03 | ABC-to-MAKE request contract | Which ABC request states and fields are sufficient to create a WORK/Tasktivity coordination record and MAKE preparation request, and which states require explicit human direction before Dispatch? | Before implementing the routine ABC→MAKE adapter |
| Q-CL-04 | Autos first-install defaults | Direction already recorded: include the functional Style B operator site; exclude the unexplained empty site; keep private `service-data` optional and out of a public default; offer personal/company/product/project/work profile setup. Before freezing prompts, choose the initial profile default (recommended: create a local personal workspace and offer optional company/product/project additions), the operator access mode for the local write-capable site, and whether to configure a publication destination now or defer to Q-CL-02. | Before implementing the first stranger-ready guided setup; the source-only installer remains usable for review meanwhile |
| Q-OP-01 | Operations ownership transfer | **Resolved by owner 2026-11-22:** approve the local filtered-history transfer from Workwarrior into WORK, including coordinated removal of the maintained old copy. Public push, repository creation, installation, schedule and live-store migration remain separately gated. | Closed for local ownership transfer |
| Q-OP-02 | Handoff retry and monitoring | Should Operations-to-Tasktivity sync remain an explicit manual one-shot, or gain a local scheduled worker? If scheduled, which timeout/store-busy/unavailable-command failures may retry automatically, with what backoff/attempt ceiling and when must a source move to owner review? | Before creating a schedule or service; current structured codes and receipts support diagnosis/replay but do not classify retry safety |
| Q-PUB-01 | Public runtime resources | Should public MAKE source keep only region-agnostic contracts and load region schemas, company examples, delivery destinations and dictionaries from external/private configuration, or include a separate generic sample profile? Recommended: region-neutral reusable code plus an invented sample profile; no current Example Region/company defaults or owner contact destinations. | Before changing the public export allowlist or MAKE resource-loading contract |
| Q-BS-01 | BASICS selection authority | **Resolved from owner direction (2026-11-20):** agents may choose `off`, `light` or a named profile within work-type guidance on agent-proposed, unauthorised tasks. They may not change a human/service-attributed selection or weaken a human-directed/approved task without owner direction. Tasktivity revision guard is implemented. | Closed for Tasktivity selection edits |
| Q-BS-02 | Required BASICS selection coverage | Should every MAKE Dispatch carry an explicit `off`, `light` or `profile` selection, or should the selection remain optional when the work has no BASICS-relevant commitment? Recommendation: require an explicit mode when the work contract declares BASICS applicable; do not let an absent selection imply `off`; keep legacy/non-BASICS work unblocked until the owner sets a migration boundary. | Before MAKE blocks any Dispatch or assumes default coverage; current handoff remains optional and explicitly reports “not supplied” |
| Q-BS-03 | Initial executable software evidence profile | Which Software Profile rule IDs and lifecycle points should the first optional MAKE assessment execute, and which exact command/device/network evidence establishes each one? Recommendation: start with a small version-pinned set, explicitly include low-bandwidth/offline and lowest-supported-device conditions where selected, and keep required/advisory status in the work contract. | Before implementing automated BASICS checks or claiming an assessment is complete; optional `off`/`light` work remains unblocked |
| Q-WW-01 | Stream interval target-device budget | What synthetic log size, maximum peak memory and runtime should `ww stream intervals` support on the 7.4 GB ThinkPad? Can that machine be used for a read-only synthetic qualification? The current 100,000-event CLI profile ran only on example-host-a's 16 GB host. | Before deciding whether the full-history projector needs a lower-memory algorithm or a bounded-size contract |
| Q-AU-01 | Mach deployment package boundary | Which committed Mach resources belong in its standalone Autos deployment: executable runtime only (`bin`, `lib`, `libexec`, `VERSION`), or also generic built-in flows/docs/examples? Keep machine-specific config, Example Region templates and native user data external. | Before adding a Mach package manifest or allowing Autos to apply a Mach deployment |
| Q-TS-01 | Tasktivity text budgets | Which per-field bounds should Tasktivity enforce for task title/description, suggestion reason/uncertainty, authorization note/reference, and provenance? Current CLI caps one JSON request at 8 MiB; Operations adapter permits up to 1 MiB per text value, while direct Tasktivity suggestion fields have no field-level cap. Recommended: short bounded titles/notes, a moderate task description limit, and hash-linked evidence for long context. | Before tightening the v1 text-field limits; current overall CLI input cap remains |
| Q-BAY-01 | Bay timing authority | MAKE currently appends same-process elapsed-time measurements to Bay `operation.completed` records, while Operations is intended to own attempt outcomes and timing. Should Bay retain these local diagnostic durations, or should Operations be the sole attempt-timing authority with Bay events carrying an exact Operations attempt reference? Recommendation: Operations owns attempt outcome/identity; preserve any Bay-local duration only as clearly labeled command-apply diagnostics, never as a second attempt status. | Before adding the Bay-to-Operations attempt link or removing/reclassifying existing Bay-local timing |

Settled decisions already recorded in this map remain settled: Operator UI stays
parked until system work is complete; Ollama provider mapping is deferred;
Workwarrior integration is optional; Workwarrior personal-productivity telemetry
is a later workstream; and public or external releases require separate approval.

## Continuation checkpoint — 2026-11-20 (later slice)

- Mach's shared provider-event writer now allowlists the four approved metadata
  fields, normalizes and bounds identifiers, and excludes arbitrary adapter data
  before append. Synthetic tests cover payload minimization, identifier bounds,
  and parser event output for Claude, Grok, Cursor, and Codex. A follow-up maps
  tool types and outcomes to shared categories, including generic MCP categories
  without server names. Synthetic tests cover malformed-line minimization and
  visible recorder failure, explicit provider error/incomplete outcomes and
  Cursor duplicate-ID behavior, plus capped UTF-8 transcript storage and file
  permissions. A scratch-only `python3 -m unittest
  tests.test_run_records` run passed all nine tests after aligning older plain-text
  expectations with the mode they exercise (no test ran in the source checkout;
  no provider ran). Local Mach commits `1f974f7`, `d1d826a`, `d6dff38`, and
  `10dc207`, `f28b545`, `1c56f09`, and `d244f76`; Python AST and `git diff --check` passed. Provider schema
  qualification is still open. Activity JSONL appends do not deduplicate; the
  limitation and remaining synthetic fixture cases are explicit in
  provider fixture coverage (`source reference: stream-provider-fixture-coverage.md`). Read-only
  CLI checks confirmed Codex, Claude Code, Cursor, and Grok are installed and
  expose their adapter's structured mode; exact versions and Grok's unsupported
  native ACP option are recorded in that reference. No prompt was sent.
- MAKE fixture cleanup is not a safe filename-only task: the five golden packets
  and dated brief contain real research, and the same historical corpus is also
  present in maintained resources and Git history. No MAKE data was changed.
  A public copy needs a defined sanitized export boundary across source files,
  tests, operational datasets and history; fixture replacement alone is
  insufficient. MAKE runtime work remains subject to its required Linear issue.
- Operations qualification found that `finish` incorrectly required the
  otherwise optional Tasktivity recommendation. Workwarrior commit `98b0f68`
  fixes the schema. Further qualification found that optional assignment data
  broke `task-create-request` plan/apply, and normalized `handoff-ack` plans
  rejected their own shape. Workwarrior commit `c8239cd` fixes both; all 22
  `test_operations.py` cases and five Operations BATS cases pass in scratch.
- A fresh-store Operations→Tasktivity integration found that WORK sync unwrapped
  only the CLI envelope, not the nested idempotency receipt. WORK commit
  `a5980f3` validates and unwraps both layers; seven Tasktivity service/sync
  tests pass, and end-to-end preview/apply/ack/repeat now passes in scratch.
  Autos remains pinned to Workwarrior `400ca12`; reconcile only after reviewed
  source is available through the approved repository-copy process.

- Stream synthetic replay/timing coverage adds stable event-ID replay checks
  for Claude, Grok, Cursor and Codex, plus Cursor missing-ID/unknown-record
  omission and timestamp-basis assertions. The focused `tests.test_run_records`
  suite passed all 11 tests in the disposable main-disk scratch checkout; no
  provider process ran. Mach local commit `87856df`; AST and `git diff --check`
  passed. Provider-format qualification remains provisional because installed
  provider schemas have not been validated against captured or owner-approved
  sanitized versioned fixtures; no exact-once append claim is made.
- Tasktivity checkpoint qualification exposed that SQLite online backup copied
  the active WAL mode into the checkpoint and made its own standalone verifier
  reject the file. WORK commit `1414916` now switches the completed backup to
  DELETE journal mode and verifies the switch. Eight synthetic Tasktivity
  service/sync tests passed in scratch; end-to-end CLI checkpoint preview/apply,
  verification, restore preview/apply, exact archive hashes and restored task
  history also passed. No live store was accessed. Checkpoint/restore is now
  qualified for this synthetic fixture; no installation or recovery of a real
  user store was performed.
- Tasktivity BASICS contracts now have synthetic coverage for all three modes,
  required profile fields, one selection per work package, selected rule and
  lifecycle constraints, exact evidence requirements, off-mode assessment
  rejection, unknown history rejection, canonical projections, and an
  assessment that references a selection retained only in earlier task history.
  The 14-test Tasktivity service/sync/BASICS set passed in scratch. WORK commit
  `21e9b3b`; no real records or BASICS conformance claim were used. Owner
  decision Q-BS-01 and MAKE preparation/Dispatch propagation remain open.

## Continuation checkpoint — 2026-11-20 (public source export)

- MAKE now has a committed conservative source exporter (`e3acb6d`, `5f17f01`,
  `65f6068`). It exports from committed `HEAD`, follows an explicit allowlist,
  rejects symlinks, omits every resources/tests tree and operational-data
  directories, filters package file inventories, scans identifiers without
  echoing matched content, and emits a deterministic tar plus file hashes.
- The refreshed source-only candidate is based on MAKE commit `050f9b9`, is at
  `/example/home/main-disk-work/scratch/make-public-export-current-qualification/candidate-current-050f9b9.tar`,
  contains 179 files, reports zero scrub findings, and hashes to
  `32fa1a413049c7a5ba70b2894d9a89674bf09e82f461ffc9cbe9f565e8ccf5dd`.
  Four synthetic exporter tests pass in scratch; Python AST parsing and
  `git diff --check` passed. No source-tree tests ran and nothing was published.
- This archive is not a turnkey package: excluded resources and tests may still
  be runtime/test dependencies. Public repository creation additionally needs
  an approved history strategy because the current Git history contains
  historical research. Next independent system slice: continue qualifying
  Assemble event capture contracts and assess which MAKE/WORK areas can be
  advanced without runtime changes or the required Linear issue.
- MAKE common narratives now have two isolated synthetic tests covering the
  first execution-report → return-summary → digest-summary path. They verify
  `final` artifact status, native Dispatch/digest lineage, retained file role
  and media type, unmodified `pending` review state, and hash mismatch reporting
  that suppresses the affected execution narrative. Both tests passed in a
  main-disk scratch package copy; no historical fixture or real research data
  was used. MAKE local commit `f4bac74`. Broader request/preparation/Dispatch/
  Join narrative coverage and artifact-index integration remain.
- MAKE Bay event-core qualification adds two wholly synthetic tests for opening,
  failed operation/retry linkage, deterministic idempotent replay, closed state
  projection and tamper detection. Both passed against a scratch copy of the
  event code and kind definitions. MAKE commit `0da17ef`. This does not yet
  qualify native Join attachment/decision, cross-Join packages, successful
  operation timing or shared-Bay issue handoffs.
- MAKE question workflows now have three synthetic tests for compact context
  bound to the exact native question profile/revision, idempotent replay and
  conflicting-key rejection, tamper detection, and the hygiene report's
  duplicate/cadence/routing projections over synthetic questions only. All
  three passed in a main-disk scratch code copy. MAKE commit `2a5aad9`. These
  checks do not settle bank ownership, refinement tuning, review queue/batch
  behavior, report scheduling, or UI controls.
- Operations' history-preserving ownership transfer now has a concrete audited
  boundary and acceptance receipt in [operations-source-transfer-plan.md](operations-source-transfer-plan.md).
  It identifies the Workwarrior implementation, command, package inventory,
  tests/docs and commit range, then specifies a filtered Git-history transfer
  and coordinated removal of the old maintained implementation. This is a
  prepared plan only; source ownership remains in Workwarrior until the owner
  approves the transfer method. No histories, code, repositories or stores
  were moved.
- MAKE's existing synthetic smoke chain passed in scratch (2 tests), covering
  preparation, return/digest review and exact Join review/release using a
  disposable seeded store. A new pure projection fixture verifies reconstructed
  MAKE event ordering, start/finish activity correlation and deterministic
  repeated projections (MAKE commit `050f9b9`; 1 test, scratch-only). It does
  not qualify external Operations delivery. Inspection also confirms the
  projection currently copies a reserved `request` into the observation; Q-AB-05
  must resolve exact query versus derived keyword retention before live sync.
- A fresh main-disk scratch integration built an all-synthetic MAKE Dispatch
  and harness run, initialized a separate temporary Operations store, then ran
  Operations `sync_operations` in `reconstructed` mode through the actual
  Operations CLI. Preview/apply/replay passed with four observations, and the
  Operations event count stayed at four after the second apply. No live
  assignment, agent, store or user query was involved. Live mode still requires
  a valid Operations assignment binding; the exact-query retention gate
  Q-AB-05 remains unresolved.
- Stream timestamp-boundary qualification found that an out-of-range Cursor
  `timestamp_ms` raised `OverflowError` and interrupted result parsing. Mach
  commit `a9afdbb` now treats unrepresentable provider times as unreported and
  preserves the parsed run; the focused 11-test provider suite passes in
  scratch. No provider process ran. Provider-format qualification remains
  provisional pending sanitized versioned provider fixtures.
- MAKE's `make-export/v1` path now has an isolated artifact-index test for an
  exact-hash synthetic CAD file with an unknown extension. The export preserves
  the bytes, reports the media type as `application/octet-stream`, indexes its
  role/size/hash, and leaves the native question profile unchanged. The test
  passed in scratch; MAKE commit `bb200d0`. This qualifies the open-ended file
  index boundary only, not full export/native-store concurrency or external
  publication.

## Continuation checkpoint — 2026-11-20 (public archive structure)

- MAKE commits `5c7404a`, `f8d3379`, and `45d34ca` add an archive structural
  checker and document its limits. On candidate source commit
  `45d34caf64dc6c329d336ffd99be0dcac1aca5c2`, the exporter selected 180 files,
  found no scrub matches, and produced archive SHA-256
  `e764d7e568a960aae77e4c0be7ff6f52e9b90a764276e70f653c09365e2d07d4`.
  The checker parsed 159 Python files and verified all three declared package
  commands have included entrypoints. Evidence is in
  `/example/home/main-disk-work/scratch/make-public-smoke-qualification-20261120/`.
- A scratch attempt to execute `join-service --help` failed during import
  because a schema resource is intentionally omitted from the code-only export.
  No application command was executed successfully. This confirms the archive
  remains a source review candidate, not an installable or runtime-qualified
  package; the checker reports structure only and makes no runtime claim.
- Next independent work: finish a system-level Stream/Mach fixture-qualification
  slice and separately advance MAKE's narrative/Join handoff evidence. Runtime
  dependency packaging needs an explicit public-source scope review before
  making the archive usable by strangers; no data or records were published.

## Continuation checkpoint — 2026-11-20 (Stream and Bay projections)

- Mach commit `a218eac` adds a cross-provider synthetic case for unknown event
  types, absent optional session/thread metadata, and unreported timestamps for
  Codex, Claude, Grok and Cursor. The focused 12-test `test_run_records` suite
  passed in `/example/home/main-disk-work/scratch/mach-stream-provider-qualification/`.
  No provider process ran; adapters remain provisional pending sanitized,
  versioned provider fixtures and exact installed-version qualification.
- MAKE commit `55f9660` adds two synthetic issue-package projection tests.
  They establish that duplicate candidates are excluded from drafts when two
  sources are marked include, and one source enters only after the duplicate is
  explicitly resolved; the package narrative keeps native Join review and
  publication authority separate. Both tests passed in
  `/example/home/main-disk-work/scratch/make-issue-package-projection-qualification/`.
  Full Bay/Join/package integration remains unqualified.
- Next independent slice: broaden MAKE narrative coverage at the request and
  preparation handoffs. Runtime changes still require the MAKE research-system
  issue; no live data, UI, public release, or service activation was used.

## Continuation checkpoint — 2026-11-20 (Stream local append integrity)

- Mach commit `45c97dd` serializes local activity JSONL writes with an exclusive
  file lock. A synthetic multiprocess stress case writes 32 large records from
  four writers and verifies each line parses intact, IDs are unique, and file
  and directory permissions remain `0600`/`0700`. The full 13-test focused
  `test_run_records` suite passed in
  `/example/home/main-disk-work/scratch/mach-stream-append-lock-qualification/`.
  This provides concurrent local append integrity, not exactly-once replay or
  recovery after disk failure; stable duplicate IDs remain consumer-deduped.
- The issue-package projection test from MAKE commit `55f9660` remains synthetic
  projection evidence only; it does not qualify a complete Bay package build.
  The candidate public archive needs provenance refresh after recent test/docs
  commits; its selected production-code contents should remain unchanged.
- Next independent slice: advance MAKE's common narrative coverage and review
  exact handoff records. Runtime modifications still await the required
  research-system issue; public source/history review and owner choices remain
  separate approval gates.

## Continuation checkpoint — 2026-11-20 (Bay decision event contract)

- MAKE commit `55f6a3d` adds synthetic coverage for the `issue-item.decided`
  event's relative package path, exact package-local item ID, allowed
  `include`/`exclude`/`defer` values, bounded unique Join sources, and compact
  reason. The complete three-test Bay event file passed in scratch. Along with
  commit `55f9660`, this qualifies selected payload and projection rules only;
  no source Join attachment, issue package build, event application, or live
  records were used.
- MAKE public-source runtime investigation found that `assembly --help` and
  `news-researcher --help` run from the code-only archive, while
  `join-service --help` and `regional-news --help` fail on the omitted
  `controlled-values.json`. That file currently mixes generic enums with
  company-specific examples/identifiers, so it cannot be copied as-is into a
  public archive. Keep it excluded; separating generic schema from private
  domain values is a concrete packaging dependency gap.
- Next: maintain common narrative output and map exact resource dependencies
  without exposing private records. MAKE runtime changes still require a current
  research-system issue; no Linear ticket was created or altered here.

## Continuation checkpoint — 2026-11-20 (MAKE source candidate refresh)

- Refreshed the code-only MAKE candidate from commit
  `55f6a3d305e61fdd0d3d3ffe01ea8480ce7d0a58`: 180 selected files, zero scrub
  findings, archive SHA-256
  `09fe3cb98c927cc9bd62860d4fc9508742fa2eee0a4b951e2a63c7e95b323560`.
  Structural smoke parsed 159 Python files and verified three declared package
  commands. Candidate and reports are under
  `/example/home/main-disk-work/scratch/make-public-smoke-qualification-20261120/current/`.
- Offline CLI `--help` from that exact archive returns success for `assembly`
  and `news-researcher`; `join-service` and `regional-news` fail because their
  imports require the excluded hybrid `controlled-values.json`. The archive
  remains unpublished, with all operational and test data excluded.
- Owner decision to log for later review: for stranger-ready public installs,
  should reusable schemas/vocabularies be split into a data-free public contract
  package injected into MAKE, while company/product-specific dictionaries and
  records remain external/private? No such schema split or resource copy has
  been made.

## Continuation checkpoint — 2026-11-20 (Stream local-state confinement)

- Scratch-first regression tests exposed that Mach's activity writer followed
  a symlinked `runs/` directory and accepted traversal run IDs. Mach commit
  `ad0bb70` now confines writes to the configured local state root, rejects
  symlinked path components and file links, validates run ID path components,
  and opens output files with no-follow semantics where the platform supports
  it. The 15-test focused `test_run_records` suite passes in
  `/example/home/main-disk-work/scratch/mach-private-path-qualification/`.
- This closes accidental path escape in the local recorder; it does not provide
  transactional delivery, duplicate suppression, or crash recovery. Stable
  event IDs still require consumers to deduplicate repeated lines.
- Next independent work remains MAKE's common handoff narratives and source
  dependency packaging. Runtime MAKE changes remain gated on an active
  NA Research Systems issue; no issue was opened or modified during this slice.

## Continuation checkpoint — 2026-11-20 (provider-process timing)

- Mach `tee_exec` now reports successful Popen and process-exit boundaries.
  The start event is appended immediately after Popen; process elapsed time
  uses monotonic clocks through `wait()` and excludes output parsing and
  post-exit pipe draining. Completion `occurred_at` is captured at child exit
  even though its durable event append follows provider parsing. Launch failure
  produces no fabricated start or duration (Mach commit `cd2c693`).
- A synthetic slow-parser case, a launch-failure case, and all 17 focused
  `test_run_records` tests passed from
  `/example/home/main-disk-work/scratch/mach-process-timing-qualification/`.
  No provider process ran. Provider-originated tool timestamps still vary by
  provider and may be unavailable; no live per-line event-arrival time is
  claimed.
- The tests now patch activity paths/writers to stay in their isolated
  temporary records. Earlier synthetic run IDs `test` and `diagnostics` were
  removed from local Mach activity logs after preserving their pre-cleanup
  copies under `/example/home/main-disk-work/scratch/mach-test-event-remediation/`.
- MAKE narrative runtime work remains blocked by its required NA Research
  Systems issue. A fresh lookup found no matching ticket; Linear rejected the
  creation request with `You've exceeded the free issue limit for this
  workspace. Please upgrade or contact contact@example.invalid for a free trial.`
  Do not start MAKE runtime edits without the required ticket. Next independent
  work: document and qualify the system-observed activity timing contract in
  Mach, then continue other nonblocked WORK or Stream slices. No service was
  enabled; no push, publish, or deploy occurred.


## Continuation checkpoint — 2026-11-20 (stale Tasktivity suggestions)

- Tasktivity now permits a human to reject an agent status suggestion after its
  bound task revision has changed only by explicitly binding rejection to the
  current revision, while acceptance remains blocked until a fresh suggestion
  is submitted against that revision. The immutable review event records the
  current task revision and whether the suggestion was stale; the accepted
  task status remains untouched on rejection (WORK commits `892bd46`,
  `ce8d90f`).
- The new synthetic stale-suggestion case and all Tasktivity service, sync and
  BASICS tests pass (15 tests) from
  `/example/home/main-disk-work/scratch/tasktivity-stale-suggestion-qualification/`.
  No production store, background process, or UI was used.
- MAKE narrative implementation remains blocked by Linear's free-issue limit;
  next independent work is to continue static contract and adapter qualification
  in WORK/Tasktivity, then return to MAKE as soon as the required NA issue can
  be created or identified.

## Continuation checkpoint — 2026-11-20 (Tasktivity code-only package)

- The two declared code-only packages were assembled from their exact manifest
  file lists in `/example/home/main-disk-work/scratch/tasktivity-package-qualification/`.
  The isolated `tasktivity capabilities` command and
  `tasktivity-operations-sync --help` both exited successfully without importing
  from the repository checkout or creating a store. This confirms local package
  entrypoint completeness only; it does not qualify Autos installation,
  persistence under interruption, or public stranger setup.
- The stale-suggestion behavior remains qualified by 15 synthetic Tasktivity
  service/sync/BASICS tests in the separate scratch qualification directory.
  No store, schedule, or live service was created.
- Next independent gaps: strengthen WORK/Tasktivity package install and recovery
  evidence, review Operations/Tasktivity handoff failure states, and continue
  non-runtime contract work while MAKE's required Linear issue is unavailable.


## Continuation checkpoint — 2026-11-20 (Tasktivity handoff retry)

- Added a synthetic failure-injection unit test and then exercised the same
  interruption through the exact Operations and Tasktivity code-only packages,
  both SQLite stores, and the real one-shot sync command. The first sweep
  commits one Tasktivity task, then an adapter fails before Operations
  acknowledgement. The second sweep reuses the Tasktivity receipt and
  acknowledges the source: exactly one Tasktivity task remains and the pending
  Operations outbox is empty. Evidence is under
  `/example/home/main-disk-work/scratch/tasktivity-real-ack-replay/`; all records are
  synthetic. The recovery contract test and service tests are WORK commit
  `b5ce02f`.
- The sync failure-injection test passes by itself (3 sync tests total), and all
  16 Tasktivity service/sync/BASICS tests pass from
  `/example/home/main-disk-work/scratch/tasktivity-stale-suggestion-qualification/`.
  No service, database, or external command was activated.
- This qualifies one acknowledged failure boundary in the local handoff; it
  does not exercise process kill at every transaction boundary, schedule
  background retries, or authorize live service activation. MAKE runtime work
  remains gated on the required NA Research Systems issue, which Linear
  currently cannot create due the workspace issue limit. I inspected the
  apparently related LEGACY-367: it is Done in the separate Assembly System
  project and covers the earlier Assembly pipeline, so it does not satisfy
  MAKE's current research-system issue requirement and will not be repurposed.

## Continuation checkpoint — 2026-11-20 (standalone Tasktivity CLI)

- Exercised the exact extracted `tasktivity` code-only package from
  `/example/home/main-disk-work/scratch/tasktivity-package-qualification/` against
  its own disposable SQLite database, without importing the WORK checkout.
  The CLI initialized a fresh `tasktivity-service/v1` store, created an
  agent-proposed task, recorded human approval, changed status to `ready`, and
  read/listed the task with three append-only events at revision 3. Mutation
  calls used previewed plan hashes and `--apply`.
- Evidence is in
  `/example/home/main-disk-work/scratch/tasktivity-standalone-cli-glij0l12/`.
  This confirms standalone command operation without Linear or Workwarrior;
  it is a local synthetic smoke, not an installation, security, multi-process
  contention, or older-device qualification. No active store, service, UI,
  schedule, or external integration was used.
- Remaining independent work: qualify Tasktivity recovery/export boundaries
  and review WORK/Operations failure contracts. MAKE narrative runtime changes
  remain gated on its NA Research Systems issue; Linear's free issue limit
  rejected creation, and no suitable existing ticket has been found.

## Continuation checkpoint — 2026-11-20 (Tasktivity portable recovery CLI)

- From the exact extracted Tasktivity code-only package, used a fresh
  scratch-only SQLite store and the CLI's preview/hash/apply flow to create a
  synthetic task, export JSON, create a standalone SQLite checkpoint, verify
  it, restore it to a different new path, verify the restored file hash, and
  read the task and event history from the restored store. All steps succeeded;
  the restored checkpoint hash matched its source and the restored task kept
  its event record.
- Evidence is under
  `/example/home/main-disk-work/scratch/tasktivity-recovery-cli-iaqz_wl6/`.
  This qualifies portable CLI recovery for a small local fixture, not backup
  scheduling, large stores, concurrent writes, corruption recovery, or
  operator-driven restore UX. No production data or service was touched.
- Next independent work: map Operations-to-Tasktivity failure boundaries and
  decide which ones are already covered by deterministic receipts/retry versus
  which need code or owner policy. MAKE narrative implementation is still
  gated on a suitable NA Research Systems issue; Linear's workspace issue
  limit remains the blocker.

## Continuation checkpoint — 2026-11-20 (assignment-link retry boundary)

- Extended the scratch Operations → Tasktivity replay qualification to a task
  request tied to a real Operations assignment. The first sync created the
  Tasktivity task and linked the assignment, then a one-time wrapper injected
  an interruption at the following Operations `handoff-ack`. The request stayed
  pending while the assignment link persisted. A second sweep replayed the
  deterministic Tasktivity receipt, retained the same assignment/task link,
  delivered the source request and wrote one handoff receipt; the Tasktivity
  export contains one task-created event. Evidence and both isolated stores are
  under `/example/home/main-disk-work/scratch/ops-assignment-link-replay-y42o59hm/`.
- This confirms recovery after the intermediate assignment-link write as well
  as after Tasktivity commit. Both stores are synthetic and disposable; the
  exact code-only packages were used. It does not cover concurrent sync
  processes, arbitrary machine termination at every SQLite instruction, or
  automatic retry scheduling. No active data or service was used.
- The gap map's next independent review is WORK/Operations handoff and install
  boundaries. MAKE narrative coding remains blocked by Linear's issue quota;
  the issue creation denial and scope are recorded above.

## Continuation checkpoint — 2026-11-20 (Operations recommendation delivery)

- Exercised both directions of the Operations/Tasktivity flow with the exact
  extracted code-only packages and fresh scratch stores. An Operations
  assignment requested a Tasktivity task, sync linked the resulting task back
  to the assignment, a synthetic attempt was started and finished with a
  `review` recommendation, and the next sync delivered that recommendation as
  one pending Tasktivity suggestion bound to task revision 1. The Tasktivity
  task remained `proposed` at revision 1; no accepted status or owner decision
  was inferred. The Operations return is marked delivered. Evidence is under
  `/example/home/main-disk-work/scratch/ops-suggestion-handoff-foybqehs/`.
- This closes the normal-path coverage gap for revision-bound recommendation
  delivery. Earlier checkpoints cover interruption/replay for task creation,
  including an assignment link committed before acknowledgement. Suggestion
  delivery after commit-before-ack remains unexercised; retry is expected to
  rely on the same deterministic Tasktivity receipt pattern, but should be
  covered before broader qualification is considered complete.
- No active store, UI, background worker, or external service was used. The
  records are synthetic and limited to local SQLite fixtures.

## Continuation checkpoint — 2026-11-20 (suggestion commit-before-ack replay)

- Qualified the second Operations/Tasktivity outbox mutation under a lost-ack
  interruption. A scratch-only Operations attempt with a Tasktivity-bound
  assignment produced a revision-1 disposition recommendation. The real sync
  command committed one Tasktivity suggestion, then a one-time wrapper
  interrupted Operations `handoff-ack`. The source return remained pending.
  On retry, the deterministic request receipt replayed the same suggestion,
  the Operations return became delivered, and the Tasktivity store contained
  exactly one suggestion and one suggestion event. The task remained at its
  original `ready` status and revision 1. Evidence:
  `/example/home/main-disk-work/scratch/ops-suggestion-replay-f5dw_gyn/`.
- This closes the normal and commit-before-ack retry paths for both Tasktivity
  task creation and agent disposition delivery, including the intermediate
  Operations assignment-link write. Remaining limits are process termination
  at arbitrary storage instructions, concurrent sweepers, durable schedule
  design, authenticated human identity, and live installation. No service was
  enabled and all records are synthetic.

## Continuation checkpoint — 2026-11-20 (structured handoff errors)

- The one-shot Operations → Tasktivity adapter previously reduced downstream
  failures to a message. It now preserves a per-item source ID, failing stage,
  service error code when returned, and message. Timeout, unavailable command,
  and invalid response receive explicit adapter codes; sweep-level failures
  retain the existing `error` message and add `stage`/`code`. Assignment-link
  conflicts and invalid Tasktivity receipts are explicitly typed. The adapter
  does not infer that a code is safe to retry or mutate either service state.
- Updated the boundary contract and added synthetic cases for service-code
  preservation, timeout/command-unavailable classification, per-item source
  association, and existing receipt replay. All six focused sync tests passed
  from the isolated scratch copy at
  `/example/home/main-disk-work/scratch/tasktivity-sync-error-contract/`.
- This improves diagnosis without adding a retry policy, schedule, or authority.
  Stale/collision handling and a human-facing recovery room remain native
  service/operator concerns. No production store, service, or external command
  was used.

- Follow-up hardening after the error-contract increment: sync error text is
  now flattened and capped at 512 printable characters, and returned codes are
  normalized and capped at 80 characters before inclusion in JSON. Seven
  focused tests pass from the isolated scratch copy, including oversized
  multiline error minimization; the latest evidence remains in
  `/example/home/main-disk-work/scratch/tasktivity-sync-error-contract/`.

## Continuation checkpoint — 2026-11-20 (outbox validation and package replay)

- The sync sweep now validates the Operations page shape and cursor progress
  before continuing, isolates malformed or unsupported items as structured
  item errors, and fails closed if `has_more` is true without an advancing
  cursor. This prevents a malformed source record from terminating unrelated
  item processing and prevents an invalid cursor from looping indefinitely.
- Nine focused sync tests pass from the isolated scratch copy, including
  malformed/unknown item handling, stalled-cursor refusal, bounded diagnostics,
  service error propagation and receipt retry. A fresh CLI integration built
  Tasktivity and its sync command from their exact declared package file lists,
  used the standalone Operations CLI/package and scratch stores, then completed
  preview → apply → repeat: one Tasktivity task was created, the repeat found no
  pending request, and no errors occurred. Evidence:
  `/example/home/main-disk-work/scratch/tasktivity-sync-current-package-nk4yuss6/`.
- All records were synthetic. No service was installed or enabled. Concurrent
  outbox sweepers and automatic scheduling remain unqualified and are still
  deferred.

- A final error-boundary review found that Python validation exceptions could
  bypass the message sanitizer even though subprocess errors were bounded.
  All per-item and sweep-level diagnostics now share printable-text flattening
  capped at 512 characters; error codes and source IDs are normalized and
  bounded too. The nine focused sync tests passed again in the isolated scratch
  copy after this change. No new external integration was run for this
  formatting-only increment.

- The outbox sweep's page size is now fixed at 100 records per Operations CLI
  read and still drains by validated stable cursor. This replaces the prior
  10,000-row maximum page to reduce peak response size on constrained hosts;
  individual records remain separately bounded by their service schema. The
  ten focused sync tests pass in the isolated scratch copy, including an
  explicit page-limit assertion. No scheduling or concurrency change is made.

## Continuation checkpoint — 2026-11-20 (concurrent handoff sweeps)

- Launched two real `tasktivity-operations-sync --apply` processes at once
  against the exact WORK and Workwarrior code-only package paths, one pending
  assignment-linked task request, and fresh separate SQLite stores. Both sweeps
  reported one successful item and no errors. Deterministic receipts left one
  Tasktivity task and one task-created event; Operations has one handoff receipt,
  one delivered request and the assignment linked to that same Tasktivity ID.
- Evidence is under
  `/example/home/main-disk-work/scratch/tasktivity-parallel-sync-0wexn08n/`.
  This is a two-process local synthetic qualification for the task-create
  handoff only; it does not prove safety for arbitrary load, network filesystems,
  remote stores, or every concurrent suggestion/restore combination. No live
  service or data was involved.

- A second two-process qualification exercised concurrent suggestion delivery:
  both sync sweeps returned the same suggestion ID; Tasktivity contains one
  pending suggestion and one suggestion event, the original task remains at
  revision 1/status `ready`, and Operations has one handoff receipt with no
  pending return. Scratch evidence is at
  `/example/home/main-disk-work/scratch/tasktivity-parallel-suggestion-1fw9plmp/`.
  Together with the concurrent task-create case above, this qualifies the two
  current outbox mutation types under two local sync processes. It does not
  establish performance or distributed coordination guarantees for remote
  filesystems or high contention.

- The new structured error codes and concurrent recovery evidence do not settle
  automatic retry policy. Added Q-OP-02 for whether handoffs stay manual or gain
  a scheduled local worker, which failures may retry, attempt/backoff limits and
  when to route an item for owner review. No worker or schedule is authorized;
  the current one-shot sweep is the only implemented mode.

## Continuation checkpoint — 2026-11-20 (Workwarrior Stream recovery and projection)

- Qualified Workwarrior Stream Rounds 6 and 7 using isolated copies of
  `writer.py` and `intervals.py`, synthetic logs, and scratch-only output. The
  snapshot round verified manifest and content hash, restored exact bytes to a
  new path, refused overwrite, and preserved the source. Negative cases
  rejected a false digest, unexpected archive paths and symlink input without
  creating a restore target.
- The interval round confirmed FIFO matching, exact event IDs, a completed
  interval crossing the selected half-open window, malformed UTF-8/timestamp
  rows and malformed contexts, legacy ID-less boundaries, unmatched starts and
  stops, nonpositive intervals, and unchanged source bytes. Evidence and
  hashes are recorded in Round 6 (`source reference: ww-stream-reliability-round6.md`),
  Round 7 (`source reference: ww-stream-reliability-round7.md`) and
  `/example/home/main-disk-work/scratch/ww-stream-round6-7-qualification/`.
- This is bounded synthetic qualification only. It does not establish behavior
  under resource-exhaustion archives, filesystem interruption, very large
  logs, provider integrations, or live stores. No Workwarrior source, tests,
  services, or production data were changed.
- Next independent work: continue unblocked Assemble contracts and
  qualification slices. MAKE runtime work still requires the NA Research
  Systems issue; owner decisions in the table remain open. Do not implement
  Operator UI, Workwarrior personal-productivity telemetry or Ollama mapping.

## Continuation checkpoint — 2026-11-20 (Autos package boundary previews)

- Ran `autos.deploy` in preview mode against exact clean local source commits:
  WORK `88b9552bdf91950d32843536c8f99225b513ad9a` for `tasktivity` (7 files,
  package payload SHA-256
  `90ae139a6fe3914a6d49444da1a6979b45816cdf7bc31050c5201b801a66f97f`) and
  `tasktivity-operations-sync` (2 files, payload SHA-256
  `0a9dc7fb4b89aa83e69094415449426c1354ed47bd81d5ee0f48659bdee93a7f`);
  Workwarrior `2595ffc013514f6f85c2cce6fac4c49b23868acf` for `operations`
  (10 files, payload SHA-256
  `5fb509fe9115bf146398da99abc53b0b4f012177955289f45a8c7abc00655775`).
- All previews returned `applied: false`; the designated scratch installation
  and command directories were not created. No code was installed, no active
  links changed, and no service was started. This validates the current source
  manifests against Autos' code-owned package recipes only; runtime dependency
  closure and a real install remain unqualified and approval-gated.

## Continuation checkpoint — 2026-11-20 (Stream deduplication scan profile)

- Profiled the current locked Workwarrior event-ID deduplication scan against
  synthetic logs of 1,000, 10,000 and 50,000 rows, using five distinct append /
  replay pairs per size. Median replay scans were 5.732 ms, 51.815 ms and
  278.709 ms respectively on the current host. Method, file sizes, source hash
  and limits are recorded in the profile (`source reference: ww-stream-id-scan-profile.md`); exact
  results are under
  `/example/home/main-disk-work/scratch/ww-stream-id-scan-profile/profile.json`.
- The current scan grows approximately linearly. This does not prove that an
  index is needed on intended devices. Measure representative store sizes and
  a constrained device first; only then specify index rebuild, stale detection,
  atomic updates and corruption recovery. No Workwarrior source or live log was
  changed.

## Continuation checkpoint — 2026-11-20 (Autos default plan repair)

- Autos commit `b7a3965` on
  `codex/na-388-repair-example-region-default` fixes the packaged Example Region system plan:
  the Operations pin now has its full 40-character commit, the Example Region data
  adapter no longer requires a separate `research` organ when News Researcher
  and Join are supplied by MAKE, and only the owner-selected Style B interface
  remains in the default operator-site set. The old alternate and planning
  variants remain outside this installation; no interface code was changed.
- Seven `tests.test_model` cases pass. `autos plan example-region-assembly` now
  validates an eight-organ plan with only `make-site-style-b` and emits hash
  `ab2e8ca7660f434c0eeb15dd29c03c80e880508c9f0a1ab51464711cf823ef1c`. A
  read-only fetch of the exact Operations commit from the configured upstream
  succeeded. No install, deployment, service start or data restore occurred.
- This repairs the private Example Region plan only. It is not yet a stranger-ready
  public starter: its repositories and service-data are still Example Region/private,
  and the generic Core/Company/Product/Project guided setup remains a design
  proposal. Q-CL-04 and the separately authorized public-copy phase still gate
  that work. Do not include service-data in public source.

## Continuation checkpoint — 2026-11-20 (Synthetic isolated Bay edition chain)

- Re-ran MAKE's isolated Join-to-Bay-to-edition smoke test with a patched
  synthetic workspace. The normal synthetic Dispatch/return/digest/Join
  pipeline staged an accepted Join, verified the receipt, replayed the stage
  request, then built and checked a zero-item edition that withheld the
  ineligible fixture event. Five separate event/projection tests passed.
- The harness writes only invented `SEED_FILES` values and empty synthetic news
  CSVs. It does not copy historical research records. The exact code, output
  hashes, MAKE revision and limitations are in
  [the Bay qualification note](make-bay-isolated-edition-qualification.md).
- This qualifies the legacy isolated-Bay path only. Shared Bay membership with
  accepted and pending Joins, package generation after item decisions,
  proposal adjustment/rerun, cross-Join composition and operation timing remain
  unqualified. A successful result here must not be read as validating those
  flows.
- Next: continue with an independent source-backed contract/evidence slice;
  do not modify MAKE runtime without its required NA Research Systems issue.
  Keep Operator UI, personal Workwarrior telemetry and Ollama mapping parked.

## Continuation checkpoint — 2026-11-20 (Shared-Bay blocker found)

- A second synthetic integration probe attempted to attach an accepted
  pipeline-created Join to a native Bay. It stops at
  `bay_events._join_context`: `pipeline.bound` returns the raw manifest after
  verifying it against `join.fields.sha256`, while Bay code then expects the
  manifest JSON itself to contain `sha256`. The normal proposal does not have
  that self-digest field, so `membership_plan` fails with
  `Join proposal hash does not match its verified manifest`.
- Reproduction and source hashes are recorded in
  [the shared-Bay hash-binding defect note](make-shared-bay-hash-binding-defect.md).
  It uses a wholly synthetic PipelineFixture and did not touch MAKE source.
  The narrow repair and regression test are gated by MAKE's required NA
  Research Systems issue; do not bypass that gate.
- Proceed next with independent WORK/Tasktivity, Stream/Mach, or contract-doc
  slices while keeping the shared-Bay repair queued behind that dependency.

## Continuation checkpoint — 2026-11-20 (MAKE export scrub audit)

- Ran MAKE's committed source-only exporter at `55f6a3d` into scratch. It
  produced a deterministic 180-file archive (`09fe3cb…323560`); no tests,
  CSVs, resource paths or service-data entered the archive. The existing
  public smoke script parsed 159 Python files and checked three command
  inventories without executing the application; the four synthetic exporter
  tests passed.
- The exporter's manifest has an empty `identifier_rules` list, so its clean
  built-in report was not sufficient scrub evidence. An independent
  six-pattern review scan found owner identity in `services/ownership.json`,
  private NA issue IDs, private organization references, regional context and
  two company examples in `domains/regional_news/dispatch_planning.py`. The
  exported code is therefore not safe to publish yet. Scratch evidence and
  exact counts are under
  `/example/home/main-disk-work/scratch/make-public-export-55f6a3d/`.
- Q-PUB-01 is now a concrete boundary question: which region schemas and
  reusable vocabularies belong in generic public code, and which regional or
  company dictionaries must remain external/private? After that decision,
  revise the export allowlist, require nonempty identifier rules, audit Git
  history, rerun the export and smoke tests, and inspect the exact archive.
  No MAKE source, manifest, archive destination or Git history was changed;
  nothing was pushed or published.


## Continuation checkpoint — 2026-11-20 (Fail-closed MAKE identifier scan)

- MAKE commit `ed071f9e7c629e047955a42874f1392b2eb635aa` adds a required
  `make-private-identifiers/v1` file outside the source repo to the public
  exporter. It validates the file and rules, hashes the policy, scans without
  echoing matched values, and refuses to create an archive when a match occurs.
  The public README explains the boundary. Seven synthetic exporter tests pass.
- A current-source scan using six local marker rules was blocked on 26 files and
  135 findings; it wrote no archive. The previous 180-file archive from
  `55f6a3d` remains unsafe and exists only as scratch evidence. The exact blocked
  report SHA-256 is `520f81d81e18be9fbd400e18a5ce2c4789ca35d5be83b28118326bb1edc95def`.
- The private marker policy remains only in scratch and was not copied into MAKE
  or WORK. Q-PUB-01 still gates decisions about generalizing versus excluding
  region-specific contracts and dictionaries. Before a public copy, Git history
  also needs review; this scan covers only the current committed tree.


## Continuation checkpoint — 2026-11-20 (WORK public-copy boundary)

- A tracked-file check confirms WORK has no public-export manifest or export/scrub
  tool yet. The tracked `docs/current-handoff.md` is a private operator handoff
  with company-specific operational history; it is not a public-copy candidate.
  Service-data and this handoff need explicit exclusion from any future public
  WORK export. This is a scope finding only; no file was removed or altered.
- The WORK export boundary should be separately defined as code and genuinely
  generic operator documentation, with tests using invented records. Audit its
  tracked tree and Git history before any repo-copy step. No push or publication
  occurred.


## Continuation checkpoint — 2026-11-20 (MAKE export boundary tightened)

- MAKE commit `56897fc` excludes the unused owner mapping and
  `domains/sector_research/maintenance` from the public source manifest. An
  added regression verifies both paths remain excluded. The focused synthetic
  exporter suite now passes 8 tests.
- Re-running the fail-closed exporter with the same six-rule local policy scans
  172 files and blocks on 21 files / 56 matches, down from 26 / 135. The
  excluded owner/maintenance markers no longer appear; the remaining findings
  concern private issue IDs, organization and regional defaults, and company
  examples in selected source. No archive was written. Error-report SHA-256:
  `5cde7f78cc01ba0c089966aa9f2c9c392ffa2944757b457dae8abe6b5010a0e9`.
- Remaining source cannot be made universal by adding more exclusions alone
  without removing regional behavior. Q-PUB-01 must define which region values
  are public generic contracts and which move to external/private configuration.
  No files were pushed or published.


## Continuation checkpoint — 2026-11-20 (MAKE source-reference minimization)

- Removed private Linear issue IDs from eight selected MAKE module docstrings;
  these were attribution comments only. The changed Python files parse, and no
  runtime behavior changed. At MAKE commit
  `05ff2ab5380c24315e99666dd5e68b62371b4201`, the refreshed eight-rule local
  identifier scan still scans 172 files and blocks on 15 files / 56 matches. It
  no longer finds private issue IDs. Latest blocked-report SHA-256 is
  `b25193601fffbbd7f8e117f6d8cbfe3fd04e6f8352b011a9d65a3dd50adfd204`; no
  archive was written.
- The scan specifically identifies old contact addresses and chat destinations
  in regional operations code as well as private organization references and
  regional/company defaults. Those paths are imported by regional desk health
  and operator code, so excluding them alone could break that adapter.
  Generalizing them requires the Q-PUB-01 boundary and the NA Research Systems
  issue for runtime changes.


## Continuation checkpoint — 2026-11-20 (WORK package and public-code review)

- Autos' exact-package deployer previewed both WORK-owned code packages from
  WORK commit `7fa08cfbcc4af48cd401e6f2d2e9d8018b23a81a`: Tasktivity (7 files,
  payload SHA-256 `90ae139a6fe3914a6d49444da1a6979b45816cdf7bc31050c5201b801a66f97f`)
  and its sync adapter (2 files, payload SHA-256
  `0a9dc7fb4b89aa83e69094415449426c1354ed47bd81d5ee0f48659bdee93a7f`). Both
  were `applied: false`; no installation paths were created. Evidence is
  `/example/home/main-disk-work/scratch/work-package-preview/preview.json` (SHA-256
  `ffafb25520a98614e2713b5fb67f77e511cebc10c21bc8a41621753138ddeaea`).
- A read-only review scan over candidate WORK public code surfaces (15 tracked
  files under `services/`, `bin/`, `scripts/` plus two top-level docs) found
  no configured private markers in code; the markers occur only in `README.md`
  and `OPERATOR-START-HERE.md`. The candidate must omit those current private
  docs and the private handoff. The exact report is
  `/example/home/main-disk-work/scratch/work-public-copy-review/scan.json` (SHA-256
  `4d4d2fa347d4d49b0e0136f9167820249e0c303f3e4ab17292bf07a5562613a0`). This
  is a targeted screen, not a complete WORK repository or history audit.
- Next independent step: define a small WORK public-copy manifest that includes
  only reviewed code and a fresh universal README, then preview it through the
  fail-closed exporter. Operations source transfer and company data remain
  excluded; no repo copy or remote action occurred.


## Continuation checkpoint — 2026-11-20 (WORK Tasktivity source archive)

- Added a WORK-local public export manifest for the Tasktivity service, its
  one-shot Operations sync adapter, their command wrappers, package inventory,
  and a fresh generic README. The boundary is explicitly a code package, not
  the complete WORK repository; Operations source transfer, operator records,
  stores, tests and private handoff remain outside it. WORK commits
  `04af846` and `af5742f` define the package and remove one private-path marker
  caught by the fail-closed scanner.
- MAKE's committed exporter at `05ff2ab` scanned 12 selected files using the
  external eight-rule private-identifier policy. It found no built-in or
  configured markers and produced a deterministic scratch archive with SHA-256
  `a98d2a1d6cea21e8c3a585f6a4797d2da631309a446417c40e5ac5a8954f99b5` from
  WORK source commit `af5742f6693e9dbfb0b92175c035470a3847c94e`. The report is
  `/example/home/main-disk-work/scratch/work-public-copy-review/export-report-af5742f.json`
  (SHA-256 `e101acfb926f31499ac58d37412556ee7068d16757e1f2683f90bcbdb0d043d8`).
- Archive inspection found exactly 12 paths: the 7 Tasktivity Python modules,
  two command wrappers, package inventory, manifest and generic README. The
  static smoke parsed 7 Python files and checked 2 declared commands without
  network use, persistent writes, or runtime invocation; report SHA-256 is
  `fb444b5cfca1bafa26889504a0510205da3f81bb63b1f68950e0adc4ba315ef4`.
  Archive and reports remain under `/example/home/main-disk-work/scratch/`.
- This is bounded package evidence, not a complete WORK history scrub or
  stranger-ready public repository. Operations service source, first-run
  onboarding/authentication, repository history review, and owner resolution
  for the complete public boundary remain open. Nothing was pushed, published,
  installed, or started.
- Next: continue independent implementation/evidence slices in Stream/Mach,
  Tasktivity/Operations contracts, and MAKE. Keep the shared-Bay hash-binding
  repair gated on its required NA Research Systems issue; retain Q-PUB-01 for
  regional defaults and contact destinations that must be generalized before
  a complete MAKE public copy.


## Continuation checkpoint — 2026-11-20 (WORK archive entrypoint check)

- Extracted the 12-file Tasktivity-only archive into a fresh scratch directory
  and invoked its own `bin/tasktivity capabilities` and
  `bin/tasktivity-operations-sync --help` entrypoints. Both ran successfully
  from the extracted tree, without importing from the WORK checkout or
  requiring a store path. The capability response declares the Tasktivity
  protocol and operations; the adapter help exposes the explicit two-store
  sweep and requires `--apply` to submit handoffs.
- Captured output hashes:
  `capabilities-output.json` `21f1ede3a52116ca5c14f8f477b07822ad72833f53bcc94a2e6323feb1c77b69`;
  `sync-help.txt` `9f0a5b5cc6902b52e175e44598e42c9ed63fee70afaf51632ae543f2aa680611`.
  No SQLite/database or bytecode files were created. Extraction and output stay
  under `/example/home/main-disk-work/scratch/work-public-copy-review/extracted-af5742f/`.
- This confirms code-package closure and its two declared command surfaces for
  the exact archive hash above. It does not qualify task mutations, outbox
  delivery against live Operations, onboarding/authentication, public Git
  history, or the complete stranger setup. No installation, service start,
  publication or remote repository action occurred.
- Next independent work remains Stream/Mach and system contracts. Provider
  timestamp/query retention choices and the MAKE shared-Bay runtime repair are
  still blocked by recorded owner/privacy or Linear issue dependencies.


## Continuation checkpoint — 2026-11-20 (WORK reachable-history marker scan)

- Scanned every reachable WORK commit at source head
  `fa0f143bd9ff25a9d230ec094b297964ebb472ee`: 192 commits, 1,148 reachable
  objects, including 482 unique UTF-8 blobs and all reachable commit messages.
  The scan used the same external eight-rule private-identifier policy as the
  Tasktivity archive scan plus the exporter's built-in path/key/token rules.
  It records rule counts and object/path samples, never matched values.
- The full history contains extensive private markers: 1,350 private issue-ID
  matches, 1,018 private-organization matches, 1,768 private local-path matches,
  476 regional-context matches and 36 company-example matches in blob content;
  commit messages also match private issue, organization and regional rules.
  These are pattern-hit counts (not deduplicated incidents and not a final
  content classification), but they conclusively rule out copying the current
  WORK commit history to a public repository without a reviewed clean-history
  method.
- Full local report:
  `/example/home/main-disk-work/scratch/work-public-copy-review/history-scan.json`
  (SHA-256 `68b55b80abee7d0828c7a4ceefc8117f8aa372608115c14c536a9c4e77c7565d`).
  The already-reviewed Tasktivity archive remains a distinct 12-file
  code-only artifact with no current-tree findings; it does not sanitize or
  authorize publication of the full WORK repository.
- No history was rewritten and no repository was created, pushed or published.
  Next public-copy preparation needs an owner-reviewed choice of a new clean
  history assembled from explicit public manifests, then a complete current
  tree and history scan of each repository before any separately approved
  remote action.


## Continuation checkpoint — 2026-11-20 (MAKE reachable-history marker scan)

- Scanned every reachable MAKE commit at head
  `05ff2ab5380c24315e99666dd5e68b62371b4201`: 144 commits, 1,851 reachable
  objects, including 1,129 unique UTF-8 blobs and commit messages. The same
  external eight-rule policy and exporter built-in path/key/token rules were
  used. No matched values were included in the report.
- The scan found private-history markers: 494 issue-ID, 785 organization,
  1,983 regional-context, 376 company-example, 551 owner-name and 146
  email-address matches in blobs, with private issue/org/contact/owner
  markers also present in commit messages. Pattern counts overlap and require
  human classification; regardless, the current MAKE history must not be
  copied to a public remote unchanged.
- Full report:
  `/example/home/main-disk-work/scratch/make-public-export-55f6a3d/history-scan.json`
  (SHA-256 `102ae141a9a1a88b8a3dc5e620c4fe14df034ea76b3c326913277ab4df4e0c4d`).
  The source-only exporter’s clean-history archive is not a full repository
  audit; current MAKE runtime remains separately blocked on Q-PUB-01 and the
  NA Research Systems issue.
- Both WORK and MAKE now have evidence that full-history copies require a
  reviewed, explicit-manifest clean-history process. No repository was
  created, history rewritten, pushed or published.


## Continuation checkpoint — 2026-11-20 (remaining core repository histories)

- Applied the same read-only marker scan to every commit reachable from local
  refs in the main-disk Mach, Autos and Workwarrior checkouts. Combined report:
  `/example/home/main-disk-work/scratch/work-public-copy-review/core-history-scans.json`
  (SHA-256 `ba8d4d6bb7f576a8e1d191b0c1d268342830d480144c0b411bb2d00bb078bc7e`).
- Mach head `cd2c693` covers 75 local-ref commits and 432 UTF-8 blobs; it has
  private path, issue, organization and contact-marker hits. Autos head
  `4cd95f9` covers 36 commits and 110 UTF-8 blobs; it has private-data-path,
  issue, organization, region and contact hits. Its sole private-key pattern
  match is a synthetic key delimiter in `tests/test_dispatch.py`, not a real
  key. Workwarrior head `2595ffc` covers 188 commits and 2,304 UTF-8 blobs;
  private path and owner/contact markers occur in history. Pattern counts and
  exact rule totals are in the report; matched values are not stored.
- The scan skipped 18 binary Mach blobs and 80 binary Workwarrior blobs. It
  covers locally reachable refs, not refs unavailable from a remote. The
  results are a targeted marker screen, not a complete secret audit or human
  content review. They are sufficient to reject copying any of these local
  histories unchanged. WORK and MAKE history findings are in the preceding
  checkpoints.
- Public-copy preparation should now use one common method: build each public
  source from an explicit reviewed allowlist into a new history, scan text and
  binary payloads plus commit metadata, then retain the exact archive and
  review report for the owner's per-repository approval. No history was
  rewritten, no repository created, and no remote action occurred.


## Continuation checkpoint — 2026-11-20 (WORK export-boundary regression)

- Added `tests/test_public_export_manifest.py` to keep WORK's public allowlist
  scoped to Tasktivity source, its two declared command wrappers, the package
  inventory and generic public README. The test also guards that private
  handoff and test paths are outside the selected surface. It is a WORK-local
  regression, excluded from the public archive.
- `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest tests.test_public_export_manifest`
  passed both cases. WORK commit `8f042c9`; no database, runtime, or external
  repository action occurred.
- The exact archive and its scan/entrypoint evidence remain tied to source
  commit `af5742f`; this later test-only commit is not part of the already
  generated archive. Regenerate and rescan from a reviewed commit before any
  later public copy. Next: continue independent Stream/Mach and service work;
  public-history review remains gated by a clean-history build and owner
  approval.


## Continuation checkpoint — 2026-11-20 (Reusable public-history scanner)

- WORK commit `cb0c468` adds `scripts/public_history_scan.py` and its usage
  contract. Unlike the earlier one-off passes, it scans `HEAD` plus local refs,
  text blobs, commit/tag objects (including author/committer metadata and
  messages), changed paths and ref names. Private identifier expressions stay
  outside each repo. Findings contain rule/count/object/path metadata but no
  matched file content; the report is written with mode 0600 outside the repo,
  refuses overwrite, and the CLI prints summary counts only. Binary, oversized,
  metadata or non-UTF-8 path skips make coverage incomplete and return nonzero.
- Six focused synthetic WORK tests pass with resource warnings treated as
  errors: three history-scanner cases, two export-manifest cases and one CLI
  private-report case. The scanner test covers a marker in a deleted historical
  blob, author/commit text, tag metadata, path/ref names, binary and size-bound
  coverage. No user data or provider was read.
- Re-ran the exact scanner over the five core local repositories. Reports are
  owner-only scratch files under
  `/example/home/main-disk-work/scratch/work-public-copy-review/reports/`:

  | Repository | Source head | Finding records | Coverage | Report SHA-256 |
  |---|---|---:|---|---|
  | WORK | `cb0c468` | 1,571 | Complete text/metadata screen | `62af5e8b374ec9a2320de7a6650d8c83dfd18c8074c6f4b6d99dcceab1ad3912` |
  | MAKE | `05ff2ab` | 1,017 | Complete text/metadata screen | `bcd3ae4597f2859dca206bf8cb6fb60b0a4d45541b94f74ce9ce4ec926d121a3` |
  | Mach | `cd2c693` | 166 | Incomplete: 18 binary blobs | `d6c6bb05b5d137730c3028296fbde2388f45001cf0fe9713584aacdbaccb452d` |
  | Autos | `4cd95f9` | 256 | Complete text/metadata screen; private-key delimiter is synthetic test input | `85db77502c37ed5161779961e1a278c67f46de4a25b2bce68f68640f8a4d0020` |
  | Workwarrior | `2595ffc` | 682 | Incomplete: 80 binary blobs | `b67eaa4fd0954e73af54d79acfae46733b42ad1f1eca5d685cdba993793254da` |

- Finding-record totals are not unique incidents; rule matches overlap, and
  each report needs review. WORK/MAKE scans confirm private history; Mach and
  Workwarrior also need separate binary review. Autos' single key-pattern hit
  is the synthetic `tests/test_dispatch.py` delimiter already inspected, not a
  real credential. These are local-ref marker screens, not complete secret or
  meaning audits and not publication approvals.
- The prior WORK and MAKE history reports remain useful but are superseded for
  coverage by this scanner run; new reports include author/committer metadata,
  tags, changed paths and refs. A reviewed public-copy build must still use an
  explicit allowlist and a fresh history, then repeat this scan on the actual
  candidate and review binaries. No repo was created, no history rewritten,
  and no remote action occurred.


## Continuation checkpoint — 2026-11-20 (History scanner safety follow-up)

- WORK commit `38a6111` bounds tree-object draining so large trees are not
  buffered in memory, and adds CLI regression checks that reports cannot
  overwrite or land inside the scanned repository. Six focused history/export
  tests still pass with `ResourceWarning` treated as an error.
- Re-ran the committed scanner across all five main-disk core checkouts. The
  reports are owner-only (`0600`) under
  `/example/home/main-disk-work/scratch/work-public-copy-review/reports-v3/`:

  | Repository | Scanned source head | Finding records | Coverage | Report SHA-256 |
  |---|---|---:|---|---|
  | WORK | `38a6111` | 1,576 | Complete text/metadata screen | `dd7486ee84a9fed47d5e020f91ec3de0fb65fbf480a8a82caa9fbf6afd84f2c3` |
  | MAKE | `05ff2ab` | 1,017 | Complete text/metadata screen | `bcd3ae4597f2859dca206bf8cb6fb60b0a4d45541b94f74ce9ce4ec926d121a3` |
  | Mach | `cd2c693` | 166 | Incomplete: 18 binary blobs | `d6c6bb05b5d137730c3028296fbde2388f45001cf0fe9713584aacdbaccb452d` |
  | Autos | `4cd95f9` | 256 | Complete; one private-key delimiter is synthetic test input | `85db77502c37ed5161779961e1a278c67f46de4a25b2bce68f68640f8a4d0020` |
  | Workwarrior | `2595ffc` | 682 | Incomplete: 80 binary blobs | `b67eaa4fd0954e73af54d79acfae46733b42ad1f1eca5d685cdba993793254da` |

- All five scans still return review-required. Refreshed reports confirm the
  previously recorded blockers; exact file/ref findings remain private in the
  0600 reports. The counts are matching records, not distinct incidents. The
  binary review for Mach and Workwarrior, human classification of all marker
  hits, and owner approval of new clean-history copies remain outstanding.
- This scanner is now a reusable system tool, but a marker-clean scan still
  cannot authorize publication or replace full source/history review. No remote
  operation or source history rewrite occurred.


## Continuation checkpoint — 2026-11-20 (MAKE fetch and harness timing map)

- Added [the MAKE Stream event map](make-stream-event-map.md), sourced from MAKE
  `05ff2ab`. It separates runner phase wall timestamps, whole-shard monotonic
  elapsed time, unused provider-process duration, source-level gather totals,
  actual fetcher controls/retries, manual harness journal events, and the
  Operations projection. It documents that none of these measures establishes
  attention or semantic understanding.
- Found one concrete timestamp defect: `runner._phases` passes `plan.started` to
  `gather.gather_all`; `gather_source` writes its `now` argument to candidate
  `fetched_at`. Therefore the field is the run start, not the page fetch time.
  The fetcher also does not expose per-request/retry timestamps to the run
  record or bridge. Separately, `_run_shard` calculates an elapsed shard value
  around preparation, slot wait, adapter work and retries while dropping the
  adapter's independent `AdapterResult.seconds`.
- The document specifies a bounded post-issue implementation sequence: correct
  `fetched_at` or omit it, preserve provider duration separately, add fetch
  attempt/result/retry observations with dual clock basis, and test replay and
  no-content handling. It does not add query text to the event schema. The
  existing bridge copies a reserved request into an Operations observation;
  Q-AB-05 must resolve exact query/request retention before that projection is
  enabled for content-bearing requests.
- Reviewed MAKE source file hashes and exact code paths are in the map. No MAKE
  runtime code or records were changed because the required NA Research Systems
  Linear issue is still the gate. Next independent work remains in WORK,
  Tasktivity, Autos or Mach.


## Continuation checkpoint — 2026-11-20 (WORK service regression suite)

- Ran the complete WORK synthetic unittest suite at commit `2ec88cb`:
  `PYTHONDONTWRITEBYTECODE=1 python3 -W error::ResourceWarning -m unittest discover -s tests`.
  All 33 tests passed in 3.608 seconds. The suite includes Tasktivity service,
  sync and BASICS contracts, repository/package checks, the public export
  manifest guard, and the public-history scanner safeguards. It writes no
  bytecode and uses isolated temporary fixtures; no live service, store,
  network endpoint or provider was invoked.
- This verifies the current WORK code/tests, but does not qualify Operations'
  standalone source in Workwarrior, live Operations handoff, MAKE's gated
  runtime instrumentation, or Autos installation. Next: continue an independent
  source-backed service slice and keep the named approvals/owner decisions in
  the open-question register.


## Continuation checkpoint — 2026-11-20 (Mach Stream regression refresh)

- Re-ran the Mach source copy's focused provider/run-record suite at commit
  `cd2c69331f9d03ba5a606a045d39ea47f8b066d2`:
  `PYTHONDONTWRITEBYTECODE=1 python3 -W error::ResourceWarning -m unittest tests.test_run_records`.
  All 17 tests passed in 1.138 seconds. The suite uses synthetic provider
  records and fake subprocesses; no provider CLI was started.
- Coverage includes minimized event payloads, stable event IDs, unknown/missing
  provider metadata, malformed lines, recorder-unavailable status, provider
  timestamp boundary handling, process launch/exit timing, transcript caps and
  concurrent local appends. It does not establish provider-version schema
  compatibility or per-event arrival timestamps. The fixture-coverage document
  remains the next Stream contract; actual provider use is not authorized by
  this test evidence.


## Continuation checkpoint — 2026-11-20 (Operations source qualification refresh)

- Re-ran the Workwarrior Operations qualification against source commit
  `2595ffc013514f6f85c2cce6fac4c49b23868acf`: 22 Python Operations tests,
  `bin/operations-service capabilities`, and all five `test-operations.bats`
  cases passed. The Python tests use isolated temporary stores; BATS isolates
  HOME and invokes only the source entrypoints. No installed profile, external
  Operations store, service, network connection or schedule was used.
- This refresh confirms the recorded local Operations package contract at that
  source revision; it does not complete the owner-gated WORK source transfer,
  qualify a live handoff, or authorize Autos installation/pinning. The next
  available work is another independent local contract/qualification slice.


## Continuation checkpoint — 2026-11-20 (Mach provider output timing span)

- Mach now records a bounded, content-free stdout receipt summary on structured
  provider process-completion events: first/last collector-observed UTC times,
  monotonic offsets from process start, read-segment count, and
  `observed_text_bytes_utf8` after text decoding/newline normalization (not raw
  wire bytes; Mach commit `9209796`).
  This records the actual subprocess reader span without retaining line text or
  expanding provider-event payloads. Commit `9be5dadccf84b09ddccee4d71ac5e5fcaf57e3a0`.
- The focused `test_run_records` suite passes all 18 cases in 0.896 seconds with
  `ResourceWarning` treated as an error. Synthetic subprocess coverage verifies
  two separated output segments, content-free summary fields, and propagation
  into the process completion event. A capture-cap case confirms decoded-text byte
  totals continue beyond the retained parse buffer while the event summary
  retains no output text (test follow-up `11f72a3`). Three changed Python files
  also parse via AST and `git diff --check` passes. No provider CLI ran.
- Limits: each segment is a reader chunk and can be part of an oversized line;
  this is not a provider event count. Individual provider event `recorded_at`
  values still reflect post-process parsing, and the aggregate span cannot show
  pauses, focus, task direction, or useful progress. Provider adapters remain
  provisional pending versioned sanitized fixtures.
- MAKE's architecture contract now records this same pipe-receipt span and
  explicitly distinguishes it from provider event timing or pause detection
  (MAKE documentation commit `7ac3487`). No MAKE runtime code changed.
- Continue the next unblocked WORK/MAKE/Stream slice; runtime changes stay behind
  the recorded Linear and owner-decision gates. No provider, service or install
  was activated.


## Continuation checkpoint — 2026-11-20 (Autos source-pin divergence audit)

- Read the packaged `autos/systems/example-region-assembly.json` from Autos
  `operations-install` commit `a3eb31f` and compared four configured source pins
  with the corresponding main-disk source heads. Local ancestry reports MAKE
  `9073594` → `05ff2ab` (114 commits after pin), WORK `faa4873` → `c9cda35`
  (204), Workwarrior `400ca12` → `2595ffc` (5), and Mach `b3565dc` → `11f72a3`
  (47). The numbers count commits in these local checkouts; they do not prove
  that the destination revisions are fetchable from GitHub or suitable public
  copies.
- No manifest pins changed. Each target includes local commits that have not
  been pushed; pinning those directly could make a clean install fail. WORK's
  Operations source-transfer choice Q-OP-01 also explicitly gates changing the
  Operations pin. Next safe sequence is approved clean-source preparation,
  authorized publication of the selected source revisions, then a fresh Autos
  plan against verified fetchable hashes. No remote refs, installs or services
  were touched.


## Continuation checkpoint — 2026-11-20 (current core-history screens)

- Refreshed WORK, MAKE, and Mach reachable-history marker scans after their
  recent local commits using the same external private-identifier policy.
  Reports are under `/example/home/main-disk-work/scratch/work-public-copy-review/reports-v4/`,
  in a mode-0700 directory with mode-0600 files; no matched content is present.
- WORK `a0eff33` is complete coverage but review-required: 1,691 marker
  findings, report SHA-256
  `7b55fce163f518043ced5a7d86b30bdd5d64d32b70d22d8c2fe5364e25aa8fd5`.
  MAKE `7ac3487` is complete coverage but review-required: 1,020 findings,
  report SHA-256
  `708f6cbaba2985c8d711b25c5311da9f006883c0615e0007d8855b4255445340`.
  Mach `11f72a3` is review-required with incomplete coverage: 168 marker
  findings and 18 binary blobs still need separate review; report SHA-256
  `1800b48e00e862381240a6e00f89072ab1d55a1fa50f75aea920fb59fee1c282`. A
  separate private signature-only inventory classified all 18 blobs as ZIP
  containers, but did not inspect their members or payloads; report SHA-256
  `ef2c92fb4ce70500d231572b52813ce67c8d589d81950daf1be5beae32c9f539`.
- These counts are marker matches, not distinct incidents or confirmed leaks.
  Human classification, Mach archive-member review or explicit binary
  exclusion, and reviewed file-level public manifests remain necessary. No
  archive, clean history, repository or remote was created or changed.


## Continuation checkpoint — 2026-11-20 (post-Stream contract history refresh)

- Re-scanned WORK `37c5e5f`, MAKE `f7dc67c`, and Mach `9209796` after the
  Stream byte-unit clarification. Owner-only reports are in
  `/example/home/main-disk-work/scratch/work-public-copy-review/reports-v5/`.
- WORK: complete coverage, review-required, 1,730 marker matches, SHA-256
  `8af03b0cd1f99c2efb58018c652b48e57515680edd84fb6204b246eddfb094a7`.
  MAKE: complete coverage, review-required, 1,023 marker matches, SHA-256
  `bc5e3435e17a56b30d23eb91b8c73be2cc69848c347c5985c398132397d3c7f5`.
  Mach: incomplete coverage, review-required, 169 marker matches and 18 ZIP
  blobs whose members remain unreviewed, SHA-256
  `9c34afc59668d55c7a2f0c7a1c69dedafe281822a03e0b819de1b58345f46fa9`.
- These are again marker matches, not distinct incidents or leak findings. The
  next scan should be made against the exact selected export heads after code
  and file manifests stop changing; this interim refresh is not publication
  clearance.


## Continuation checkpoint — 2026-11-20 (reusable source archive builder)

- Added `scripts/public_source_export.py` and its [usage/limits](public-source-export.md)
  as a WORK-owned cross-repository preparation utility. An external exact-commit
  manifest selects files; the external nonempty private-identifier policy and
  built-in credential/path checks scan only those committed files. Findings
  produce a private report and no archive. Successful output is a deterministic
  owner-only tar and report, created without overwrite. It excludes worktree
  edits, refuses selected symlinks/binary/non-UTF-8 files, and bounds source
  archives at 256 MiB/100,000 entries and selections at 50,000 files/128 MiB.
- Six synthetic exporter tests pass. They cover exact-commit selection,
  deterministic output, omission of unselected test material, marker refusal
  without matched-value disclosure, symlink refusal, content caps, no-overwrite
  and source-local destination refusal, plus CLI status/output behavior. The
  complete WORK unittest suite passes 39 tests in 3.800 seconds with bytecode
  disabled and `ResourceWarning` treated as an error.
- The utility has not yet been run with a real repository manifest and does not
  decide whether a selection is complete or universal, scrub history, or create
  a repo/remote. The Tasktivity-only package archive remains a separate package
  qualification. No test records or past-activity fixtures were included in
  any archive; this slice created none.
- Follow-up exercised the new CLI against the already-reviewed WORK
  Tasktivity-only file selection at commit `0a4ce4f`. The selection derives from
  the committed 12-path package manifest and was checked against both declared
  package inventories; zero tests were selected. The resulting 12-path archive
  had zero findings and SHA-256
  `a98d2a1d6cea21e8c3a585f6a4797d2da631309a446417c40e5ac5a8954f99b5`, exactly
  matching the earlier MAKE-exported package archive. Owner-only report SHA-256
  is `2732e6c56ce89a7a4768e31372bfddf213c2073b330ff157ce3f9d35de24a9d0`.
- Extracting that archive into scratch and running `tasktivity capabilities`
  and `tasktivity-operations-sync --help` under an isolated HOME succeeded.
  The extracted tree remained at 12 files; no store or bytecode was created.
  This verifies only the bounded Tasktivity package closure; the full WORK source
  manifest and history remain unreviewed, and the post-exporter WORK history
  screen must be refreshed before any selected release.


## Continuation checkpoint — 2026-11-20 (Autos/Mach package closure defect)

- A scratch-only reconstruction of Autos `operations-install` commit `a3eb31f`
  and Mach commit `9209796` confirmed the Mach recipe selects only
  `bin/mach`. Executing that one-file package with `--version` returned exit 0
  while writing a missing `lib/common.sh` error to stderr and printing
  `mach unknown`; the real launcher sources `lib/common.sh` before parsing
  global options and reads `VERSION` from the Mach root. Autos' install smoke
  currently discards stdout and treats exit 0 as success, so this broken
  selection could pass its `--apply` preflight.
- No deployment was applied and no installed path was touched. Mach tracks 145
  files, including runtime code, generic flows, config examples, Example Region-named
  templates, tests and other documentation. Selecting the entire repository
  would therefore be an unsafe shortcut; a reviewed package boundary must
  explicitly identify the functional runtime closure and any generic resources.
- Open decision Q-AU-01 records that package boundary. Once resolved, implement
  a committed Mach package manifest and strengthen Autos smoke validation to
  check expected version output and reject unexpected stderr, then extract the
  exact package and exercise representative read-only commands from an isolated
  HOME. Until then, do not apply Mach deployments. Continue with independent
  system slices; no service, install, provider or remote was used here.


## Continuation checkpoint — 2026-11-20 (shared-Bay hash repair)

- The required Linear issue exists as LEGACY-357. MAKE commit `49dd71d` fixes the
  proposal hash binding: `pipeline.bound()` verifies the exact manifest bytes
  against the native Join record, so Bay membership and review events now use
  the native record hash rather than an absent self-hash inside the manifest.
- A regression creates an accepted synthetic Join and Bay, plans/applies
  `join.attached`, and plans `join.review-observed`; both bind the exact native
  proposal hash. The new case, existing isolated-Bay stage/replay/edition case
  and Bay event-core cases pass from a scratch copy. No research records or live
  stores were read or changed.
- The complete scratch MAKE suite ran 128 tests and has two independently
  reproduced failures outside this patch: digest-age expectation (expected 10,
  observed 16 days) and module-ownership inventory (12 current files absent
  from its manifest). The warning from an existing unclosed fixture file is
  also recorded in the test output; none of these are Bay failures.
- Remaining LEGACY-357 evidence includes pending-member attachment, issue-item
  decision through package generation/rebuild, successful-operation timing,
  proposal adjustment/rerun lineage and cross-Join composition. Continue those
  separately; no deploy, service, live Bay or publication was used.


## Continuation checkpoint — 2026-11-20 (Bay issue-package lifecycle)

- MAKE commits `0bd09c0` and `c6e9b5b` complete the first package-decision slice
  under LEGACY-357. `issue_packages` now consumes the verified native proposal hash
  and imports its record loader; synthetic coverage applies pending membership,
  generates a package from an accepted/staged Join, applies one item-level
  `include`, and rebuilds a second package whose newsletter draft contains the
  selected item. This is an invented test fixture only.
- The latest Bay-specific scratch set runs 9 tests across Bay edition, event
  journal and issue-package projection modules. The full MAKE suite has not
  been rerun after these fixes; its previous 128-test run had the two separate
  reproduced failures listed above. No full suite pass is claimed.
- Remaining LEGACY-357 slices: record timing for successful Bay operations,
  qualify proposal adjustment and full rerun lineage, then test cross-Join
  issue composition. Existing Make package issue-decision/rebuild path now has
  end-to-end evidence. No live Bay, service, install, remote or publication was
  used.


## Continuation checkpoint — 2026-11-20 (MAKE integrity checks recovered)

- MAKE commit `3b37898` assigns owner/role entries to all 13 files missing from
  `services/ownership.json`. Its targeted ownership test now passes.
- MAKE commit `d33b8d3` passes an injected `today` value consistently through
  digest queue-age and backpressure calculations under existing Linear issue
  LEGACY-180. The complete `tests.test_digest` module passes in scratch.
- A combined scratch qualification of Bay edition, Bay event, issue-package
  projection, ownership and digest tests passes 14 tests in 24.968 seconds with
  `ResourceWarning` treated as an error. The previous full MAKE suite had 128
  tests and these two failures; it was not rerun after their fixes, so the
  full-suite status remains unverified.
- Next unblocked system slice remains MAKE Bay operation timing and proposal
  adjustment/rerun/cross-Join qualification. No real research records, live
  service, install, remote, publication or Operator UI was used.


## Continuation checkpoint — 2026-11-20 (system architecture freeflow refresh)

- Audited `~/Downloads/assembly-system-freeflow-1.jpg` against WORK service
  boundaries, MAKE's lifecycle map and MAKE's service README. The original is
  still a useful vertical strategic metaphor: context and demand flow through
  bounded work, review, durable stores, Bays and readable outputs. Its main
  correction is to distinguish service ownership and decision authority rather
  than imply one linear pipeline.
- Added [the refreshed vertical architecture view](assemble-architecture-freeflow-v2.md)
  with current/partial/planned/open/parked markers, service boundaries, each
  native review gate, artifact narratives, Stream/Operations evidence, BASICS
  selection, privacy boundary, optional adapters and unresolved Operator and
  publication targets. This is documentation only; no UI or service was changed.
- Next implementation slice remains MAKE Bay operation timing, then proposal
  adjustment/rerun lineage and cross-Join package qualification. Full MAKE suite
  remains unverified after the 14-test focused pass. No live stores, install,
  remote, publication or test records were used.


## Continuation checkpoint — 2026-11-20 (Bay timing semantics)

- Reviewed MAKE's existing Bay projection. It already derives time in each
  native Join review state from hash-chained event `recorded_at` boundaries;
  that is elapsed wall-clock observation, never agent/operator active time.
- Found and fixed a projection defect: after `bay.closed`, open review-state
  durations kept growing every time the projection was read. MAKE now freezes
  those durations at the close event's recorded timestamp and reports the
  explicit `recorded_at_wall_clock_not_active_time` basis. The event's separate
  `occurred_at` remains the user/provider occurrence time.
- Updated MAKE's event-log contract to state the measurement and its limit.
  No tests were added or run in this documentation/code slice; full and focused
  MAKE qualification status remains as recorded above. Both repository diff
  checks are clean.
- Successful operation execution duration remains a separate open contract:
  current success events mark completion but do not consistently persist an
  operation-start event. The [Bay history proposal](bay-package-history-and-telemetry-proposal.md)
  now assigns attempt/outcome authority to Operations and same-process monotonic
  measurement to Stream/command observation. Bay success events link those
  records rather than duplicating a second Bay start/end log. Do not infer
  duration from API call time or agent narration.
- Read-only review of proposal adjustment and rerun lineage found existing
  validation for exact source/output proposal hashes, same accepted digest,
  Dispatch/request lineage, changed-row paths, active Bay membership, and
  distinct verified replacement Dispatch hashes. Cross-Join grouping remains a
  package composition qualification item; the package candidate path groups
  duplicates only by its declared content-hash rule. No further code change was
  made in this review.
- Next: continue with MAKE question-bank hygiene/refinement as an independent
  slice. Bay adjustment/rerun and cross-Join end-to-end evidence remain to be
  qualified on synthetic data; no tests were added or run in this slice.


## Continuation checkpoint — 2026-11-20 (question-bank hygiene refresh boundary)

- Read-only audit of MAKE `question_bank.py`, `question_context.py`, and their
  contracts confirms the current hygiene report is derived and read-only: it
  finds duplicates, cadence and routing coverage, but runs only on demand and
  does not yet report review-state distribution, age, stale guidance, ownership
  conflicts or queue pressure. Compact hash-linked adjustment context and
  exact-revision candidate-question links already exist; neither writes
  question content or grants review approval.
- Added Q-AB-12 for the unresolved refresh/retention policy. Recommended design
  is event-triggered snapshots after native question changes plus a low-rate
  reconciliation, with exact source hashes and no automatic edits. This is
  recorded for the next owner decision; no schedule or writer was enabled.
- Q-AB-01 still blocks universal company/product/project bank ownership and
  reuse rules. Continue with independent provider/Mach and MAKE contract work
  while keeping bank-scope implementation gated. No records, UI or test data
  were used.


## Continuation checkpoint — 2026-11-20 (provider coverage evidence alignment)

- Reconciled the provider fixture coverage plan with the latest existing Mach
  evidence: local source is at `9209796`; the latest recorded focused run passed
  18 `test_run_records` cases through `11f72a3`, covering output-span measurement
  through the capture cap. No provider CLI was invoked. The plan had still said
  17 tests and stopped at `cd2c693`; it now points to the later run while
  distinguishing synthetic qualification from provider-version compatibility.
- Provider adapters remain provisional until sanitized versioned provider
  captures are qualified. Continue with the question-bank refresh contract and
  non-UI Stream/Mach integration; no test was run in this documentation update.


## Continuation checkpoint — 2026-11-20 (alternate Operator purpose evidence)

- Read the preserved MAKE operator-workspace proposal, preparation contract,
  Autos organ manifest and Example Host A inventory. They document the alternate Blue
  branch as a Preparation Bundles/planning surface for bundle composition,
  nested commentary, shared question review and proposed work. It is labelled
  an alternate and is excluded from the repaired current Autos default plan.
- The available records do not prove that this is the same empty Operator site
  the owner recalled. Updated the architecture view and Autos setup proposal to
  state the documented purpose while retaining that identity uncertainty. No
  site code or UI was changed; UI work remains parked.


## Continuation checkpoint — 2026-11-20 (Cursor activity identity gap)

- Source review of Mach `cursor_events` and its existing synthetic fixture found
  a lifecycle loss: when two different `tool_call.started` records reuse one
  `call_id`, the provider adapter overwrites the earlier pending map entry and
  emits identical `event_id` values. A later completion pairs only with the
  last start; the first start is neither completed nor reported incomplete.
- Mach now assigns each occurrence a deterministic per-run ordinal, emits an
  incomplete outcome for an active occurrence superseded by reused ID, and
  binds the later completion to the latest occurrence. Exact transcript replay
  preserves the occurrence IDs; no tool arguments are stored.
- Static Python AST parsing and `git diff --check` passed. Tests were not run,
  so the existing collision fixture still needs assertions for the full
  lifecycle before Cursor qualification. Provider adapters remain provisional.
  No provider process, service or UI was used.
- Next: continue with independent question-bank/BASICS or common-narrative work;
  keep MAKE's gated shared-Bay Join changes parked and return to Stream fixtures
  when test execution is authorized.


## Continuation checkpoint — 2026-11-20 (BASICS selection field boundary)

- Tightened `assemble-basics-selection/v1` validation to reject undeclared
  top-level fields and extras in its pinned-standard and `selected_by` objects.
  This keeps durable Tasktivity references within the documented, hashable
  contract and prevents unrelated fields from being persisted through this
  extension point.
- Python AST parsing and `git diff --check` passed. Tests were not run, so the
  BASICS contract remains unqualified at this revision. Q-BS-01 still governs
  who may select or change modes; this validation change does not alter that
  authority boundary.
- Next: inspect the common narrative output contract for implementation work
  that does not depend on Operator UI, public release, live MAKE, or owner-only
  selection authority.


## Continuation checkpoint — 2026-11-20 (opaque Cursor activity identity)

- Mach `b7b65a0` now derives Cursor activity references from a short SHA-256
  prefix of the provider call ID plus its per-run occurrence number. The raw
  call ID is needed only in memory for event pairing; persisted `activity_ref`
  and `event_id` no longer expose or normalize it.
- AST parsing and diff checks passed. No tests or providers were run; exact
  replay, collision, and lifecycle behavior still need the planned synthetic
  assertions and authorized qualification. WORK's fixture contract now records
  that limit.


## Continuation checkpoint — 2026-11-20 (narrative relation field audit)

- Compared MAKE `assembly/narratives.py` and `assembly/exports.py` directly with
  the narrative contract draft and WORK's lifecycle map. The implemented
  execution/return/digest narratives match the planned first vertical slice and
  bind their source hashes. One exact mismatch remains: `related_artifacts`
  carries path, media type, role, hash and byte count, but not the typed
  `relation` field required by the draft. The current values remain readable and
  discoverable by role, but consumers cannot distinguish evidence from other
  relationships from machine-readable relation metadata alone.
- Recorded the mismatch in the [MAKE artifact lifecycle map](make-artifact-lifecycle-map.md).
  MAKE's `AGENTS.md` requires tests-first changes and says no new testing is
  requested; therefore the code change must wait for authorization to add/run a
  regression test. Next: continue independent WORK/Tasktivity or Stream slices,
  then return to this exact contract gap when qualification is authorized.


## Continuation checkpoint — 2026-11-20 (Tasktivity revision token validation)

- Tasktivity accepted Python booleans as revision numbers because `bool` is an
  `int` subclass. A request with `expected_revision: true` could match revision
  1 for task revision, authorization or Operations suggestion routes; the same
  issue affected the optional stale-suggestion review revision. The service now
  requires an exact positive integer on all revision-bound routes and also
  rejects non-string dispositions before vocabulary lookup.
- Python AST parsing and `git diff --check` passed. Tests were not run, so this
  behavior is not test-qualified. Continue with another service-boundary audit;
  MAKE's narrative relation field remains parked under its tests-first gate.


## Continuation checkpoint — 2026-11-20 (Tasktivity actor envelope)

- The shared Tasktivity actor validator previously accepted undeclared actor
  fields and surrounding whitespace, while some mutation receipts and review
  events retained the caller's raw object. It now accepts exactly `kind` and
  bounded `id` text with no surrounding whitespace. This keeps all mutation
  paths aligned with the typed actor contract and prevents arbitrary fields
  being copied into durable event payloads.
- AST parsing and `git diff --check` passed. Tests were not run; the Tasktivity
  service remains unqualified at this revision. Continue with a bounded
  read-only audit of Tasktivity exports and recovery contracts.


## Continuation checkpoint — 2026-11-20 (checkpoint preview binding)

- Read-only review found a race after Tasktivity's second source check: a
  concurrent commit could arrive before the online SQLite backup, allowing a
  consistent but differently revised database to be created under the previewed
  plan. Checkpoint creation now compares the temporary backup's logical digest
  with the preview's logical digest before atomically linking the target. A
  mismatch removes the temporary image and asks for a new plan; it leaves the
  requested target absent.
- AST parsing and `git diff --check` passed. Tests were not run, so the race
  refusal path remains unqualified. Continue with the independent Tasktivity
  export/recovery audit; no store or checkpoint was created or touched.


## Continuation checkpoint — 2026-11-20 (Tasktivity malformed input guards)

- Audited the CLI's typed JSON entry points. Several vocabulary-membership
  checks could receive arrays/objects and raise uncaught `TypeError`; boolean
  page limits also passed integer comparisons. Added explicit string/object
  checks for actors, task origins/statuses, filters, mutations, suggestion
  decisions and page limits. Valid callers retain the same operation contract;
  malformed JSON values now receive the service's normal `TasktivityError`
  path.
- AST parsing and `git diff --check` passed. No tests were run, so malformed
  input behavior remains unqualified. Read-only review confirmed export starts
  one SQLite read transaction and checkpoint/restore verification compares
  database integrity, protocol, required tables, record counts and exact bytes.
  Continue with the next independent system gap.

- Follow-up boundary review found the CLI has an overall 8 MiB request cap,
  but Tasktivity text fields do not all have smaller service-level limits;
  Operations adapter text permits up to 1 MiB and direct suggestion
  `reason`/`uncertainty` values are not independently capped. Added Q-TS-01 with
  the affected fields and a compact-evidence recommendation. Do not silently
  narrow the existing v1 contract before the owner chooses per-field budgets.


## Continuation checkpoint — 2026-11-20 (Claude/Grok tool ID reuse)

- A source review found the same active-ID overwrite already fixed for Cursor in
  Mach's shared Messages-format Claude/Grok parser. Repeated active `tool_use`
  IDs used to overwrite the pending entry and could collapse event identity.
  Mach `19a7110` now keys correlation by session and raw call ID in memory,
  assigns deterministic occurrence ordinals, marks the superseded call
  incomplete, and persists only an opaque hash-based activity reference.
- Python AST parsing and `git diff --check` passed. Tests and provider commands
  were not run; the synthetic fixture does not assert the full reused-ID
  lifecycle, so Claude/Grok remain provisional. WORK's provider coverage plan
  records this exact missing assertion. Next: continue with an independent
  unblocked system contract while preserving this fixture qualification gap.


## Continuation checkpoint — 2026-11-20 (Codex item ID reuse)

- Mach source review found the same overwrite pattern in Codex's `pending`
  map. Mach `4b5e3ef` now keys pending items by thread and raw item ID in
  memory, assigns deterministic occurrence ordinals and opaque hash references,
  and closes an active prior item as incomplete when its ID is reused.
- Python AST parsing and `git diff --check` passed. Tests and provider commands
  were not run; the Codex fixture does not yet assert reuse, replay stability or
  completion pairing. WORK's provider plan records the exact limit. All four
  provider adapters remain provisional pending authorized fixture qualification.


## Continuation checkpoint — 2026-11-20 (Codex incomplete outcome preservation)

- Follow-up source review found `record_codex_event` normalized unknown outcome
  strings to `completed_outcome_unknown`, which erased the explicit incomplete
  reason for both stream-end calls and active-ID reuse. Mach `a7bd85b` now
  preserves `completion_not_observed_by_stream_end` and
  `superseded_by_reused_call_id` in the shared event envelope.
- AST parsing and `git diff --check` passed. No tests or providers were run; the
  preserved outcome cases need regression assertions in the authorized Stream
  qualification. Codex remains provisional.


## Continuation checkpoint — 2026-11-20 (Tasktivity install package closure)

- Rechecked the current WORK exact-package manifest against the live main-disk
  source. The Tasktivity service declares 7 files and its explicit sync adapter
  declares 2; every selected file exists. The local Autos `operations-install`
  feature copy has command recipes for both, reads their code-owned package
  declarations, and selects those exact files. The separate Autos `source`
  checkout does not yet contain the Tasktivity deployer changes, and no WORK
  public source/pin exists; package closure is present, but stranger installation
  is not yet available. No install or smoke was run. Remaining gate: approved
  public source copy and reviewed fetchable pins.


## Continuation checkpoint — 2026-11-20 (Cursor reused-ID fixture alignment)

- Updated Mach's existing synthetic provider cases for Cursor, Claude, Grok and
  Codex to match the repaired active-ID reuse contract: the superseded call is
  explicit and separate occurrences have distinct opaque activity references.
  Cursor additionally asserts unique event IDs. Updated the Stream provider
  coverage reference to distinguish these assertions from runtime qualification.
- This is a fixture change only; no tests or providers were run. Python AST and
  diff checks are the only checks for this slice. The focused synthetic provider
  suite remains the next Stream qualification step, followed by exact-version
  sanitized provider captures if owner-approved.


## Continuation checkpoint — 2026-11-20 (BASICS MAKE handoff guidance)

- Expanded the WORK BASICS agent reference with explicit behavior at MAKE intake,
  preparation, frozen Dispatch, execution/return, digest/Join, Bay and
  publication preparation. It now requires exact Tasktivity selection and
  standard hashes, forbids an inferred `off` when selection is absent, and keeps
  all native acceptance/release decisions outside BASICS.
- This closes the agent-guidance gap only. MAKE has not yet consumed Tasktivity
  selections, frozen them into Dispatches, or attached hash-bound assessments to
  returned artifacts; Q-BS-01 still governs agent authority to select or change
  modes. Next code slice needs test-first implementation and synthetic
  qualification.


## Continuation checkpoint — 2026-11-20 (MAKE synthetic packet fixtures)

- Replaced executable test dependencies on the captured W42/SI-001 packet set
  with generated fixture data using fictional entities and reserved test URLs.
  Packet stage, alias, capability, derived-entity, digest, facility, lineage,
  lifecycle, typed-mention and CLI tests now use a disposable review baseline;
  the Bay/edition workspace no longer copies research or intel rows from the
  repository. Overlay hardlink tests fingerprint only synthetic rows and force
  cross-device fallback with an injected `EXDEV` error. The packet golden
  assertion was removed; historical fixture files remain untouched and are
  outside executable test references.
- MAKE commit `651b29f` contains the test-only refactor. AST parsing passed for
  all 14 committed Python files, and `git show --check` passed. No unit tests
  or packet validators were run; focused synthetic qualification remains
  pending the owner's response to the previously requested test-run approval.
  The source-only exporter excludes `tests` paths; no test records were
  exported or published.
- Remaining audit note: `test_bay_edition.py` uses a fixed synthetic issue
  window (`2026-W42`) for its edition-range cases; it does not load a captured
  packet. Historical fixture files are retained locally and still require the
  planned public-copy/history boundary review before repository mirroring.
  Continue with independent Stream/Mach, narrative, question-bank, and BASICS
  work while test execution awaits approval.


## Continuation checkpoint — 2026-11-20 (opaque provider session identity)

- Mach had already hashed tool/item IDs and per-occurrence references, but
  Claude session IDs and Codex thread IDs still reached `data.session_id` and
  the session-initialized event's `activity_ref`. Mach `9b31d49` now persists
  deterministic provider-scoped opaque `session_ref` values for both fields;
  raw provider session IDs remain in parser memory only. The stale Cursor
  fixture expectation was also corrected to require hashed, replay-stable call
  references. The WORK coverage plan and MAKE observation contract now state
  this privacy boundary (WORK `52f2fc7`, MAKE `b516638`).
- Python AST parsing and diff checks passed before commit. No tests or provider
  commands ran, so runtime output and the refreshed synthetic fixture remain
  unqualified. Continue with independent source/contract work; test execution
  remains pending owner approval.


## Continuation checkpoint — 2026-11-20 (bounded question-context reads and architecture view)

- MAKE `86b0bb2` adds a paged `question-context state` response. Default output
  is the latest ten entries; callers can request up to 100 and page older items
  by sequence. The response retains total count and current hash-chain head.
  MAKE's full journal validation and lookup are still O(n), so this reduces
  agent payload size but does not yet optimize very long per-question journals.
- Python AST parsing and `git diff --check` passed before the local commit. No
  unit tests ran; scratch execution remains pending explicit test-run approval.
- Reviewed the original `assembly-system-freeflow-1.jpg`. Its vertical flow from
  context and demand through questions, Dispatch, Join, stores, Bays and
  consumable output still holds as a strategic model. The key update is explicit
  service ownership and distinct decisions at intake, dispatch, return, digest,
  Join, Bay and publication; completion at one stage does not authorize the next.
- Refreshed [the vertical architecture view](assemble-architecture-freeflow-v2.md)
  to show paged question context and privacy-preserving opaque provider
  references. It remains a conceptual current/partial/planned map, not a claim
  of production qualification. The next system implementation slice is Stream's
  process/tool event contract and exact provider coverage; UI work and personal
  Workwarrior telemetry stay parked.


## Continuation checkpoint — 2026-11-20 (Mach provider output receipt timing)

- Mach `27def6e` now samples structured-output reader chunks (capped at 4,096
  checkpoints, with older samples downsampled) and maps each normalized provider
  event to the reader sample containing that JSONL record's final character.
  Events preserve provider `occurred_at` only when supplied; collector receipt
  time and process-relative monotonic offset are separate fields, and
  `recorded_at` still marks local append time. This makes Codex, Claude/Grok and
  Cursor tool lifecycle timing more granular while keeping provider timestamps,
  collector observation and durable recording distinct.
- The MAKE activity contract (`source reference: ../../make/docs/architecture/activity-observation-contract.md`)
  and provider coverage plan (`source reference: stream-provider-fixture-coverage.md`) now define
  those fields and their coarseness. The refreshed architecture view reflects
  the new boundary. AST parsing and `git diff --check` passed; no tests or live
  provider commands ran, so this Mach slice remains unqualified.
- Next: run the focused synthetic provider suite when explicitly authorized,
  then continue MAKE-owned fetch/harness observation after its required NA
  Research Systems issue and the query-text decision Q-AB-05. Duplicate JSONL
  event-ID append/replay handling remains a separate open reliability gap.


## Continuation checkpoint — 2026-11-20 (Bay issue-package operation timing)

- MAKE `6169087` (`LEGACY-357`) adds a hash-chained `operation.completed` event for
  `issue-package.apply`. It binds a stable request key and exact
  `issue-package.generated` event hash, records a start wall time and a
  same-process monotonic duration, distinguishes first success from replay, and
  projects per-operation elapsed totals. Exact retries reuse one completion
  event. This observes package generation; it does not modify Bay membership,
  Join decisions or publication state.
- Added synthetic tests for the completion envelope, duration validation,
  issue-package apply timing and replay identity. Python AST parsing and
  `git diff --check` passed. Tests remain unrun; focused Bay qualification is
  still pending the previously requested test-run approval. This is the first
  timed Bay operation; other successful mutations are not yet instrumented.
- Refreshed the architecture map to include append-only Bay operation timing.
  Next independent slice: extend common narratives beyond the current
  execution/return/digest vertical path. Question-bank queue batching still
  awaits Q-AB-02. Stream/provider qualification and MAKE fetch/harness event
  instrumentation remain pending their documented test, privacy and
  Linear-issue gates.


## Continuation checkpoint — 2026-11-20 (narrative related-file relation)

- MAKE's narrative artifact index now preserves an explicit `relation` on each
  typed related file; when a native returned-file reference omits one, the
  exporter records `evidence`. Blank or non-string relations are reported as
  invalid references instead of silently emitted. Updated the draft contract
  and synthetic regression assertion. This closes the audited envelope gap;
  request/preparation/Dispatch/Join narrative types and artifact-index-wide
  consistency remain open.
- Python AST parsing and `git diff --check` passed. No test suite ran. Diagram
  updated to show the completed related-file envelope field and retained
  partial narrative coverage. Next: inspect MAKE's exact native records for
  safe request/preparation/Dispatch projections; do not invent content where
  frozen records lack the required fields. Operator UI and personal
  Workwarrior telemetry remain parked.


## Continuation checkpoint — 2026-11-20 (request and preparation narratives)

- MAKE now emits `request-brief` and `preparation-summary` narratives from its
  immutable `bundle_request` and `preparation_bundle` artifacts. The latter
  uses the existing native preparation snapshot for question review, stale
  pins, blockers and readiness, avoiding a second readiness implementation.
  Both narratives bind exact native hashes and revisions; neither grants
  Dispatch or execution authority. Request-derived Markdown is escaped.
- MAKE change `8fba5a5` adds the request, preparation and frozen Dispatch
  narratives; Python AST parsing and `git diff --check` pass, but no tests ran.
  The diagram and
  lifecycle audit identify request and preparation narratives as partial
  implementation; question-bank, Dispatch, Join and publication narratives
  remain. Next: audit frozen Dispatch manifest fields and add only fields that
  can be tied to exact records without substituting for gate decisions.


## Continuation checkpoint — 2026-11-20 (frozen Dispatch brief)

- MAKE now emits `dispatch-brief` from the hash-verified frozen manifest. It
  reports scope, window, period, budget, selected question IDs, work packages,
  recipe hash and linked preparation revision. It explicitly excludes mutable
  machine assignment and Mach gate state. No narrative creates or advances a
  Dispatch, approval, run, Join or publication decision.
- Python AST parsing and `git diff --check` pass; tests remain unrun. The
  diagram and lifecycle audit now show request, preparation, Dispatch,
  execution, return and digest narratives as implemented or partial. Question
  bank, Join, Bay state and publication narratives remain open. Next: static
  audit of Join proposal/review bindings and Bay summary ownership.


## Continuation checkpoint — 2026-11-20 (Join proposal summary)

- MAKE now emits `join-proposal-summary` from the hash-verified proposal
  manifest, binding the exact Join profile/revision and linked digest profile.
  It reports proposed change counts and native review outcome; it does not
  authorize, stage, merge or publish. Existing
  `regional-news.issue-package-brief` remains Bay/issue-package owned.
- Python AST parsing and `git diff --check` pass; tests were not run. The
  architecture view now marks request, preparation, Dispatch, execution,
  return, digest and Join narratives as present; issue-package brief is also
  present. Question-bank, Bay-event summary and publication narratives remain.
  Next: audit Bay event projections for a light narrative view that stays
  derived from its append-only event source.


## Continuation checkpoint — 2026-11-20 (Bay telemetry in issue package)

- MAKE's immutable issue-package membership snapshot and its
  `regional-news.issue-package-brief` now include stable Bay event-log
  telemetry: event head/count, review-state member counts, adjustments, reruns,
  issue decisions, handoffs, failures/retries and measured operation durations.
  These values come from replaying the existing append-only journal; no second
  ledger or new Bay authority is introduced. Clock-dependent open-state dwell
  time remains in `bay-log state` and is intentionally left out of saved package
  plans to preserve deterministic hashes.
- Static source inspection confirms the projection fields; Python AST parsing
  and `git diff --check` pass. No tests ran. The Bay package now carries both
  editorial decisions and operational telemetry. Next: review the question
  bank hygiene report's delivery surface and its stable artifact contract.


## Continuation checkpoint — 2026-11-20 (question-bank hygiene refresh audit)

- `assembly questions --json` currently produces a fresh read-only report only
  when explicitly invoked; it does not persist a versioned artifact or update
  a maintained snapshot. Duplicate detection compares active question pairs,
  so automatically rebuilding it on every export/write has quadratic work in
  bank size. Existing Q-AB-12 already captures the owner choice: refresh on
  accepted native changes, schedule a bounded reconciliation, or both. Its
  recommendation is event-triggered updates plus low-frequency reconciliation
  with exact source revisions/hashes and no edits. No timer or background
  writer is enabled. This is now a concrete owner decision gate; continue with
  independent Stream/Mach work.


## Continuation checkpoint — 2026-11-20 (Stream replay policy audit)

- Reviewed the current Mach append path and the fixture plan. The append-only
  policy is now explicit across WORK and MAKE docs: the first row is canonical;
  identical stable envelopes are counted as replay duplicates downstream;
  conflicting stable payload under the same ID is quarantined; collector and
  recording timestamps are excluded from stable-content comparison. No
  exactly-once local append is claimed.
- No code changed: there is not yet an Assemble consumer for Mach's activity
  JSONL, so the next implementation belongs at the first Operations handoff.
  That handoff still needs an idempotent receipt and conflict record. Provider
  adapters also need sanitized versioned fixtures and a focused qualification
  run; these are not replaced by the replay policy. Continue with independent
  WORK/Operations integration while MAKE research-runtime work remains behind
  its required Linear issue.


## Continuation checkpoint — 2026-11-20 (question-refinement agent guidance)

- MAKE `AGENTS.md` now points to a focused question-refinement reference. It
  tells agents to page only recent context by default, retain owner constraints,
  create a new linked candidate instead of editing the source, append one
  compact revision-bound rationale/request, and leave acceptance to native
  review. It names Q-AB-03 as unresolved and forbids inventing bank policy.
- This improves agent use of existing CLI mechanics without implementing a
  review UI or background report writer. Hygiene refresh remains gated by
  Q-AB-12; ownership, tuning and batching remain Q-AB-01/03/02. Next independent
  system work is BASICS propagation review and explicit dependency capture.


## Continuation checkpoint — 2026-11-20 (opt-in question hygiene artifact)

- MAKE service export now has an opt-in `--include-question-bank-hygiene` path.
  It emits the complete existing JSON report plus a compact common
  `question-bank-report` narrative linked to the JSON. Lineage lists exact
  active question profile hashes and revisions. The pairwise similarity scan
  remains off by default because it can be expensive for a large bank; this
  does not implement automatic refresh, scheduling or persistent report history.
- Python AST parsing and `git diff --check` pass; no tests ran. The architecture
  and lifecycle views now show hygiene as an optional artifact. Q-AB-12 remains
  the owner gate for event-driven or scheduled maintenance. Next: verify the
  export's exact native snapshot consistency and then continue with BASICS
  propagation dependencies.


## Continuation checkpoint — 2026-11-20 (BASICS selector authority)

- Treated the earlier owner direction that BASICS strength should be selectable
  through agent guidance as resolving Q-BS-01: agents may set or tune `off`,
  `light` or a named profile only on agent-proposed tasks that have no human
  authorization. They cannot change selections attributed to a human/service,
  or alter a human-directed/approved task. Tasktivity now enforces this in its
  task-revision path. The selection identity remains caller-asserted; this is a
  workflow boundary, not authentication.
- Python AST parsing and `git diff --check` pass; the revision guard was not
  test-qualified. MAKE still lacks a pinned Tasktivity selection handoff into
  Preparation/Dispatch, so assessment execution remains disabled until that
  source link and its evidence path are implemented. Operator UI remains
  parked.


## Continuation checkpoint — 2026-11-20 (BASICS Tasktivity handoff)

- MAKE now accepts an optional `tasktivity-basics-handoff/v1` object at
  Preparation compose. The validator recomputes each canonical selection hash,
  checks the Tasktivity task revision is a nonnegative integer, and preserves
  the exact task/package/selection projection in the immutable bundle and frozen
  Dispatch. Preparation and Dispatch narratives now show the Tasktivity task
  revision, selected mode, package and selection hash. An absent reference is
  rendered “not supplied,” never as `off`.
- This is content-integrity and lineage only: MAKE does not authenticate
  Tasktivity, fetch the current task, execute BASICS checks, or create returned
  artifact/release assessments. Static Python AST parsing and `git diff
  --check` passed; no tests were run. Operator UI remains parked. Code and docs
  were committed locally as MAKE cfa0f5f and WORK e74e106.
- Q-BS-02 records the remaining applicability gate: owner must decide when an
  explicit mode is required before MAKE can block a Dispatch for a missing
  selection. Continue with an independent system slice while that policy stays
  open.


## Continuation checkpoint — 2026-11-20 (issue-item editorial adjustments)

- MAKE now has an append-only `issue-item.adjusted` Bay event and a preview/apply
  CLI for bounded edits to public headline, note and display details. Each
  adjustment is a no-overwrite, hash-bound artifact; revisions supersede the
  prior adjustment. A regenerated issue package includes the adjustment file in
  its index and builds draft formats with the overlay while preserving source
  links, claims and native Join evidence. An issue-item decision after rebuilding
  binds to the adjusted artifact hash. The apply path records monotonic operation
  duration in `operation.completed`.
- Added an agent reference for the same CLI flow. It keeps the Operator UI
  parked and leaves factual/Join/publication authority unchanged. Static Python
  AST parsing, CLI help and `git diff --check` passed; no tests were run, so the
  feature remains unqualified. MAKE commit `a45e7e6` contains the implementation.


## Continuation checkpoint — 2026-11-20 (Bay item history projection)

- The rebuildable Bay projection now retains ordered compact event references
  for every issue-item decision and editorial adjustment. The next immutable
  issue package includes those references for eligible and currently withheld
  items, plus total event counts. Its human-readable brief shows the count and
  latest event while the append-only journal remains the full event source.
- Static Python AST parsing, CLI help and `git diff --check` pass; no tests were
  run. This slice remains unqualified and does not add Operator UI or change
  Join/publication authority. MAKE commit `81ecde6` contains the history
  projection; WORK checkpoint and diagram updates are in commit `8745cf3`.


## Continuation checkpoint — 2026-11-20 (Bay package revision lineage)

- New issue packages carry a monotonically numbered revision, previous package
  path and artifact-index hash, source Bay event head, and deterministic digest
  of the sorted candidate/decision/adjustment/history mapping. The fields appear
  in the snapshot, artifact index and `issue-package.generated` event. Bay
  append validates revision continuity and exact predecessor identity.
- Reapplying a saved package plan now checks the already-appended event and
  verifies the exact planned file set, byte counts and hashes before returning
  the previous result. It does not rebuild against the now-advanced Bay head.
- Static AST parsing, CLI help and `git diff --check` passed; no tests were run,
  so the slice remains unqualified. Operations attempt correlation remains
  open. Operator UI stays parked. MAKE commit `0ad104a` and WORK commit
  `2df9927` contain this slice.


## Continuation checkpoint — 2026-11-20 (agent provider capture audit)

- Current Mach source routes Codex JSONL, Claude stream-json, Cursor
  stream-json, and Grok's Messages-compatible streaming format through a common
  bounded activity envelope. Source-level review confirms process start/end,
  tool-category events, opaque session/call references, reused-ID handling,
  explicit incomplete/interrupted outcomes, and collector-time samples passed
  to each parser. Ollama remains deferred.
- Existing inline fictional cases now assert privacy minimization, replay-stable
  event IDs and reused-ID handling for all four providers. Claude and Grok share
  the Messages adapter; Grok native ACP output is not parsed. A direct event to
  reader-receipt timestamp assertion currently covers Claude only. There are no
  standalone versioned provider capture files, and no current-branch test run or
  provider process was performed; all adapters remain provisional.
- No Mach consumer is enabled. Operations now provides stable-ID deduplication,
  producer-specific Mach duplicate comparison, and durable content-free
  conflict receipts. Q-AB-05 keeps query-text capture unresolved. A bounded
  intake command and provider qualification remain before handoff. Operator UI,
  Workwarrior personal telemetry and Ollama stay parked.


## Continuation checkpoint — 2026-11-21 (Operations source identity conflict evidence)

- Operations `observe` already deduplicates stable producer/source-event IDs,
  replays identical content, and rejects changed content. It now also appends
  one idempotent `source.identity-conflict` administrative event after the
  rejected write rolls back. The conflict event retains only hashed source
  identity strings, canonical/incoming payload fingerprints and the
  `canonical-source-retained` outcome; no payload or raw identity is copied.
  Failure to persist that evidence is surfaced as
  `source_conflict_unrecorded` rather than reported as a normal conflict.
- No schema migration, agent adapter, live provider handoff, query-text capture
  or service deployment was added. Q-AB-05 remains open. Static Python AST and
  `git diff --check` are the only planned checks; tests and provider commands
  remain unrun. Operations source commits are `bc59eef`, `f45a62d`, `6e171e5`
  and `a669555`; WORK commits are `4109ba3`, `bd10633`, `323e7ae` and the
  accompanying status update. The reviewed Mach-to-Operations mapping and bounded-intake rules are
  in Stream provider fixture coverage (`source reference: stream-provider-fixture-coverage.md`).
  WORK's `4109ba3`, `bd10633` and `323e7ae` checkpoints cover the conflict,
  mapping and intake changes. `observe` now compares Mach events using stable
  envelope fields while keeping
  the first event's replay-volatile timestamps as evidence. The Operations CLI
  now has a bounded offline `ingest-mach-activity` preview/apply path with
  strict minimized-envelope validation, 8 MiB/64 KiB/1,000-event caps, a line
  cursor and deterministic retry keys. Request receipts use the same stable
  projection: timing-only duplicates replay the first receipt, while changes to
  stable content reach the durable conflict record. It is not scheduled or
  live-enabled.
  No tests or providers were run; this remains unqualified. Provider fixtures
  and authorized runtime qualification remain outstanding.
- Next MAKE fetch instrumentation is scoped in
  `make/docs/architecture/activity-observation-contract.md`. Older notes said
  an NA Research Systems Linear issue was required; the owner has now explicitly
  removed that dependency. Continue through WORK/MAKE's native task and change
  records. Q-AB-05 still gates any exact query-text capture; metadata-only fetch
  observations can proceed without Linear.


## Continuation checkpoint — 2026-11-21 (MAKE metadata-only fetch capture)

- The MAKE News Researcher fetcher now emits logical request, cache-hit,
  attempt-start/completion, retry and final-completion observations. Events
  carry opaque request IDs, run and source references, UTC observed times,
  monotonic durations, HTTP status/reason and observed body-byte counts. The
  gather result links source rows and fetched candidate articles back to request
  IDs. Candidate `fetched_at` now records fetch completion time (cache hits keep
  the original response time). MAKE commits: `666fd48`, package closure
  `caf449e`, retry semantics fix `f0966ac`, and response-time fix `2b67fc1`.
- Per-run `fetch-events.jsonl` is separate from the run archive. Exact URLs are
  stored in a distinct owner-only `request-urls.jsonl` within the existing
  external run workspace. Capture stops visibly at 100,000 rows or 7 MiB, and
  recorder errors mark the run limitation without interrupting research. On
  resume, existing JSONL size/count is reconciled; truncated or over-limit
  journals are left untouched and reported as incomplete.
- The standard News Researcher run record now carries content-free fetch event
  totals, per-event-type counts and capture status; no URLs or request refs are
  added to the public record. MAKE commit `5094350`.
- Operations now exposes `ingest-make-fetch-activity`: a separate bounded
  preview/apply intake that accepts only the `assemble.activity/v1` metadata
  event journal, maps stable event IDs to source receipts, and never reads the
  private URL map. Batch limits are 8 MiB, 64 KiB per line and 1,000 events.
  The importer is not scheduled or called automatically. It rejects fields
  outside each event type's exact envelope, and projects request plus attempt
  start/end into reconstructed source intervals consumed by the existing Bundy
  method. MAKE shared-envelope commit `61936e8`; WORKWARRIOR intake commits
  `51978e7`, `5b478e8`, `9cd9c3a`, Bundy mapping `4a1bdc3`, and request identity
  guard `63c2e8f`. MAKE
  intake-aligned capture cap `d230696` and resume-boundary handling `697df2f`.
- Static source review caught and corrected an attempt-count regression so the
  configured retry count still means initial attempt plus that many retries.
  Candidate timing was also corrected from scan-start time to fetch-completion
  time. AST parsing, package/ownership JSON parsing and manifest inclusion
  checks pass.
- This remains unqualified: tests and scan/provider commands were not run. The
  next slice is fixture qualification and linkage of fetch IDs to
  evidence/review outcomes. Exact query-text retention still waits on Q-AB-05;
  it does not block this metadata-only capture. Operator UI, Workwarrior
  personal telemetry, and Ollama remain parked.

## Continuation checkpoint — 2026-11-21 (private fetch-to-article links)

- MAKE now rebuilds a separate `fetch-activity/article-links.jsonl` projection
  after merge, linking an opaque fetch request reference to the judged article
  reference, source ID, content hash and fetch timestamp. It excludes URLs,
  query text and article text, is capped at 2 MiB, remains in the private run
  workspace, and is regenerated from gathered candidates on resume. A missing
  or limited link record is surfaced as a run limitation. MAKE commit `ba8802c`.
- The WORK event map and architecture checkpoint now reflect the new linkage.
  Return intake now explicitly verifies and preserves the sidecar, and Join
  packet staging maps its article refs to native `article_id`s in
  `packet-stage.json`, and retains the exact sidecar in the review workspace
  with its source hash (MAKE commit `b6aed0a`). The
  request-to-article link is provenance only and does not affect digest or
  record decisions. A new read-only `join-service records fetch-lineage`
  command now maps each request through a verified packet and native article ID
  to current article, event, claim, relationship, person and new-entity review
  decisions, after rechecking source
  sidecar/packet hashes and the request-to-article identity (MAKE commits
  `cb670da`, `b1b1de3`); this remains unqualified.
  Next qualify capture and replay behavior. Exact query
  retention remains Q-AB-05 and is independent. No tests, provider scans,
  scheduled transfer, installation or live capture were run or enabled.

## Continuation checkpoint — 2026-11-21 (Linear authority references)

- The owner decision is now explicit in WORK/Tasktivity registers, machine
  instructions and both MAKE and WORK agent guidance: Linear is optional and
  never a task, coding, research or commit prerequisite.
- Updated WORK source-sync policy, research handover, repository retirement,
  architecture proposal and machine routine references (WORK commit `f40eb33`).
  Updated MAKE's operator plan, company CLI proposal, architecture/reference
  copies and dated Dispatch plan to mark old Linear roles/IDs as historical
  (MAKE commit `3a6b42e`). Historical logs remain intact under the top-level
  override. No external tracker was queried or changed.

## Continuation checkpoint — 2026-11-21 (local source-pin refresh)

- WORK `integration-lock.json` and the Autos Example Region system manifest now name
  the current main-disk source-copy heads for MAKE (`b1b1de3`), Operations /
  Workwarrior (`63c2e8f`), Mach (`54cd512`) and Autos (`227cae5`). Autos commit
  `227cae5` refreshes Mach and WORK pins; it does not install or activate the
  system. WORK commits `d2f3e1e` and `b0598c9` record the lock refresh and
  current source pins.
- These branches are local and unpushed; remote fetchability has not been
  confirmed. No test suites, provider scans, installs, schedules, pushes or
  publications were run. MAKE's fetch-to-review projection remains
  unqualified. Continue with independent static review and system-gap work;
  preserve the no-tests constraint. Tasktivity/WORK remains authoritative and
  Linear optional.

## Continuation checkpoint — 2026-11-21 (Mach tracking guidance and repin)

- Mach's active morning recipe now reads assigned work from configured
  WORK/Tasktivity or repository-owned registers first. Linear is used only if
  the owner explicitly configured the optional adapter; the recipe continues
  when no tracker is connected. Mach README and guide state the same tracking
  authority (Mach commit `54cd512`).
- Autos Example Region pins now reference Mach `54cd512` and WORK `b0598c9` (Autos
  commit `227cae5`). WORK's integration lock records Mach and the latest Autos
  head. These are local, unpushed source-copy revisions; no tests, provider
  runs, installation or release were performed.

## Continuation checkpoint — 2026-11-21 (Mach-to-Operations contract review)

- Static source comparison found Mach's current `assemble.activity/v1`
  process/session/turn/tool event names and minimized fields align with
  Operations' strict `ingest-mach-activity` allowlist, including collector
  timestamps, elapsed monotonic offsets, truncation markers and stdout
  observation summaries. Provider IDs are hashed before persistence, and
  Operations accepts the opaque session references rather than raw IDs.
- This is source-contract alignment only. It does not establish the runtime
  ordering of pipe receipts, provider-specific parsing correctness, replay
  behavior or delivery completion. No tests or providers were run. Keep all
  four provider adapters provisional; the next qualification should assert
  event ordering/replay and actual reader receipt timing from sanitized
  fixtures, then separately qualify each provider CLI only when authorized.

## Continuation checkpoint — 2026-11-21 (MAKE Linear gate removal)

- The MAKE research-system task reference no longer requires a Linear issue,
  ID, account, MCP server or quota to start or complete work. WORK/Tasktivity
  and repository-owned registers own task and delivery status; MAKE's
  `system_tasks.csv` remains the local ledger, with legacy `linear_id` clearly
  optional. The register index description was aligned (MAKE commit `28bb6cd`).
  Dated historical plan and research records remain historical references.
- Autos pins MAKE `28bb6cd` (Autos commit `46e7151`); WORK's integration lock
  records the new MAKE and Autos heads. No tests, pushes, installs or
  publications were run.

## Continuation checkpoint — 2026-11-21 (private fetch journal path hardening)

- A static review found MAKE's private fetch event/URL append path did not
  reject symlink targets. It now rejects a symlinked activity directory,
  opens journal reads and append writes with `O_NOFOLLOW` where available,
  verifies regular-file descriptors, and applies the same open check to the
  rebuilt article-link temporary file (MAKE commit `ca00c19`). Documentation
  records the private-path guarantee (MAKE commit `64432df`).
- Python AST parsing and `git diff --check` passed. No tests, fetches or
  provider scans ran; this remains unqualified, including cross-platform
  behavior on systems without `O_NOFOLLOW`. Autos pins MAKE `64432df` (Autos
  commit `6fa24d6`); WORK's integration lock now points at those local heads.

## Continuation checkpoint — 2026-11-21 (Autos stranger-install boundary)

- Autos' only packaged system is Example Region-specific and includes private
  `service-data`; generic source-only manifests are supported, but a public
  stranger-ready preset and guided profile/company setup are not present.
  The Example Region manifest uses the advanced Style B site; the purpose of the
  second empty site remains unsupported by evidence and it stays excluded.
- The gap map now records the direction already supplied: keep private data out
  of the public default, offer company/product/project/work profiles and
  optional Workwarrior configuration, use Style B, and keep activation after
  installation as a deliberate separate step. Q-CL-04 narrows to the required
  prompts/defaults. No installer code, UI, activation, or data restore changed.

## Continuation checkpoint — 2026-11-21 (Autos install-path integrity)

- Autos now refuses symlinked install roots, state/plan markers, organ
  directories/checkouts, Git metadata, generated config targets, and derived
  Workwarrior profile configuration before writing through those paths. This
  prevents a resumed install from redirecting managed writes outside its
  destination. Autos commit `9f6c232`.
- Python AST parsing and `git diff --check` passed. No tests or installation
  ran; this path hardening remains unqualified. WORK's integration lock pins
  the new local Autos revision. The user's unrelated uncommitted WORK README
  and repository-map edits were preserved.

## Continuation checkpoint — 2026-11-21 (Operations transfer freeze refresh)

- Refreshed the prepared source-transfer plan against Workwarrior's clean local
  source HEAD `63c2e8f922cb3725bcefa658e0fd93bb81951fd7`, tree
  `d9a97392fc6eda19de0816bbf071b2af5f0a1cc2`. The freeze includes five
  unqualified MAKE/Mach intake commits after the prior `a669555` candidate;
  both fetch and shared-activity importer modules are explicitly in scope.
- Q-OP-01 remains the exact gate: owner approval of filtered-history transfer
  and coordinated old-copy removal, or direction to use another history
  method. No clone, filtered history, source move, removal or pin change was
  performed. Workwarrior remains the only maintained Operations checkout.
- WORK still has the user's unrelated uncommitted README and repository-map
  changes. Continue with independent Stream/Mach, MAKE, question-bank,
  narrative, Bays or BASICS work while this transfer decision is pending.

## Continuation checkpoint — 2026-11-21 (MAKE partial return outcome)

- Static lifecycle review found MAKE's live Operations bridge marked every
  closed Dispatch `succeeded`, although the integrity-checked harness report
  distinguishes `complete` and `partial`. The bridge now maps those exact
  report values to Operations `succeeded` and `partial`, respectively, and
  uses the matching return summary (MAKE commit
  `b805eefcc2b89369bf3af733985a3ae5ee7bf13b`). Unsupported report statuses
  fail closed. This preserves incomplete coverage in Operations/Tasktivity.
- Python AST parsing and `git diff --check` passed; no tests or live sync ran.
  The changed bridge is unqualified. Autos commit `be7eb8c` and WORK commit
  `03255c2` pin the new MAKE commit; WORK's lock also pins the Autos update.

## Continuation checkpoint — 2026-11-21 (narrative lifecycle coverage audit)

- Reconciled the narrative contract with current emitters. The exporter emits
  request, preparation, Dispatch, execution, return, digest and Join narratives;
  question-bank hygiene is opt-in. The separate issue-package builder emits a
  regional-news extension and derives telemetry from the Bay log. Updated the
  [lifecycle map](make-artifact-lifecycle-map.md) and the evidence/gap row above;
  no emitter code or native record changed.
- Remaining concrete gaps: current full emitter set is not qualified; company/
  product bank scope and tuning remain Q-AB-01/03, refresh cadence Q-AB-12;
  some Bay operations lack measured completion events; publication-summary
  depends on the internal destination/receipt decision Q-CL-02. Operator UI
  remains parked.
- No tests or test records were created or run. The user's unrelated WORK
  README/repository-map edits remain untouched.

## Continuation checkpoint — 2026-11-21 (narrative path privacy)

- MAKE's narrative exporter no longer persists raw filesystem exception text
  into artifact-index issues. Read failures, hash mismatches and invalid JSON
  now produce bounded reason codes, avoiding local absolute-path disclosure
  (MAKE commit `89172d2c2a4799001119dfb53da9dc6490617d7e`).
- Python AST parsing and `git diff --check` passed; no tests, export or live
  service ran. The change remains unqualified. Autos commit `0c0fe23` and the
  WORK integration-lock update pin the new MAKE/Autos revisions.

## Continuation checkpoint — 2026-11-21 (question-bank report I/O)

- Question-bank hygiene previously loaded the same active question records
  separately for duplicate comparison, cadence summary and routing summary.
  The report now loads once and shares that immutable snapshot across all three
  calculations (MAKE commit `4386ee0d9449aac1550177ea925e2c4c21c384f6`).
  Similarity thresholds and candidate ordering are unchanged. Pairwise
  comparison cost remains quadratic and still needs measured profiling before
  any recurring high-volume refresh is enabled.
- Python AST parsing and `git diff --check` passed; no tests or report refresh
  ran. This change remains unqualified. Autos commit `891a831` and this WORK
  lock update pin the new local MAKE/Autos revisions.

## Continuation checkpoint — 2026-11-21 (Stream cross-run identity)

- Static review found that Cursor, Claude, Grok and Codex tool `activity_ref`
  hashes omitted the Mach run identity. Operations projects intervals by
  producer and activity reference, so repeated provider IDs in separate runs
  could collide. Mach now includes the run ID in each provider-call hash input
  while retaining opaque provider IDs and replay stability (Mach commit
  `945e6eb494e00134d57e000c55059dfe80f63fa6`).
- Updated WORK's provider coverage reference to describe run-scoped identity.
  Python AST parsing and `git diff --check` passed; no tests or providers ran.
  The change remains unqualified. Autos commit `f0b3a18` and the WORK lock
  update pin the new Mach revision.

## Continuation checkpoint — 2026-11-21 (Bay issue-item decision timing)

- MAKE now wraps issue-item decision plans in a hash-bound
  `make-issue-item-decision-plan/v1` envelope and provides
  `bay-log issue-item-apply`. Apply appends `operation.completed` with
  monotonic elapsed time and links the completion to the exact decision event
  and wrapper plan hash. Existing package generation and item adjustments
  already had this timing; issue-item decisions were the missing high-volume
  editorial operation.
- MAKE commit `a8d82eb987c4c4f1972f56e13aec42f68ea6fa3a`; AST parsing and
  `git diff --check` passed. No tests or test records were created or run, so
  this slice remains unqualified. WORK's MAKE pin and Autos' MAKE pin now
  reference that exact commit. No install or live Bay was used.
- Next: continue independent Stream/Mach qualification and question-bank/BASICS
  gaps. Bay end-to-end evidence remains unqualified; owner gates Q-AB-01/02/03,
  Q-AB-05, Q-AB-12, Q-BS-02 and Q-CL-02 remain open.

## Continuation checkpoint — 2026-11-21 (MAKE fetch-to-review event identity)

- The fetch-to-review audit found that a request reference reached the article
  and review records, but the exact `research.fetch.requested` event identity
  did not. MAKE's private link projection now resolves each candidate's request
  reference against that run's bounded event journal and emits
  `request_event_id`; its new `assemble.fetch-article-link/v2` identity binds
  that event ID. Missing or invalid request events make the projection
  incomplete. Return intake, Join staging and read-only fetch lineage preserve
  and validate the v2 identity through to current native review decisions.
- MAKE commit `d2d464ac72283580dc9b35e0d2e5ba8f42f11293`; AST parsing and
  `git diff --check` passed. Tests were not run, so capture, return and Join
  paths remain unqualified. The event ID is carried, while the complete event
  journal remains in the private run workspace rather than being copied into
  the return receipt. Query text and URLs remain excluded from the link file;
  Q-AB-05 remains open for query-text retention policy. No provider or live
  research run was used.
- WORK and Autos now pin the exact MAKE revision. Next: review the remaining
  MAKE→Operations return/attempt linkage and then continue independent
  question-bank/BASICS/Stream gaps. UI work remains parked.

## Continuation checkpoint — 2026-11-21 (MAKE adapter-call timing)

- MAKE's runner measured adapter process duration in `AdapterResult.seconds`
  but discarded it from the run record. Each shard now retains per-call
  attempt number, start/finish wall times, status, monotonic elapsed seconds and
  a named duration basis under `timings.shards[].adapter_calls`; the broader
  shard interval remains separate and explicitly describes setup, slot waiting
  and retry delays. Adapter wrapper exceptions are reported as `collector_error`
  with separately measured elapsed time. The run schema adds these as optional
  data, preserving compatibility with older records.
- Static Python AST parsing, run-schema JSON parsing and `git diff --check`
  passed. Tests and provider processes were not run; this code remains
  unqualified. No activity text or transcript was added to the run record.
- Next: continue auditing MAKE activity boundaries and question-bank/BASICS
  contracts. Query-text policy Q-AB-05 and BASICS applicability Q-BS-02 remain
  owner decisions; Operator UI, personal Workwarrior telemetry and Ollama stay
  parked.

- MAKE commit `a93b89c93400307d32cbf0d7ebfada96ee0334c2` contains the adapter
  timing change. WORK and Autos now pin that exact MAKE revision; the source
  hash in the Stream event map was refreshed. No provider was launched.

- A follow-up makes each adapter call's start/end wall times, monotonic
  duration and explicit measurement basis visible alongside the broader shard
  interval. Both are now versioned in the run schema, with optional fields so
  older records still validate. MAKE commit
  `8ffd6370d4e9b084402a416544bc823908c73409` is pinned by WORK and Autos. AST,
  schema JSON, package inclusion and diff checks pass; no tests/provider runs.

## Continuation checkpoint — 2026-11-21 (question similarity pruning)

- MAKE question-bank hygiene now uses `SequenceMatcher.quick_ratio()` as a
  safe upper-bound filter before exact similarity scoring. It preserves the
  existing 0.90/0.70 thresholds, candidate ordering and long-substring rule;
  impossible pairs skip only the more expensive exact calculation. Pair
  enumeration is still quadratic, and this path has not been measured on large
  banks. Recurring refresh remains gated by Q-AB-12.
- MAKE commit `0054108fc7493e60322f2f4496994b2b107f6024`; AST parsing and
  `git diff --check` passed. No tests or report refresh ran, so semantics and
  performance remain unqualified. WORK and Autos pin the exact commit.

## Continuation checkpoint — 2026-11-21 (Mach capture boundary)

- Static review of Mach's source confirms the Codex/Claude/Grok/Cursor adapters
  capture provider output only when Mach launches the CLI. No background
  process observer or native-session log tailer captures CLI work launched
  outside Mach. The existing adapters therefore do not yet satisfy the
  system-wide, low-agent-burden capture direction.
- Updated Stream provider fixture coverage (`source reference: stream-provider-fixture-coverage.md`)
  with this boundary and the design work needed: content-minimized process
  start/exit, provider event reading where available, rotation/resume,
  event-to-attempt association and bounded resource use. No service was
  installed or enabled, and no user activity logs or provider process were
  inspected.
- Next: resolve Q-AB-04 and Q-AB-06 before enabling any external-session
  capture; resolve Q-AB-13 before attaching it to task/attempt records. Query
  text remains separately gated by Q-AB-05.

## Continuation checkpoint — 2026-11-21 (external CLI observer contract)

- Expanded Stream provider fixture coverage (`source reference: stream-provider-fixture-coverage.md`)
  into a proposed capture contract with three explicit paths: Mach-managed
  calls, externally launched process lifecycle, and provider-native structured
  session events. It keeps process and provider-event timing separate, prohibits
  argv/prompt/output/path capture, defines incomplete behavior after missed
  stops, and proposes a local opt-in user service with a bounded private spool
  and explicit Operations intake. Nothing is installed or enabled.
- Added Q-AB-13 for task/attempt correlation of sessions started outside Mach.
  Existing Q-AB-04 governs which interactive sessions may be observed;
  Q-AB-05 governs exact search text; Q-AB-06 governs per-provider defaults and
  retention. These remain owner gates before external capture can be enabled.
- This is a source design, not an implemented observer. Provider log sources,
  file rotation/resume, process-start observation mechanism, permission model
  and resource limits still require source-specific review and qualification.
  No tests or user activity logs were used.

## Continuation checkpoint — 2026-11-21 (BASICS applicability guidance)

- Corrected the WORK BASICS agent reference to match MAKE's current optional
  handoff and the unresolved Q-BS-02 boundary: a package explicitly declared
  applicable by its owner/WORK contract pauses when its selection is missing;
  other work can continue with “not supplied,” never inferred `off`. This
  prevents a draft guidance line from making all Dispatches depend on an
  unmade owner decision.
- Added software-profile evidence guidance focused on the simplest maintained
  device, low-bandwidth/degraded conditions, durable local changes and exact
  measurements. It names example rule-to-lifecycle mappings but says to assess
  only selected IDs and never infer pass or release authority. No BASICS
  assessment was generated; Q-BS-02 remains open.
- Documentation-only change; `git diff --check` is the planned validation.
  No tests, device benchmarks or service runs were performed.

## Continuation checkpoint — 2026-11-21 (ordinary Bay event timing)

- MAKE's shared Bay event apply boundary now records `operation.completed` for
  ordinary membership, review and handoff events, binding the timing record to
  the exact result-event hash. Existing artifact-aware package, item decision
  and editorial adjustment paths retain their full-operation timing; immutable
  closure events remain untimed. Completion append retries journal contention
  up to three times and reports a bounded telemetry warning without reversing
  a successfully appended primary event.
- MAKE commit `7962623789560b1e2b0ddb7861c327de93874a0f`; Python AST parsing and
  `git diff --check` passed. No tests or live Bay events were used. This slice
  remains unqualified. A follow-up makes completion events depend only on the
  exact result-event hash rather than reloading source records, so later source
  revisions cannot invalidate a timing receipt. MAKE commit
  `58a3044577f2d4d598637d69b88546a5d1490f00`; AST and diff checks passed.
  WORK and Autos now pin the exact MAKE revision.
- Next: continue independent Stream/Mach, question-bank and BASICS contract
  work. Bay lifecycle timing still needs end-to-end qualification; Q-AB-01/02/03,
  Q-AB-05, Q-AB-12 and Q-BS-02 remain owner decisions.

## Continuation checkpoint — 2026-11-21 (question context path guard)

- MAKE question-context reads now reject symlinks at the journal file, per-
  question directory and shared `question-adjustment-context` directory,
  matching the existing write guard. This closes a read-path gap where the
  shared directory could redirect context reads outside the configured data
  root.
- MAKE commit `7bc3049c4969193dfc8184ea770727c0d9d9b1af`; Python AST parsing and
  `git diff --check` passed. No tests or question records were used. WORK and
  Autos now pin the exact revision.
- Next: continue independent Stream/Mach, MAKE lifecycle and BASICS work.
  Operations transfer still awaits Q-OP-01; provider capture and question-bank
  policy choices remain recorded in the owner decision register.

## Continuation checkpoint — 2026-11-21 (Bay narrative contract reconciliation)

- Reconciled the MAKE narrative-contract draft and WORK lifecycle map with the
  current Bay source. They now describe per-item decisions and adjustments,
  immutable issue-package revisions referencing separate Join stage folders,
  and operation timing for package generation, item decisions, editorial
  adjustments and ordinary event-plan applies. The documents retain the
  qualification limit and note that Bay closure has no later completion event.
- MAKE commit `d625f3dbf377f287aca02f266f3f58fbf8827d37`; WORK's MAKE pin and
  Autos' manifest now match. `git diff --check` passed; no tests or live Bay
  data were used.
- Next: continue the remaining unblocked Stream/Mach and BASICS system work.
  Q-OP-01 still gates Operations source transfer; Q-CL-02 still gates a
  publication destination and receipt contract.

## Continuation checkpoint — 2026-11-21 (Claude turn timing coverage)

- Current Mach coverage has Codex turn events, while Claude/Grok record process
  and tool lifecycles but not model-turn intervals. Mach does not request
  Claude partial-message events or parse `stream_event`; the official Claude
  Code guide documents partial stream output only when that option is enabled.
  The WORK provider map now records the inference boundary and fixture/capture
  requirements. Q-AB-14 asks whether to enable metadata-only Claude message
  start/stop capture after bounded source-versioned fixtures; Grok remains a
  separate provider contract. No provider was invoked.
- This is a design finding, not an implementation or qualification. No
  transcripts were read. Continue independent system work while Q-AB-14 and
  provider fixture qualification remain open.

## Continuation checkpoint — 2026-11-21 (bounded question-context reads)

- `question-context state` now validates each journal entry in sequence while
  retaining only the requested page in memory (maximum 100 entries). It still
  scans the full hash chain, so read time remains linear and no index is claimed.
  This reduces memory growth for high-volume question refinement histories.
- MAKE commit `21643419756eec49315c4d5e3ca08264f7205763`; Python AST parsing and
  `git diff --check` passed. No tests or user question records were used. WORK
  and Autos now pin the exact revision.
- Next: continue independent service work. Q-AB-14, Q-OP-01 and Q-CL-02 remain
  owner gates for model-turn capture, Operations ownership transfer and
  publication destination respectively.

## Continuation checkpoint — 2026-11-21 (question review-state hygiene)

- The opt-in MAKE question-bank hygiene report now summarizes native review
  states and lists exact questions whose prior review hash is stale. It reuses
  MAKE's existing content-hash review logic, performs no edits, and does not
  infer bank ownership or refresh cadence. The compact narrative reports counts
  and a bounded stale-ID list; the linked JSON carries the full list.
- MAKE commit `b269388d0eaf8cc02e650759daa8b07ba48da3f7`; Python AST parsing and
  `git diff --check` passed. No tests or question records were used. WORK and
  Autos now pin the exact revision. Q-AB-01/03 remain for ownership and tuning;
  Q-AB-12 remains for maintained refresh policy.
- Next: continue independent system gaps while those owner choices remain open.

## Continuation checkpoint — 2026-11-21 (question creation-age hygiene)

- The opt-in MAKE question-bank report now gives each active question's age
  from its native creation date, plus median/oldest ages and missing/invalid/
  future timestamp counts. The default reference date is UTC; `questions --as-of`
  allows reproducible snapshots. Age is descriptive and does not classify a
  question as stale or apply an arbitrary threshold.
- MAKE commits `4031d8b67d44e0827ad472c598a86effd193b4d8` and follow-up
  `7e1a734c366780ece906ee1c8f34c2871d62768b`; Python AST parsing and
  `git diff --check` passed. Missing/invalid creation dates are counted
  separately from future dates, and the narrative excludes future dates from
  the oldest-question list. No tests or native question records were used.
  WORK and Autos pin the follow-up. Ownership, reusable guidance and maintained
  refresh cadence remain Q-AB-01/03/12.
- Next: continue independent MAKE, Stream/Mach, Operations and BASICS work.

## Continuation checkpoint — 2026-11-21 (question hygiene synthetic qualification)

- Added synthetic cases for native stale-review detection, pending-state counts,
  explicit age dates, median/oldest age, invalid creation dates and future dates.
  The focused `test_question_workflows.py` suite passed all 4 tests with
  `tempfile` directed to `/example/home/main-disk-work/scratch`; records were
  temporary and the fixture cleaned them up. Python AST parsing and
  `git diff --check` also passed.
- MAKE test commit `84f15bc3d3d4125374607634a9aa0e55038d9f85`; WORK's MAKE pin and
  Autos now match it. This qualifies only the covered question-context and
  hygiene cases, not the full exporter or large-bank performance. Q-AB-01/03/12
  remain for ownership, refinement tuning and maintained refresh policy.
- Next: continue the other independent system gaps.

## Continuation checkpoint — 2026-11-21 (Claude retry activity)

- Mach now recognizes Claude Code `system/api_retry` messages and emits
  `agent.provider.retry` observations with bounded retry counts, delay, optional
  HTTP status, optional no-response wait timings, the documented retry-cause
  enum, and a hashed session reference. The event excludes provider UUIDs, raw
  error text and unknown payload fields;
  Grok is not assumed to use this event. Operations intake validates matching
  fields and rejects booleans or out-of-range values.
- Focused qualification passed: all 20 Mach `test_run_records.py` tests and the
  synthetic Operations intake test. Tests used the main-disk scratch path; no
  provider session, live Operations store or user activity record was touched.
  Python compilation and `git diff --check` passed.
- Local commits: Mach `4b73749` plus retry-cause allowlist `b2e859d`
  (`codex/assemble-agent-activity-capture`),
  Operations `f52826d` plus strict-contract follow-up `336332a`
  (`codex/na-367-abc-operations`), MAKE contract `5800682` plus enum
  clarification `d516f00` (`codex/main-disk-review`). WORK's integration lock
  and Autos' Example Region system manifest now pin `b2e859d` for Mach. The Operations pin remains unchanged
  under Q-OP-01; its intake code is committed in current Workwarrior source, but
  this change is not integrated or deployed. Nothing was pushed, deployed or
  enabled.
  The installed Claude CLI snapshot predates the optional `no_response` detail;
  only fixture behavior is qualified, so runtime event availability still needs
  a later version-specific check. The `no_response` fields are optional.
- Next: continue independent system gaps and provider coverage. Do not expand
  Grok retry parsing until its event contract is verified; Q-AB-14 continues to
  govern Claude partial-message/model-turn capture, a separate question.

## Continuation checkpoint — 2026-11-21 (Tasktivity BASICS authority qualification)

- Added synthetic cases for the settled BASICS selection authority: an agent
  may select a profile on its unauthorised agent-proposed task, but cannot
  change BASICS selections on a human-directed task or replace selections
  attributed to a human or service. No authority code changed.
- All 9 `test_tasktivity_basics.py` tests passed with temporary data directed to
  `/example/home/main-disk-work/scratch`; `git diff --check` passed. This qualifies
  the selection and assessment contract tests, not Tasktivity's full service,
  handoff or packaging behavior.
- Next: keep working on unblocked system gaps. Q-OP-01, Q-AB-14, Q-BS-02 and
  Q-CL-02 remain distinct owner gates; Operator UI stays parked.

## Continuation checkpoint — 2026-11-21 (Tasktivity service suite)

- Re-ran the complete Tasktivity service, sync and BASICS test set after adding
  the BASICS authority cases: all 26 tests passed. Temporary stores were directed
  to `/example/home/main-disk-work/scratch` and cleaned by the fixtures.
- This establishes current synthetic coverage for those three modules. It does
  not qualify installation, Operator authentication, production data migration,
  or Operations source transfer.
- Next: continue independent system gaps. Keep Q-OP-01 and Q-CL-02 as owner
  gates; Q-AB-14 and Q-BS-02 still constrain the respective lifecycle changes.

## Continuation checkpoint — 2026-11-21 (BASICS assessment attachment path)

- WORK's BASICS agent reference now describes how an agent can append an
  assessment to the latest Tasktivity revision without changing its
  human-directed selection: preserve the complete references list, bind the
  request to the current revision, preview it, inspect selection/target hashes,
  then apply with the exact plan hash. It also makes clear that Tasktivity
  validates structure and links but does not verify evidence truth or approve
  findings.
- Added a synthetic test proving an agent can append an assessment while
  preserving a human-directed selection. All 27 Tasktivity service/sync/BASICS
  tests passed in scratch; fixtures cleaned their temporary stores. The agent
  guidance is an explicit manual path, not an automatic MAKE integration.
- Next: continue system gaps independent of Q-OP-01, Q-BS-02 and Q-CL-02.
  Operator UI and personal Workwarrior telemetry remain parked.

## Continuation checkpoint — 2026-11-21 (Operations service suite)

- The complete Workwarrior Operations unit test module passed all 23 tests after
  adding Claude retry-event intake, including the new provider, completeness,
  range and closed-category validation cases. Test stores were directed to the
  main-disk scratch area and removed by fixture cleanup.
- Operations remains in the Workwarrior source tree. Q-OP-01 still prohibits
  changing its integration pin or moving its source/history before the owner
  chooses the transfer method. No deployment or live intake occurred.
- Next: proceed with an independent MAKE or BASICS gap; keep UI work parked and
  continue to defer provider modes that require owner rollout decisions.

## Continuation checkpoint — 2026-11-21 (BASICS evidence guidance)

- Expanded MAKE's BASICS handoff agent reference with bounded `off`, `light`
  and pinned-profile procedures; exact-target evidence requirements; and an
  explicit boundary between draft assessment artifacts and native review,
  Join authorization or publication. It directs agents to WORK's existing
  selection/evidence reference and does not add an automatic checker, default
  profile, service call or new BASICS authority.
- MAKE commit `0f221222df441a00c14f9dc07d7f1a9550577c95`; diff check passed.
  WORK and Autos now pin that exact MAKE revision. Assessment execution,
  validation against Tasktivity and evidence attachment still require a later
  service integration; Q-BS-02 continues to govern mandatory-selection rollout.
- Next: continue independent system implementation. Keep Operator UI parked;
  Q-OP-01, Q-CL-02 and remaining owner gates are unchanged.

## Continuation checkpoint — 2026-11-21 (Bay package replay and timing qualification)

- Fixed saved issue-package replay validation to compare source references from
  the nested event envelope. Corrected the synthetic item-decision case to use
  the dedicated issue-decision apply API, and scoped replay idempotency to the
  package-generation completion event while allowing completion telemetry for
  earlier Bay operations.
- Focused synthetic suites `tests.test_bay_events`,
  `tests.test_issue_package_projection` and `tests.test_bay_edition` pass all
  10 tests. MAKE commit `3945933`; a follow-up added the missing module-owner
  entry for the existing BASICS handoff module (`fa4d64d`), and its two
  ownership tests pass. WORK and the Autos source manifest pin
  `fa4d64d4a763030a9c08fea81894e2b5e30a6b3f`. No real Bay records, live
  services, deployment or publication were used.
- Full MAKE discovery ran 131 tests in 376.607 seconds and exposed 12 failures
  outside the three focused Bay suites: four errors and eight failures covering
  aliases, lifecycle/lineage fixtures, typed mentions, module ownership and
  Join-stage resume. The module ownership mismatch was fixed and independently
  qualified; the other 11 failures remain separate repository-wide gaps. This
  Bay slice is qualified within its declared focused scope, not by the overall
  suite.
- Next: triage the remaining full-suite failures as a bounded MAKE health task;
  maintain the separate Bay focused qualification boundary and continue
  independent Stream and question-bank work.

## Continuation checkpoint — 2026-11-21 (provider ID-reuse replay qualification)

- Extended Mach's synthetic replay fixture so Claude, Grok, Codex and Cursor
  each reuse a provider tool/item ID before completion. Replaying the same
  source stream now has focused coverage that each adapter reproduces the
  identical ordered event-ID sequence while assigning separate occurrence
  references within the original stream.
- All 20 `tests.test_run_records` tests pass in the main-disk Mach source copy;
  diff check passed. Mach commit `fb54e33b5f660c855addf6dc4a3516bd131edb05`;
  WORK and the Autos source manifest pin it. No provider process or user
  transcript was used.
- This qualifies fixture replay identity for the tested adapters, not their
  behavior against current installed provider versions. Versioned capture
  fixtures, exact CLI-version checks, Operations intake qualification and
  owner decisions Q-AB-04/05/06/13 remain open.
- Next: continue unblocked system work while preserving the separate gates on
  provider rollout, external-session capture and query-text retention.

## Continuation checkpoint — 2026-11-21 (MAKE BASICS handoff qualification)

- Added synthetic tests for the optional Tasktivity→MAKE BASICS handoff.
  They cover a valid detached projection and reject changed selection content
  with a stale hash, a package-scope mismatch, duplicate package selections,
  and boolean task revisions. The existing ownership manifest also records
  the new test module.
- All seven tests across `tests.test_basics_handoff` and
  `tests.test_module_ownership` pass. MAKE commit
  `f5224f529669a95c947a580617ffc54eaee48fd9`; WORK and Autos source manifests
  pin this revision. No Tasktivity store, Dispatch, BASICS assessment or live
  service was used.
- This qualifies only the MAKE handoff validator. Authenticated retrieval,
  carrying the selection through a full preparation/Dispatch integration,
  executing profile checks and attaching assessment evidence remain outstanding;
  Q-BS-02 still governs whether a missing selection can block Dispatch.

## Continuation checkpoint — 2026-11-21 (common narrative emitter qualification)

- Added one synthetic `narratives.build` fixture covering all eight current
  common types: request brief, preparation summary, Dispatch brief, execution
  report, return summary, digest summary, Join proposal summary and question-bank
  hygiene report. It checks `final` lifecycle wording, nonempty native lineage,
  absence of build issues and each written body hash.
- All three narrative unit tests pass. Combined with the Bay, BASICS handoff
  and ownership modules, the current focused MAKE set passes 20 tests in
  scratch. MAKE commit
  `18d95c4c8b67316905ac3484e15418a2d9f0014c`; WORK and Autos source manifests
  pin the exact revision. The synthetic builder test does not qualify the full
  `make-export/v1` package assembly or downstream Operator rendering.
- Next: strengthen the full export-package integration qualification and keep
  Q-CL-02 as the gate for a real internal publication destination.

## Continuation checkpoint — 2026-11-21 (full narrative export-package qualification)

- Extended `tests.test_artifact_index` through the real `exports.export()` path
  using disposable native records created by MAKE's native writers, an isolated
  artifact root, synthetic dispatch/return/digest/Join manifests and opt-in
  question-bank hygiene. No live store or research data was used.
- The test verifies all eight common narrative types are included in
  `make-artifact-index/v2`, each is marked `final`, every lineage reference has
  a valid content hash and expected native record identity, and each index
  entry matches the written narrative body hash and byte count. The artifact
  collection reports zero issues.
- All seven tests across `tests.test_artifact_index`, `tests.test_narratives`
  and `tests.test_module_ownership` pass. MAKE commit
  `fa5fe7878d5ca28de14833db4cdb5e433072daad`; WORK and Autos source manifests
  pin that exact revision. Downstream Operator rendering remains unqualified
  and its UI is still parked; no publication occurred.
- Next: continue Stream/Operations qualification and the remaining MAKE
  service gaps. Q-CL-02 continues to gate any internal publication destination.

## Continuation checkpoint — 2026-11-21 (MAKE harness to Operations replay)

- Re-ran the current MAKE `operations-sync` adapter through the actual
  Workwarrior Operations CLI and a new external SQLite store. A synthetic
  reconstructed harness journal produced five observations; preview/apply
  succeeded, then a second fresh run folder replayed all five source identities
  without adding Operations events.
- Reproducible runner:
  `/example/home/main-disk-work/scratch/qualify_make_operations_replay.py`.
  It writes and removes all run/store data inside a temporary scratch folder.
  Result: 5 projected observations, 5 unique source events and 5 unique
  `make.*` Operations events after both deliveries.
- Tested MAKE commit `fa5fe7878d5ca28de14833db4cdb5e433072daad` against current
  Workwarrior source commit `bdec3515997a934ed71d76fef4fdf367669a396e`.
  The governed WORK Operations pin was not changed because Q-OP-01 still gates
  source transfer and pin updates. No live timing, real assignments, Tasktivity
  writes, Workwarrior resource mirrors or schedules were used.
- Remaining: qualify live assignment/finish/return correlation only after the
  query-text policy and transfer boundary are settled; maintain the optional
  Workwarrior adapter and manual Tasktivity outbox semantics.

## Continuation checkpoint — 2026-11-21 (mixed-review shared Bay package)

- Extended the synthetic MAKE pipeline fixture to create distinct Dispatch,
  return, proposal and workspace files for separate attempts. Added an
  integration case that attaches an accepted Join and a pending Join to one
  common Bay, then generates an issue package from that Bay.
- The package preserves both members and their native review states while
  containing a candidate only from the accepted Join. The pending Join enters
  through `bay-log` membership planning; `assembly stage bay` remains the
  accepted-Join staging flow. All 13 tests across
  `test_bay_edition`, `test_bay_events`, `test_issue_package_projection` and
  `test_module_ownership` pass.
- MAKE commit `29b99e80445272761a356bb82303dbe7dd3377e0`; WORK integration lock
  and the Autos source manifest now pin it. No publication or service action
  occurred. Multiple accepted Joins, rerun/adjustment lineage and duplicate
  source editorial resolution still need broader integration coverage.
- A later full MAKE discovery run completed in a fresh scratch export after
  repairing stale synthetic fixtures and test expectations. All 139 tests
  passed in 607.101 seconds at MAKE commit `3d1e8e7`; the changes were test
  fixtures/assertions only. The earlier stopped run is superseded by this
  completed qualification.


## Continuation checkpoint — 2026-11-21 (Mach activity to Operations intake)

- Added a reproducible scratch-only CLI qualification at
  `/example/home/main-disk-work/scratch/qualify_mach_operations_activity.py`. It
  builds a fresh external Operations SQLite store and a synthetic Mach
  `assemble.activity/v1` JSONL containing process start, tool start and an
  explicitly incomplete tool outcome.
- The actual Operations CLI previewed and applied all three events, then
  replayed the same source without duplicate receipts or Operations events.
  An event with an unsupported `query_text` field was rejected and its sentinel
  value was not echoed. Result: three source events and three Operations
  events after replay.
- This qualifies the current Workwarrior Operations intake code through its
  CLI/store boundary on synthetic envelopes. It does not qualify a live Mach
  process, provider CLI versions, MAKE fetch capture, or scheduling. The
  runner keeps all state in a disposable scratch directory.
- This establishes synthetic intake behavior only; provider version fixtures,
  owner privacy decisions and live capture remain separate gates.

## Continuation checkpoint — 2026-11-21 (MAKE full-suite health)

- Repaired isolated synthetic fixture defects across aliases, lifecycle,
  lineage, Join-stage resume and typed mentions. The shared test setup now
  creates a warehouse event only in tests that require it, avoiding a
  misleading implicit fixture dependency. No product behavior changed.
- The complete suite passed from a fresh scratch export: 139 tests in
  607.101 seconds, `OK`. The repairs are committed as MAKE
  `3d1e8e71d864fb626b22222921529679ec7c6980`; `git diff --check` passed.
- WORK's `integration-lock.json` and the Autos manifest now pin this exact
  MAKE revision. No live records, provider processes, site UI, publication or
  service activation were used.
- Next: continue independent Stream/Mach synthetic provider coverage and
  remaining MAKE/BASICS contracts. Owner gates remain in the Q register;
  provider rollout, query-text retention, live capture and BASICS assessment
  execution are not implied by this suite pass.

## Continuation checkpoint — 2026-11-21 (two accepted Joins in one issue Bay)

- Added an end-to-end synthetic MAKE case that stages two separately accepted
  Joins into one shared Bay, builds a package with two duplicate candidates,
  records an explicit include and exclude against those exact items, and
  rebuilds the issue package with exactly one item included.
- The test exercises the native shared-Bay staging command for both Joins;
  an accepted but unstaged Join correctly does not contribute a candidate.
  All six `tests.test_bay_edition` cases pass (18.757 seconds); diff check
  passed. No production data or publication path was used.
- MAKE commit `b8f9a4e4e7747d3c2c4c6cedab4ce5c7c28acd2f`; WORK's integration
  lock and the Autos manifest pin this exact revision.
- This qualifies duplicate-source review for multiple accepted Joins. Broader
  adjustment/rerun lineage, multiple distinct included stories, Operations
  correlation, and internal publication destination remain separate gaps or
  owner gates.

## Continuation checkpoint — 2026-11-21 (multiple distinct stories in one Bay)

- Added a second shared-Bay integration case using two separately accepted
  Joins with distinct event IDs. After explicit per-item include decisions,
  rebuilding the same issue package produces both stories, each with one
  source Join and no duplicate ambiguity.
- The multi-story case and duplicate-source case both pass, and all seven
  `tests.test_bay_edition` tests pass in 20.142 seconds. This is synthetic
  package/staging evidence; no publication occurred.
- MAKE commit `3a79d037d114f72f5643c2c066dec95ad9e1375e`; WORK's integration
  lock and the Autos manifest pin this exact revision. Diff check passed.
- Shared-Bay duplicate handling and multi-story inclusion are now covered.
  Proposal adjustment/rerun lineage, Operations correlation, and the internal
  publication destination remain outstanding.

## Continuation checkpoint — 2026-11-21 (streaming question-context scans)

- MAKE plan, apply and state now validate the append-only question-context
  journal line by line. Plan/apply retain an idempotency-key set and at most the
  matching replay event, rather than materializing every event body and the
  raw journal file. State retains its requested page. Full-chain validation
  remains linear in time and key-set memory; no index or constant-time claim is
  made.
- Added a test that fails if plan/apply fall back to the old full-materializing
  reader. All five `tests.test_question_workflows` tests passed, followed by
  the full scratch-export suite: 142 tests in 447.521 seconds, `OK`. The
  executable change is MAKE `9b6525f51d5c0b8fdd9fb7242af8daf82b513f8c`;
  documentation follow-up is `88dcebd59c5cd0f3aa0a077df0fe88dcfddd6605`.
- WORK's integration lock and the Autos manifest pin the current MAKE
  revision. No native question data, live service, provider, schedule or UI
  was used. The change reduces event-body memory; it does not remove the
  per-journal linear scan or resolve ownership/refinement policy questions.
- Next: continue the independent provider-fixture and MAKE/BASICS work while
  keeping Q-AB-01/02/03/05/06/12/13/14 and the other owner gates explicit.

## Continuation checkpoint — 2026-11-21 (installed provider versions rechecked)

- Read-only `--version` checks confirm the installed Codex (`0.171.0`), Claude
  Code (`2.1.81`), Grok (`1.0.52`, build `0920c8169e27`) and Cursor
  (`2026.10.16-e3cb207`) CLIs still match WORK's 2026-11-20 capability table.
  Codex printed its known PATH-alias warning in the read-only checkout but
  returned its version successfully.
- No provider process was launched with a prompt, and no provider event output
  or transcript was read. This confirms local availability/version only; the
  structured-help snapshot and sanitized versioned event fixtures still need
  qualification under the Stream provider plan.
- Re-exported the clean Mach HEAD
  `fb54e33b5f660c855addf6dc4a3516bd131edb05` and ran all 20
  `tests.test_run_records` cases in 1.153 seconds from
  `/example/home/main-disk-work/scratch/mach-provider-qualification-fb54e33/`.
  This confirms current synthetic parser/runtime assertions, not exact output
  from the installed provider CLIs.
- A scratch-only synthetic profile of the question-context readers processed
  20,000 hash-linked events (11.24 MiB): materialized `_read` used 51.16 MiB
  peak traced memory and 2.363 seconds; streaming `_scan` used 3.66 MiB and
  2.119 seconds. The repeatable runner is
  `/example/home/main-disk-work/scratch/profile_question_context_scans.py`. This
  demonstrates lower event-body memory, not constant memory: both paths retain
  idempotency-key metadata and scan the full journal.

## Continuation checkpoint — 2026-11-21 (question hygiene scan scaling)

- MAKE now normalizes each active question once and reuses character-count
  upper bounds and `SequenceMatcher` sequence-2 indexes in the pair scan. A
  reference-comparison test confirms the optimized output matches the prior
  pairwise comparator, and a guard confirms one normalization per question.
- Seven `tests.test_question_workflows` tests pass. Full MAKE discovery passed
  144 tests in 412.539 seconds from a scratch export of commit
  `9f519fbf008eac0057a5f31bfe57228b5482821e`.
- In a same-process synthetic comparison, old/new scan times were 1.712/1.178
  seconds at 100 questions, 6.964/4.833 at 200, and 14.991/10.739 at 300;
  both found zero candidate pairs. The repeatable runner is
  `/example/home/main-disk-work/scratch/profile_question_bank_hygiene.py`.
- The scan remains pairwise and quadratic; the 300-question case still takes
  about 10.7 seconds. Automatic hygiene refresh remains off pending further
  scale/device qualification and Q-AB-12. WORK's integration lock and Autos
  manifest pin MAKE `9f519fbf008eac0057a5f31bfe57228b5482821e`.

## Continuation checkpoint — 2026-11-21 (shared Bay adjustment and rerun paths)

- Added two synthetic end-to-end MAKE cases. Proposal-only adjustment now has
  explicit test evidence that it links exact source/output Join proposals,
  marks the prior Join superseded, creates a pending replacement in the same
  Bay, and returns that replacement to native review. Full rerun evidence links
  the attached Join to the exact prior and replacement Dispatch hashes while
  leaving the Join unsuperseded.
- The focused adjustment/rerun cases pass; all 15 Bay edition, event and issue
  package projection tests pass in 29.612 seconds. The code path itself did not
  change; test-only MAKE commit `4e2ee82` contains the new coverage and the
  complete-suite evidence remains 144 tests at `9f519fb`. No integration pin
  changed because the executable package bytes are unchanged.
- No real records, publication, service or provider were touched. Next: resume
  the independent Stream/Mach and question/BASICS gaps; external provider
  capture remains gated by its owner policy decisions. Operations attempt
  correlation remains unqualified.

## Continuation checkpoint — 2026-11-21 (Stream collector-time adapter coverage)

- Mach's bounded reader receipt timestamps are now directly asserted for
  Claude, Grok, Cursor and Codex JSONL adapters. Each adapter maps start/finish
  events to the collector sample covering the line end, leaves provider
  `occurred_at` empty when absent, and omits synthetic query text from
  normalized events.
- All 21 `tests.test_run_records` cases passed in 2.626 seconds from the clean
  scratch export `/example/home/main-disk-work/scratch/mach-provider-time-8c34ff3/`.
  Test-only commit: Mach `8c34ff3`; no provider was invoked or version pin
  changed. Exact provider envelopes and installed-version qualification remain
  provisional/pending.
- Next: continue Stream's local recorder recovery and MAKE-to-Operations
  correlation work. Live capture stays behind query-text/privacy policy and
  exact-provider qualification gates.

## Continuation checkpoint — 2026-11-21 (current MAKE source-export blocker)

- Re-ran MAKE's committed-tree exporter against current review HEAD
  `4e2ee82bd9b9bf3e8ee444bd95abfb3095fd1fc0` with the existing external
  eight-rule private-marker policy. The manifest selected 174 files; export
  was refused before writing an archive due to 15 files with 56 findings.
- Findings remain in generic HTTP user-agent lines, calendar delivery
  destinations/repository pointers, question-region maps and regional-news
  domain defaults/company examples. The report identifies paths, rule IDs and
  counts only; a redacted line audit confirmed the categories without printing
  marker values. Full report: `/example/home/main-disk-work/scratch/make-public-export-9f519fb/stderr.json`.
- This scan does not establish that the selected regional configuration is
  universal or appropriate to publish. Q-PUB-01 still needs the owner to
  distinguish public domain contracts from company-specific dictionaries.
  No repository, archive delivery, remote or publish action occurred.
- Next: continue code work outside the export boundary decision; keep the
  latest scan as the baseline for a later efficient scrub pass.

## Continuation checkpoint — 2026-11-21 (Tasktivity duplicate-delivery concurrency)

- Added a temporary-store test that delivers the same `task.create` payload and
  idempotency key from eight concurrent threads. Exactly one result is new;
  every response resolves to one task, and the store contains one task event
  and one durable request receipt.
- All 28 Tasktivity service, sync and BASICS tests passed in 4.164 seconds from
  the clean scratch export `/example/home/main-disk-work/scratch/tasktivity-concurrent-duplicate-dccd0fd/`
  at WORK commit `dccd0fd`. No service or schedule was activated; no live store
  was used.
- This qualifies concurrent in-process duplicate delivery on the local SQLite
  store. It does not qualify cross-process or multi-device writes, long-running
  lock contention, disk interruption, or scheduled sync. Next: continue
  independent service implementation and preserve the open recovery/transfer
  decisions in this map.

## Continuation checkpoint — 2026-11-21 (Tasktivity atomic write recovery)

- Added failure injection that aborts the `task_events` insert after Tasktivity
  begins a task create. The failed operation leaves no task, event or receipt;
  removing the injected fault and retrying with the same request key creates
  exactly one task. This confirms the mutation and idempotency receipt share a
  rollback boundary.
- The full focused Tasktivity service/sync/BASICS set passes 29 tests in 4.497
  seconds from clean scratch export
  `/example/home/main-disk-work/scratch/tasktivity-atomic-rollback-914bbc4/` at WORK
  commit `914bbc4`. No service or schedule was enabled and no live store was
  used.
- Together with the prior concurrency case, this qualifies same-process
  duplicate races and an injected mid-create failure. Cross-process/device
  contention, real power loss and filesystem failure remain unqualified.
  Continue with independent Stream and MAKE gaps; Q-OP-01 and Q-OP-02 still
  gate source transfer and scheduled handoff.

## Continuation checkpoint — 2026-11-21 (current Operations source qualification)

- Re-qualified the current Workwarrior Operations source at
  `bdec3515997a934ed71d76fef4fdf367669a396e` from the clean scratch export
  `/example/home/main-disk-work/scratch/operations-current-bdec351/`.
- The Workwarrior smoke gate passed all 12 cases; the focused Operations suite
  passed 23 tests in 8.708 seconds, and the Bundy/lens-mathematics suite passed
  12 tests in 0.095 seconds. This includes the recent bounded Claude retry
  category and numeric-field validation. No provider was invoked.
- This qualifies current synthetic service behavior, not installed service
  use, live Stream intake, source history transfer or scheduling. Q-OP-01 still
  blocks moving the service into WORK or changing its governed source pin.

## Continuation checkpoint — 2026-11-21 (MAKE fetch writer to Operations intake)

- Added a reproducible scratch-only integration runner at
  `/example/home/main-disk-work/scratch/qualify_make_fetch_operations.py`. It invokes
  MAKE's actual `Fetcher` and `FetchActivity` writer with a mocked
  `fixture.invalid` response, then uses the actual Operations CLI and a new
  temporary SQLite store to preview/apply the journal twice.
- Four MAKE events produced four Operations source receipts and four stored
  events. The repeat delivery returned the same receipt IDs and added no rows.
  The exact URL was present only in MAKE's separate private URL map and absent
  from the activity journal and Operations store. No outbound network request
  was made.
- Qualified code revisions: MAKE `4e2ee82bd9b9bf3e8ee444bd95abfb3095fd1fc0`
  (test-only commit beyond executable package pin `9f519fbf008eac0057a5f31bfe57228b5482821e`)
  and Workwarrior Operations `bdec3515997a934ed71d76fef4fdf367669a396e`.
  This does not authorize live capture or settle Q-AB-05's query/request text
  retention policy. Q-OP-01 still gates source transfer/pin changes.

## Continuation checkpoint — 2026-11-21 (Tasktivity cross-process duplicate delivery)

- Added a synthetic four-process `task.create` race against one temporary
  Tasktivity SQLite store. All processes submit the same request key and
  payload; exactly one result is new, all resolve to one task, and the store
  contains one task event and one durable receipt.
- All 10 `tests.test_tasktivity_service` cases passed in 3.566 seconds from the
  clean scratch export `/example/home/main-disk-work/scratch/tasktivity-multiprocess-current-v2/`.
  The new test uses Python's `spawn` process mode and exercises the current
  WAL, full-sync and busy-timeout configuration. No live store or service was
  used.
- This closes the same-host, separate-process duplicate-delivery gap only. It
  does not establish multi-device coordination, prolonged lock contention,
  abrupt power-loss behavior, or filesystem-failure recovery. Q-OP-01 still
  gates moving Operations source/history into WORK; Q-OP-02 still gates a
  scheduled handoff worker. Continue with independent Stream/Mach recovery and
  MAKE lifecycle evidence.

## Continuation checkpoint — 2026-11-21 (Stream recorder failure isolation)

- Added a synthetic local-process case where both Mach activity appends fail.
  The command still returns its actual exit status and output, records process
  start/end timing, and marks `activity_capture_status` as
  `recorder-unavailable`.
- All 22 `tests.test_run_records` tests passed in 1.205 seconds from clean
  scratch export `/example/home/main-disk-work/scratch/mach-recorder-failure-current/`.
  Test-only Mach commit `206716a` contains this case. No provider was invoked
  and no live capture was enabled.
- This demonstrates that recorder failure does not mask the work result; it
  does not qualify repair of a torn final JSONL line or host/device power-loss
  recovery. Continue with the remaining Stream observer/correlation gates and
  other independent MAKE system gaps; provider capture policy remains subject
  to Q-AB-04/05/06/13.

## Continuation checkpoint — 2026-11-21 (Bay timing-receipt contention)

- Added a synthetic failure-injection case for the ordinary Bay event apply
  path. The primary `bay.opened` event remains in the hash-chained journal when
  all three completion-receipt replans encounter journal contention; the
  caller receives `operation_timing_recorded: false` and the bounded
  `journal_changed_after_three_replans` reason.
- The focused Bay event, edition and issue-package projection suites passed
  all 16 tests in 26.676 seconds from clean scratch export
  `/example/home/main-disk-work/scratch/make-bay-timing-contention/`. MAKE test/doc
  commit `03077d0`; executable code and integration pins did not change.
- This qualifies the bounded telemetry failure behavior and representative
  synthetic Bay flows, not live multiwriter contention, crash recovery or
  field performance. Continue with independent system gaps; internal
  publication still needs Q-CL-02 and Operator-site UI remains parked.

## Continuation checkpoint — 2026-11-21 (Operations JSONL interrupted-tail recovery)

- Operations' Mach and MAKE-fetch readers now intake only newline-terminated
  rows. If EOF contains a partial row, previews report its line and byte count
  without returning its bytes or modifying the source. The cursor remains on
  that line, so completing the producer append allows an ordinary retry.
  Malformed complete rows continue to fail strict validation.
- Four synthetic recovery tests passed, covering both producers, source
  preservation, preview visibility, resume after completion, strict rejection
  of malformed complete records, and actual preview/apply/resume into a fresh
  Operations store with exactly two stored events. The existing 23 Operations
  tests also passed from scratch in 8.551 seconds. Clean scratch package
  `/example/home/main-disk-work/scratch/operations-jsonl-tail-recovery/` confirmed
  all 13 declared package files exist and `operations-service capabilities`
  runs. Workwarrior source commit `c82cce3`; end-to-end test follow-up
  `f6d657d`.
- The governed WORK Operations pin was not changed under Q-OP-01. This
  qualifies intake-level recovery for partial final lines; it does not cover
  storage power loss, multi-device writes, or a live Stream feed. Next continue
  other unblocked gaps while preserving the source-transfer decision.

## Continuation checkpoint — 2026-11-21 (Mach interrupted activity append recovery)

- Mach now checks the activity journal under its existing exclusive file lock
  before each append. If the final row lacks its newline, it copies that exact
  tail to a private unique sidecar, fsyncs the sidecar and containing directory,
  truncates the journal only after that backup is durable, then appends the new
  event. Complete earlier rows remain intact. If backup durability fails, the
  original journal remains byte-for-byte unchanged and provider capture is
  marked unavailable. JSON serialization now refuses non-finite values.
- All 24 `tests.test_run_records` tests passed in 1.270 seconds from the clean
  scratch export `/example/home/main-disk-work/scratch/mach-partial-tail-recovery-v4/`.
  Synthetic tests cover recovery, private sidecar permissions, preserved
  source bytes on backup failure, concurrent appends and existing failure
  isolation. Mach commit `0a736f7`; no provider ran.
- Together with Operations `c82cce3`, this supports producer recovery and
  consumer resume for partial final JSONL rows without discarding their bytes.
  This does not simulate real device power loss or guarantee arbitrary
  filesystem behavior; live capture remains disabled behind Q-AB-04/05/06/13.

## Continuation checkpoint — 2026-11-21 (MAKE question-context interrupted-tail recovery)

- MAKE question-adjustment context now reports an incomplete final row without
  exposing its contents. An append plan binds the tail hash and recovery ID;
  apply revalidates under the question lock, durably preserves the exact bytes
  in a private sidecar, then truncates only the incomplete row and appends the
  new event. Failed backup or directory sync leaves the journal unchanged and
  allows retry. Malformed complete rows still fail chain validation.
- All 10 focused `tests.test_question_workflows` passed in 1.282 seconds from
  clean scratch export `/example/home/main-disk-work/scratch/make-question-context-tail-recovery-v4/`.
  Synthetic coverage includes successful repair, private file/directory modes,
  changed-tail refusal, and backup-sync failure with successful retry. MAKE
  commit `8b0173c`.
- This closes one local crash-tail gap in high-volume question context. It does
  not qualify arbitrary filesystem power loss, concurrent writers outside the
  lock contract, or live capture. Continue with independent Stream/MAKE gaps;
  retain Q-AB-04/05/06/13 and the other owner gates, and keep Operator UI,
  Workwarrior personal telemetry, and Ollama mapping parked.

## Continuation checkpoint — 2026-11-21 (qualified MAKE pin refresh)

- The clean scratch export of MAKE `8b0173c677a0705b4f0d302ce62e3c1f5ac6b1af`
  passed the full suite: 150 tests in 414.891 seconds, `OK`. This includes
  question-context interrupted-tail recovery plus the existing MAKE contracts.
- WORK's integration lock now pins that exact MAKE revision. Autos' isolated
  repair worktree manifest pins the same SHA (`9e1196e`); Autos model loading
  and deterministic plan generation accepted it. Autos' packaged-plan test
  had a stale expected Operations SHA; the assertion now matches the manifest
  (`6406f0f`) and passes in isolation.
- The attempted full Autos suite is not qualified: it reported eight remote
  fetch errors for fixture refs unavailable from the remote, plus one
  pre-existing skipped test. The stale Operations-pin assertion was the one
  local failure and is fixed. No further remote retries were made. These
  errors do not implicate MAKE or the local pin validation, but Autos still
  needs a self-contained scratch fixture for those fetch cases before its full
  suite can pass offline.
- No source was pushed or deployed. Next continue an independent unblocked
  system gap; retain the documented owner gates and keep Operator UI,
  Workwarrior personal-productivity telemetry, and Ollama mapping parked.

## Continuation checkpoint — 2026-11-21 (Autos MAKE-owned transfer qualification)

- Autos' Dispatch transport fixture still modeled a separate `na-research`
  source even though the packaged system now makes MAKE the sole source of
  research code. The fixture now builds an invented code-only MAKE package,
  points both native source roles at that repo, and uses only a temporary home
  for deployment and worker state. This makes fetch/receive/retry coverage
  self-contained and exercises the intended source boundary. Autos commit
  `b5204cc9e6c2a460f141235a17d1e401261aaac8`.
- The full Autos suite passes: 31 tests in 3.361 seconds, one existing skip.
  The Ops pin expectation was updated to the manifest's exact current revision;
  the packaged-plan test also passes individually. Autos' manifest pins MAKE
  `8b0173c677a0705b4f0d302ce62e3c1f5ac6b1af` (`9e1196e`).
- WORK's integration lock now pins the qualified Autos revision and qualified
  MAKE revision. No remote repo was created, pushed, or published, and no
  deployment or live research occurred. Next continue with remaining gaps that
  do not require owner choices; preserve the open owner decisions and parked
  Operator UI, personal Workwarrior telemetry, and Ollama mapping.

## Continuation checkpoint — 2026-11-21 (Bay timing authority and docs reconciliation)

- Reconciled the WORK Bay history proposal and MAKE lifecycle map with current
  code: issue-item adjustment/history, package revision lineage, shared-Bay
  composition, and local `operation.completed` elapsed-time paths have
  synthetic coverage in the 150-test MAKE suite. These measurements are
  command-apply diagnostics, not useful-effort evidence, live Operations
  attempts, or production qualification. Bay closure still has no post-close
  event; live Operations correlation remains absent.
- The earlier proposal text asserted that Bay timing was not recorded and that
  these paths remained unqualified. It now states the implemented behavior and
  separates the remaining cross-service contract. Sequencing was updated to
  mark completed local work and keep owner gates/deferred work distinct.
- Added Q-BAY-01: decide whether Bay keeps its elapsed durations as local
  diagnostics when Operations attempt links are added, or whether Operations
  becomes the only attempt-timing authority. Recommendation: Operations owns
  attempt identity/outcome; any retained Bay duration is explicitly an
  apply-path diagnostic. Asked the owner for direction; no code behavior
  depends on the answer yet.
- `git diff --check` passes. This was documentation-only; no additional tests,
  live data, provider, service, publication or deployment was run. Continue
  with an independent Stream/MAKE gap while Q-BAY-01 is pending.

## Continuation checkpoint — 2026-11-21 (Stream structured-help snapshot)

- Read-only `--version`/`--help` checks reconfirm current installed versions and
  advertised launch modes: Claude `2.1.81` (`-p`, `stream-json`, plan mode,
  partial-message option); Grok `1.0.52` (`--single`,
  `streaming-messages-json`, plan mode, partial-message option); Cursor
  `2026.10.16-e3cb207` (`-p`, `stream-json`, plan mode); Codex `0.171.0`
  (`exec --json`, read-only sandbox).
- Grok's help explicitly says partial mode emits incremental text/thinking
  deltas. This strengthens the reason to keep that flag disabled pending
  Q-AB-14 and sanitized output evidence. The help snapshot is recorded in
  `docs/stream-provider-fixture-coverage.md`.
- No prompt, provider session, transcript, or JSONL stream was generated or
  read. Help flags prove advertised options only; exact versioned event
  envelopes remain unqualified. No code or provider configuration changed.
  Continue with local contracts and keep live capture behind Q-AB-04/05/06/13/14.

## Continuation checkpoint — 2026-11-21 (Mach structured-capture memory)

- Implemented optional bounded stdout chunk return in Mach's provider capture;
  structured provider parsing consumes the deque incrementally, and private
  transcript retention writes from chunks while preserving its 8 MiB cap.
  Existing callers continue to receive the joined string by default.
- Focused `test_run_records.py` scratch export: 26 tests passed. Synthetic
  64 MiB capture: 67,108,815 bytes retained without truncation; peak traced
  memory 68,026,837 bytes (~64.9 MiB), down from the earlier 134,317,719-byte
  (~128.1 MiB) baseline; elapsed 0.413 s on the final implementation.
  `git diff --check` passes.
- The full scratch suite ran, but is not a clean qualification: failures include
  stale generated BASICS/docs/sheet indexes, a ShellCheck warning, and
  gateway/subsystem fixtures whose mock output does not match structured
  provider JSONL. These broad failures were not changed in this slice; focused
  provider/run-record tests pass.
- Final diff review and focused scratch tests are complete. Mach commit
  `c2fff4b` records the four-file implementation locally; it was not pushed.
  Continue with Stream recorder/recovery and Operations correlation gaps.
  Provider envelope/live-capture gates remain closed; no publish, push, deploy,
  or service activation occurred.

## Continuation checkpoint — 2026-11-21 (MAKE public synthetic test surface)

- MAKE's source-only export now permits a manifest to select an exact test
  path while keeping all unselected tests and every `fixtures/` path excluded.
  The public manifest includes only the generic `tests.test_public_export`
  policy suite and its package initializer. Its fixture git identity is neutral;
  it creates disposable repositories with invented values, not user research or
  operational records. The archive README documents the test command and says
  that this is not MAKE's full private regression suite.
- MAKE commits `ed4fade`, `f577440` and `79012c7` contain the implementation,
  neutral test identity and packaged-test execution coverage. All nine
  `tests.test_public_export` tests pass, including extraction and execution of
  a synthetic test from a scratch archive; `git diff --check` passes.
- Re-ran the committed-tree export at `79012c7` with the existing external
  eight-rule policy. The manifest scans 176 selected files and selects the
  generic test, but export remains refused: 23 finding entries across 15 paths
  (56 matches under five rules). Findings remain in regional/company source;
  no archive was created. Q-PUB-01 still governs which region schemas and
  examples should be generalized or externalized. No export was published,
  and WORK/Autos pins were not changed while this source remains blocked.
- Next, continue source-boundary work that does not invent a public domain
  policy; keep the exact unresolved resource/generalization choices in Q-PUB-01.

## Continuation checkpoint — 2026-11-21 (Workwarrior Stream interval scale)

- Ran the current `ww stream intervals` CLI against a scratch-only synthetic
  log of 100,000 boundary events (8.85 MB). It returned 50,000 intervals,
  zero malformed rows, and a 12.15 MB JSON result in 1.098 s; measured maximum
  child RSS was 248,412 KiB. Direct projector profiling peaked at 96,430,889
  traced bytes and 4.83 s (tracemalloc enabled). A 20,000-event case used
  1.77 MB input, 19.2 MB traced peak, and 0.957 s. Both source and CLI-copy
  hashes matched, and the input was read-only.
- Runner and disposable fixtures are at
  `/example/home/main-disk-work/scratch/profile_ww_stream_intervals.py` and
  `/example/home/main-disk-work/scratch/ww-stream-interval-scale/`. No Workwarrior
  source or personal telemetry code changed; no live Stream data was read.
- This qualifies an actual CLI path and a bounded synthetic scale on example-host-a's
  16 GB host only. It does not establish performance on the 7.4 GB ThinkPad,
  under memory pressure, or for much larger logs. Keep device/resource
  qualification open and do not add an index or external-sort design without
  evidence from a representative target.
- Added Q-WW-01 for the supported log-size/runtime/memory budget and whether a
  read-only synthetic qualification can run on the ThinkPad. BASICS has a
  separate implementation dependency beyond Q-BS-02: an owner-selected,
  version-pinned first Software Profile rule set with concrete command/device/
  network evidence mappings. Logged as Q-BS-03; do not invent assessment
  automation or infer required/advisory status from the draft profile.

## Continuation checkpoint — 2026-11-21 (public identity scrub requirement)

- Owner direction: public `babbworks` copies and outward-facing Assemble copy
  must contain no Example Organization naming or references. Treat this as a
  required identity scrub across selected files, examples, tests, manifests,
  generated copy, and any history proposed for publication; do not rely on the
  existing private-marker scan alone.
- Keep private `service-data` and internal research records outside public
  selections. This instruction does not authorize creating repositories,
  pushing, or publishing. Public source preparation still requires a complete
  file and history review and separate approval for each remote action.
- Next: incorporate a generic organization-identity exclusion check into the
  export preparation workflow and record it in the relevant private release
  checklist, without placing this private naming rule in public source.

## Continuation checkpoint — 2026-11-21 (public export path-identity screening)

- The common WORK source exporter now applies its built-in, manifest, and
  external private-identifier rules to selected archive paths as well as file
  contents. Findings identify path versus content location without recording
  matched text; any finding still blocks archive creation.
- This is a generic mechanism; identity markers remain in the private policy
  supplied for a particular review. It screens only the selected committed
  tree. A complete public-copy review still needs history scanning, manifest
  review, and human inspection of the exact candidate. No public archive was
  created, and no test suite was run for this change.

## Continuation checkpoint — 2026-11-21 (Publish destination sequencing)

- Owner accepts the Publish direction: separate destination delivery from the
  Operator site's presentation, preserve edition lineage, and record an
  authorization and delivery receipt. Design the destination and contract in
  tandem with remaining Publish work after the other system work is cleared.
- No destination, authentication, access, retention, or receipt contract has
  been selected. Q-CL-02 remains open; do not implement a destination yet.

## Continuation checkpoint — 2026-11-21 (Mach activity interval projection)

- Operations now projects Mach process, turn, and tool start/finish events into
  reconstructed source-activity intervals. Stable interval references are
  derived from run, event activity reference, and activity kind; native task
  status and Operations attempt outcomes remain untouched. Completion events
  without a captured start remain in the raw event history and do not invent an
  interval or invalidate unrelated interval projections.
- When provider output has no native event timestamp, collector-observed time
  is used before Mach's later record-write time, with the selected time basis
  retained on each interval boundary. Mach process elapsed time or paired
  collector monotonic elapsed time is reported separately from wall-clock
  interval duration. Terminal event type and outcome remain visible so an
  incomplete or interrupted capture cannot appear as an ordinary successful
  completion in the interval view. A completion with no captured start is
  surfaced in `unpaired_boundaries` as well as preserved in raw history.
- Mach's process start and completion now include run-relative monotonic
  boundaries. If UTC moves backward while monotonic boundaries still establish
  order, the projection retains a `timing_anomalies` record with measured
  monotonic duration and excludes that activity from wall-clock totals. Other
  unproven backward transitions remain invalid history. Unpaired boundaries
  and timing anomalies respect selected time, actor, and object filters.
- Mach commit `418eaca13c083ad6cd68ca6a24a242e5de9dfee7` records the process
  monotonic boundaries. Operations/Workwarrior commit
  `5cf3ef33893a6b47d15e31d47537e19c619f6389` adds the interval projection and
  diagnostics. Regression coverage is committed as Mach
  `ea804d66295c6382ddfb1e68fe7802949296f901` and Workwarrior
  `479f71c7d97d34eb86262f9210203d98976af098`.
- Scratch qualification passed: Mach `tests/test_run_records.py` (26 tests),
  Operations `test_operations.py` (23), intake recovery (4), and interval
  projection (3), and source telemetry (6). The telemetry regression now
  expects unmatched finish events to remain diagnostic evidence while a
  changed-actor finish still fails validation (Workwarrior commit `e8e32f9`).
  Two initial focused test invocations also ran in maintained checkouts before
  being repeated in scratch; they used synthetic fixtures and temporary stores
  only. No provider or external session was run. Provider parsers, external
  session capture, user-task correlation, and provider query-text policy remain
  behind Q-AB-04/05/06/13/14. WORK and Autos pins remain unchanged pending
  review of the next integration handoff.

## Continuation checkpoint — 2026-11-22 (MAKE fetch monotonic boundaries)

- MAKE `501e50b3ef7e5aba2a5375118a1bf1ea35af1dd1` adds per-run
  `collector_elapsed_monotonic` on each FetchActivity envelope. Its existing
  completed-request `elapsed_monotonic` remains the duration. Operations
  `b6cee77dd3ff4917a7ec2c7bf2e8136fc7dc2e7e` validates and carries the boundary
  offset into reconstructed intervals.
- Scratch qualification passed for the MAKE envelope (1 test) and Operations
  intake recovery (4), store (23), source telemetry (6), and fetch timing
  intake/projection (2). The combined fetch projection covers a fabricated UTC
  rollback with monotonic ordering. The full MAKE suite was interrupted after
  memory pressure was observed (4.1 GiB available and swap 14/15 GiB used); no
  failure had been reported. No live fetch or provider was run. Three initial
  focused test invocations ran from maintained checkouts before scratch reruns;
  they used synthetic fixtures and temporary stores only.
- No WORK or Autos source pin changed. MAKE and Operations implementation is
  local and not published. Continue with integration review and remaining
  system gaps; keep UI work parked and owner decisions in Q-AB/Q-OP/Q-BS/Q-CL.

## Continuation checkpoint — 2026-11-22 (Tasktivity exact-commit qualification)

- Exported exact WORK commit `c3bc4428c9742c62b8fdfb985a45f3b056ef50b4` to
  `/example/home/main-disk-work/scratch/tasktivity-current-qualification/` and ran
  `tests.test_tasktivity_service`, `tests.test_tasktivity_sync`, and
  `tests.test_tasktivity_basics`: 30 tests passed in 73.648 seconds. Coverage
  includes standalone checkpoint restore, exact export hashes, source-store
  boundary enforcement, idempotent task/sync receipts, and BASICS selection
  authority. No live store or provider was used.
- The same test command was briefly started from the maintained WORK checkout
  and interrupted after three cases; it used synthetic fixtures and temporary
  stores. The scratch copy then completed all 30 tests. Preserve this execution
  note rather than treating the interrupted source invocation as qualification.
- The earlier 29-test checkpoint remains historical evidence. Current focused
  qualification is 30 tests on exact `c3bc442`. No installation, public
  publication, source pin, or service deployment occurred.

## Continuation checkpoint — 2026-11-22 (Operations ownership transfer)

- WORK now owns the sole maintained Operations implementation. Its local
  package commit is `f1b0c46816a130b10f40069cffa8d1c28fea3f26`; Workwarrior
  cleanup/forwarder is `b70e308c1e98553fad5d3ddcc98b0dca0a7bf141`; Autos'
  code-only deployment recipe is `9c8818778ccb5d5cbe56fd20b3b57e845afe8fcc`.
  The filtered source history retains 31 relevant commits; see the transfer
  receipt and per-commit map above. WORK's final transfer record is
  `afc6cb1`.
- Focused service, activity-intake, timing/lens, direct command and
  compatibility-forwarder checks passed only in disposable scratch exports.
  Autos static syntax and manifest validation passed; Autos tests and install
  did not run. Nothing was installed, pushed or published, and no live store
  was touched.
- MAKE's `services/operations` is documented as its adapter to the
  WORK-owned Operations Service; its native event mapping and optional
  Workwarrior projection remain in MAKE. Follow-on work is isolated end-to-end
  MAKE enrollment/attempt/return qualification against the transferred package.
  Keep live capture gated by Q-AB-05/06/13 and scheduled sync by Q-OP-02.
  Public fetchable pins still require the approved copy/scrub and repository
  review. Operator UI remains parked.
