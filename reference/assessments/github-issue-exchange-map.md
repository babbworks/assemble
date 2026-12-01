> **Imported reference — working-file-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../docs/IMPORT-POLICY.md).

# Assemble GitHub issue exchange map

**Status:** Architecture extension draft 0.1 · **Prepared:** 2026-11-21  
**Authority:** Companion to `assemble-file-and-decision-index.md` v1.0. The master index remains the canonical lifecycle and ownership index. This file adds a focused map of issue exchange points; it does not create runtime endpoints or change service ownership.

## 1. Purpose and scope

This map treats an issue as an external work record that can be imported,
linked, updated, used to trigger bounded work, or used to report a result. It
distinguishes the system that owns a record from services that copy or project
parts of it.

The immediate focus is software and hardware product work, where an issue may
coordinate a person, repository, GitHub Actions workflow, Copilot, another
connected service, Workwarrior, WORK/Tasktivity, MAKE, and Publish. The same
pattern may be useful for other domains. News scanning can use issue-triggered
work, but its questions, Dispatches, research outputs, and Join decisions remain
MAKE-native.

This draft separates:

- **Observed now:** behavior evidenced in the local Workwarrior review branch
  and the Assemble master index / service sources.
- **Proposed:** a design direction for connecting those services.
- **Open:** an owner, contract, policy, or implementation detail that needs
  evidence or an owner decision.

“Issue exchange” includes GitHub Issues, but GitHub issue IDs are provider
identities, not Assemble task, Dispatch, Join, or release identities.

## 2. How this extends the master architecture index

The issue flows cross existing master-index layers; they do not form a new
parallel lifecycle:

| Master index | Issue-exchange relevance |
|---|---|
| L00, F001–F004, H001–H003 | Owner, company/product/repository context, work profile, authority and external relation policy |
| L02, F009–F013, T003 | WORK task ownership, Operations assignment/attempt/receipt, optional Workwarrior projection |
| L05–L07, F026–F042, T006–T008 | Authorized Dispatch, execution, return and digest; an issue event cannot bypass these gates |
| L08, F043–F047, T009 | Join proposal, review, authorization, isolated staging and receipt |
| L09, F048–F055, T010–T011 | Bay and issue-package decisions; package inclusion does not imply GitHub publication |
| L10, F056–F060, T012/T014 | Build, release decision, destination delivery and read-only projections |

The [Sitesical projection crosswalk](sitesical-assemble-projection-crosswalk.md)
addresses how Sitesical may display native records and present bounded actions.
The [Workwarrior service-to-core-tool index](workwarrior-service-core-tool-index.md)
maps Workwarrior service surfaces to standalone tools. This map addresses where
issues enter, leave, trigger work, and report results. Neither makes a site a
system of record.

## 3. Actors and record owners

| Actor/service | Owns or controls | Issue-exchange role |
|---|---|---|
| GitHub repository / Issues | GitHub issue IDs, title, body, labels, state, comments and timestamps | External work record and event source; repo permissions govern GitHub effects |
| GitHub Actions / Copilot / other automation | Their run, job and output records under their provider | May be triggered by GitHub events; may report through GitHub or a declared adapter. No Assemble execution authority follows from an issue event alone. |
| Workwarrior / Taskwarrior | Workwarrior's local profile and Taskwarrior task records; Workwarrior's link/sync state | Imports through Bugwarrior or explicitly links a task to an issue for opt-in two-way sync |
| Bugwarrior | External-service retrieval and mapping behavior, configured per Workwarrior profile | One-way import into Taskwarrior. It does not itself grant Workwarrior two-way write authority. |
| WORK / Tasktivity | Company task identity, revision, commitments, provenance and review decisions per the master index | Candidate owner for issue-derived company work, but a live GitHub adapter and exact Tasktivity implementation/store are not yet established by inspected evidence. |
| Operations | Assignment, attempts, usage, outcomes, receipts and operational event records per the master index | Candidate owner for dispatched automation and durable attempt/failure evidence; exact company-wide implementation boundary remains to be reconciled. |
| MAKE | Questions, preparation, Dispatch, run/return, digest, Join and related production records | Could accept issue-derived requests through a declared intake and owner review; an issue must not directly become an authorized Dispatch. |
| Join / target service | Change proposal, review, authorization, stage and target-native writes | Could connect reviewed repository work to an issue/PR, but no general GitHub issue-to-Join adapter is established here. |
| Publish / destination | Build artifacts and checks; destination release/send/deploy receipt belongs to the destination owner | A GitHub Release or Pages deployment would be a separate destination contract and release action, not an incidental effect of issue sync. Current destination policy is open in the master index. |
| Operator / Sitesical | No underlying business records | Could show relation configuration, work queues, sync health and review actions by invoking their owner services. It must not keep a competing sync ledger. |

## 4. Exchange-point register

| ID | Flow | Direction | Current status and evidence | Boundary / next design question |
|---|---|---|---|---|
| GX-01 | Bugwarrior configured external sources → Taskwarrior | Inbound, one-way | **Observed:** Workwarrior routes `ww issues pull` / `i pull` to Bugwarrior. Bugwarrior 2.1.0 is installed, but each installed profile only names `my_tasks` under `[general]` and lacks a provider target section; no live import is configured or verified. | Which repositories/services are enabled for each operator? What issue filters, field ownership, priority mapping, schedule/manual trigger and duplicate policy are declared? A configured integration must not be inferred from shared GitHub UDAs. |
| GX-02 | GitHub issue ↔ explicitly linked Taskwarrior task | Bidirectional, opt-in per task | **Observed:** `enable-sync <task> <issue> <repo>` links an existing issue; `push`, `pull`, `sync`, and `status` operate on enabled links. The user guide has the operator create the GitHub issue before enabling sync. | Keep the exact field contract and conflict policy visible. Is issue creation from a task desired later, or does an operator always create/select the issue first? |
| GX-03 | GitHub issue event → GitHub Actions / Copilot / external automation | GitHub-internal trigger | **Platform capability / Assemble integration not established:** repository automation can be configured separately from Workwarrior. | Identify accepted event types, workflow permissions, deduplication, actor identity, approval gates, output evidence and loop prevention. An issue label/comment must not implicitly authorize arbitrary work. |
| GX-04 | GitHub workflow result → GitHub issue | Automation to provider record | **Possible external pattern, not verified as an Assemble adapter:** a workflow could post a comment, add/remove labels, or change state. | Define a machine-readable result envelope and distinguish status, evidence, proposed changes and human-authored content. Identify whether a workflow may close/reopen an issue and under what policy. |
| GX-05 | GitHub issue → WORK/Tasktivity task | Inbound candidate | **Proposed; no current Assemble GitHub-to-Tasktivity endpoint verified.** Workwarrior's Taskwarrior tasks are not assumed to be Tasktivity tasks. | Establish Tasktivity service/store/API, native task identity and revision, dedupe key, authorized intake, owner review and external relation registry. |
| GX-06 | WORK task / Operations assignment → GitHub issue or workflow | Outbound candidate | **Proposed; no current general WORK-to-GitHub dispatch adapter verified.** | Declare whether this creates an issue, comments on a linked issue, or triggers a separate workflow. Bind actor, repository, exact effect, permission scope, idempotency key and receipt. |
| GX-07 | MAKE request or approved Dispatch → GitHub automation | Outbound candidate | **Proposed; MAKE's bounded lifecycle exists, but this connection is not evidenced as implemented.** | Intake must bind to an exact MAKE request/Dispatch revision. Preserve preparation, BASICS, authorization, budget, executor, return and digest gates. A GitHub issue may carry a reference, not become the Dispatch manifest. |
| GX-08 | GitHub issue/PR result → MAKE return, digest, Join proposal | Inbound candidate | **Proposed; no generic callback is established.** | Treat automation output as untrusted return material. Validate artifact hashes and lineage; receive through MAKE return/digest; require Join review/authorization before target writes. |
| GX-09 | Reviewed Join / Bay issue package → GitHub issue/PR | Outbound candidate | **Proposed; no shared editorial Bay-to-GitHub integration established.** | Choose the owner and meaning of the GitHub artifact: discussion link, issue, PR, or immutable package. Record per-item decisions, package revision/hash and destination response. Do not conflate GitHub issue closure with Join acceptance. |
| GX-10 | Publish output → GitHub Release / Pages / repository | Destination candidate | **Open in master index:** Publish builds/checks drafts; destination/release policy and delivery receipt are not established. | Specify destination owner, public/private visibility, release decision, exact build hashes, rollback/update semantics and delivery receipt. Build success is not release approval. |
| GX-11 | Sync/automation failures → Operator review queue | Event/receipt projection | **Gap to design:** CLI-level errors and sync state exist, but a durable cross-service review queue with retained failed-operation records is not established. | Store failure and retry records with the owning integration/Operations service; Sitesical can project unresolved work and invoke a bounded retry or adjudication operation. |

## 5. Current Workwarrior exchange contract (observed)

The source for this subsection is the uncommitted review branch
`agent/builder/sync-bugwarrior-audit` in the Workwarrior review worktree. Its
changes are not a released contract until reviewed and merged.

### 5.1 Bugwarrior one-way import

The Issues command routes `pull` to Bugwarrior, whose configured services
import into the active Taskwarrior profile. The branch's integration code
separates Bugwarrior-specific GitHub identity fields from Workwarrior's own
two-way link fields when warning about overlapping ownership. It uses
Taskwarrior profile environment selection to isolate the import.

The code route and profile contract are present, and Bugwarrior 2.1.0 is
installed. The installed profile configs lack a `[my_tasks]` provider section,
so no live one-way import has been run. A source scope and credential policy
must be selected before configuring an isolated import profile. The Workwarrior
wizard normalizes `owner/repo` filters to namespace-relative repository names,
rejects a different owner, disables the separate account-wide issue feed, and
excludes pull requests.

This is a one-way provider relation, not a general policy registry. The current
evidence does not demonstrate an Assemble-wide operator registry that records
all external relations, source authority, per-field ownership or company
priority rules. That is a design gap, not a reason to replace Bugwarrior.

### 5.2 Workwarrior two-way GitHub link

The local service links a Taskwarrior task to an already existing GitHub issue
by repository and issue number. Current mappings include description/title,
Taskwarrior status/GitHub open-or-closed state, priority labels, user tags and
annotations/comments. System tags are excluded. Selected label UDAs are
configured in `config/label-uda-map.yaml`.

Selected UDAs such as `goals`, `deliverables`, `risks` and `notes` are
configured in `config/body-uda-map.yaml` and serialized inside the marked
`ww-metadata` block in the GitHub body. This is Taskwarrior UDA data with a
distinct body encoding; it is not all UDAs and does not mean Taskwarrior's UDA
feature itself is a GitHub body field. Surrounding body prose should remain
untouched by the block update.

The service stores per-task snapshots in profile-local sync state and uses
those snapshots to detect changes. The documented conflict default is
last-write-wins. This provides automatic convergence but can overwrite
independent edits, depends on timestamp comparison, and loses the losing value
unless another history preserves it. The live test exercised a conflict case;
it does not establish that all content types are safely mergeable.

The installed `gh 2.23.0` rejects `stateReason` in `gh issue view --json`.
The review branch now retrieves GitHub REST `state_reason` with `gh api` and
normalizes it for the mapper. Mocked tests cover this path; live REST retrieval
after the code change still needs verification because the local GitHub token
is invalid.

New sync baselines carry a fingerprint of the body and label UDA maps. Sync
fails closed if that fingerprint is absent or stale, and the configuration
rejects a UDA assigned to both representations. The explicit
`ww issues rebaseline <task-id> --accept-current-state` command refreshes only
the comparison snapshot after the operator reviews both sides; it does not
write either system.

Recommended future policy: classify fields as single-owner, mergeable, or
review-on-conflict. Three-way set merge may work for labels/tags; metadata can
be merged per key when both mappings and baseline are available; simultaneous
edits to the same scalar or body key should be surfaced; free prose should use
three-way merge or explicit review rather than invisible overwrite. Comments
are append-only and need stable source IDs/markers for idempotent replay.

### 5.3 Local GitHub CLI compatibility

The review-branch integration adapts Workwarrior's `gh` invocations to the
installed CLI behavior. On this machine, `gh --version` reports 2.23.0
(2023-02-27). The Workwarrior code was changed; the upstream GitHub CLI source
was not changed or upgraded. An upgrade could add supported response fields,
but it does not justify invoking unsupported CLI command shapes. Workwarrior
should keep using documented CLI operations or an explicitly versioned API
fallback, with the chosen compatibility range recorded in its tool index.

## 6. Durable operation record and Operator review

A sync command can partially affect GitHub or Taskwarrior before a later field
or comment operation fails. The branch improves error propagation and avoids
advancing the baseline on failed writes, but CLI output alone is not a durable,
reviewable case record. A draft cross-service contract is in
`docs/overviews/sync-failure-receipts-proposal.md` in the Workwarrior review
branch; it remains unaccepted pending Assemble ownership, authorization,
retention, and relation identity decisions.

Each attempt should produce or link an immutable operation record containing:

- `relation_id`, source and destination service, profile/repository scope;
- source-native task/issue IDs and revisions/snapshot hashes;
- operation ID, idempotency key, direction, requested field/comment effects;
- actor and trigger basis (human, schedule, GitHub event, workflow/service);
- attempt time, result per effect, external response IDs, and error category;
- whether either side may already have changed and which baseline was retained;
- retry count/eligibility, next action, reviewer, resolution and resolution event.

The source integration owns this record or writes through the declared
Operations/outbox contract. A shared Operator/Sitesical view may aggregate
unresolved failures, stale syncs, conflicts, rate limits and permission errors
from native records. It should show last successful sync, freshness, coverage,
partial effects, and an exact link to the native task/issue. Retry and conflict
resolution must call the owner service with an idempotency key and bind to the
observed source revisions; the site must never silently edit its projection.

## 7. Relation policy needed for operator-specific systems

Represent each configured external relation as a versioned policy owned by the
appropriate WORK/Operations or integration service. At minimum it should state:

1. provider and account/organization/repository scope;
2. record kinds and identity mapping (including provider-native IDs);
3. direction: inbound-only, outbound-only, or bidirectional;
4. event trigger and whether it is manual, scheduled or event-driven;
5. filters, creation/deduplication rule, and field-level authority/mapping;
6. priority/routing behavior and whether imported work is auto-accepted or
   awaits owner review;
7. conflict, deletion/closure, comment, retry and rate-limit policies;
8. credential reference, least-privilege scope and data sensitivity;
9. owning service, operator, policy revision, audit and revoke behavior.

“Priority” must be explicit and typed: it can mean Taskwarrior priority,
company/product urgency, service-level ordering, or a GitHub label. These are
not interchangeable. Policy should map between them only when the owner has
defined that relationship.

## 8. Proposed end-to-end patterns

### Pattern A — Issue imported for operator work

GitHub/GitLab/Jira → Bugwarrior or a declared provider adapter → Taskwarrior
inbox/profile → operator triage → optional accepted WORK task/Operations
assignment. Capture provider identity and import receipt. Keep the configured
relation inbound-only unless a separate policy explicitly enables a write-back
path.

### Pattern B — Task linked to existing GitHub issue

Operator selects or creates the issue in GitHub → explicitly links it to a
Taskwarrior task → Workwarrior syncs configured fields/comments when invoked →
partial failures and concurrent edits remain reviewable. Do not imply that
`enable-sync` creates an issue or dispatches automation.

### Pattern C — Issue event requests bounded Assemble work

GitHub event → authenticated/idempotent integration intake → WORK/Tasktivity
record proposal and/or Operations assignment → operator review/acceptance →
MAKE request/preparation → frozen, authorized Dispatch → provider execution →
validated return/digest → Join proposal/review/stage → optional Publish build,
release and delivery decisions. Each transition uses the native owner and
records a receipt. Issue events alone never skip authorization gates.

### Pattern D — Automation reports work back

GitHub Actions/Copilot or another provider records a run and its evidence →
adapter captures event/run identity, artifact hashes and completion status →
MAKE/Operations receives the return through its contract → operator reviews
failure, conflict or result → any issue comment/label/closure is a separate
bounded effect and is recorded. Avoid loops by carrying origin/correlation IDs
and suppressing echoes of changes made by the integration itself.

## 9. Cross-cutting service requirements

Any future issue exchange should preserve these invariants:

- **Owner boundaries:** GitHub owns its issues; Taskwarrior, Tasktivity,
  Operations, MAKE, Join and Publish keep their own record authority.
- **Namespaced identity:** provider/account/repository/issue number plus
  provider URL is a relation key, not a replacement for native Assemble IDs.
- **At-least-once delivery:** use durable cursors/outboxes, idempotency keys,
  replay and duplicate detection; do not claim exactly-once cross-service work.
- **Partial failure truth:** record per-effect results, keep the previous
  baseline on incomplete operations, expose uncertain partial effects, and
  provide bounded retry/reconciliation.
- **Conflict transparency:** preserve both observed versions and the baseline;
  do not let timestamps silently erase a conflict that requires judgment.
- **Least authority:** separate read, comment, label/state update, task create,
  assignment, Dispatch authorization, Join stage and Publish release scopes.
- **Provenance:** retain event source, actor basis, occurrence/receipt times,
  payload hash or field delta, policy revision and native response receipt.
- **Privacy:** do not project private issue bodies, source URLs, credentials,
  transcripts or unrestricted provider payloads into a broad Sitesical corpus.
- **Bounded automation:** issue text is untrusted input. It can request work;
  only owner policies and human/service gates authorize effects.
- **No false global order:** cross-provider timestamps and event feeds give
  best-effort display order, not a distributed transaction or causal proof.

## 10. Workwarrior service-to-core-tools index: audit result

The review branch adds a per-service-to-core-tools index to Workwarrior's
overview and site navigation. `config/dependencies.yaml` remains the authority
for version floors and install strategy; the index maps service boundaries,
direction, and data ownership without duplicating those versions.

The immediate gaps visible in this area are:

- the Issues/GitHub sync requires `gh` and `jq`, but they are not listed in the
  inspected `config/dependencies.yaml` tool list;
- Bugwarrior is listed as an optional dependency, while the Issues feature has
  two distinct adapters with different directions and write authority;
- standalone-tool relationships and their profile/config/data boundaries are
  not collected in one service-oriented index.

Remaining index work: decide whether `gh` and `jq` should become explicit
optional-feature dependencies or remain documented host prerequisites, then
reconcile any change with `config/dependencies.yaml` rather than adding a
second version authority.

## 11. Open decisions and staged work

### Stage 1 — Reconcile authority and relations

- **Done in the review branch:** bind Workwarrior flows and standalone-tool
  boundaries in the service-to-core-tools index; keep release status pending
  review/merge.
- Identify the live Tasktivity implementation/store and Operations ownership;
  keep the master index's unresolved owner questions visible.
- Decide where an Assemble-wide external-relation policy is owned and how it
  maps repository/company/product context to one-way and two-way integrations.
- Keep Bugwarrior as an explicitly configured inbound adapter unless an owner
  approves a separate return route.

### Stage 2 — Define conflict and recovery contracts

- Specify per-field authority and conflict class; assess field/key merge,
  three-way text merge, and review-on-conflict.
- **Drafted, awaiting owner decisions:** operation receipts, outbox, idempotency,
  retry, reconciliation, and review queue design at
  `docs/overviews/sync-failure-receipts-proposal.md`.
- Decide whether Taskwarrior-local review is sufficient initially or whether
  an authenticated Operator/Sitesical projection is the needed cross-service
  review surface.

### Stage 3 — Tool index and compatibility qualification

- Add the service-to-core-tools index, reusing `config/dependencies.yaml` as
  version-floor authority.
- **Done on this host:** installed manifest-pinned hledger `1.52.1` through the
  installed Workwarrior `ww deps install hledger` path. `command -v hledger`
  now resolves to `~/.local/bin/hledger`; the older `/usr/local/bin/hledger`
  `1.50.2` remains installed but is shadowed in the current PATH. The
  dependency stamp records version `1.52.1`, min `1.52`, status `ok`.
- **Done, focused checks:** valuation checks passed 12/12; focused sync,
  Bugwarrior, runner, dependency, and ledger checks passed 140/140 against
  installed hledger 1.52.1. The broader baseline gate reported 57 failures,
  matching its 57-name baseline with no new failures.
- Decide whether `gh` gets an explicit supported-version policy; do not alter
  Workwarrior behavior based solely on a local CLI upgrade.

### Stage 4 — Independent review and regression qualification

- **Done on this branch:** independent review of conflict resolution, partial
  writes, comment idempotency, repository/profile scoping and Bugwarrior
  coexistence; focused and baseline-aware regression evidence recorded below.
- Expand integration cases for both-sides-changed edits, simultaneous
  same-field and independent-field changes, comment replay, interruption after
  remote mutation, retry, closure semantics, and unsupported CLI/API fields.

## 12. Evidence snapshot and references

This draft was prepared from the following local sources on 2026-11-21:

- Assemble master: `assemble-file-and-decision-index.md` v1.0 and its SVG.
- Related broad diagrams: `../assemble-system-diagram.png` and
  `../assembly-system-freeflow-1.jpg`.
- Sitesical design: `sitesical-assemble-projection-crosswalk.md`.
- Workwarrior review branch: `services/custom/github-sync.sh`,
  `lib/shell-integration.sh`, `lib/bugwarrior-integration.sh`,
  `lib/github-api.sh`, `lib/taskwarrior-api.sh`, `lib/sync-pull.sh`,
  `lib/sync-push.sh`, `lib/sync-bidirectional.sh`,
  `lib/github-sync-state.sh`, `lib/annotation-sync.sh`,
  `config/body-uda-map.yaml`, `config/label-uda-map.yaml`,
  `config/dependencies.yaml`, and the GitHub sync/Bugwarrior guides.
- Local executable versions: `gh 2.23.0`, `hledger 1.52.1` at
  `~/.local/bin/hledger` (older `1.50.2` at `/usr/local/bin/hledger` is
  shadowed), `task 3.4.1`, and Bugwarrior `2.1.0`. The current `gh` token is
  invalid, so current live GitHub flows remain unverified.

This file is a design/index artifact. It does not claim that the proposed
Assemble/GitHub endpoints, Operator review queue, relation registry, or
Tasktivity adapter are implemented.

### Independent sync review findings and disposition (2026-11-21)

An independent read-only review found the following issues. The review branch
addressed them with code and mocked regressions where noted:

1. **Mapped metadata-only changes could be skipped.** Local detection omitted
   mapped body/label UDAs; GitHub-side metadata-block-only changes are also not
   compared. Projection-aware detection is implemented and mock-tested.
2. **Closure reason was lost.** The CLI query cannot request `stateReason`;
   REST `state_reason` fallback is implemented and mock-tested, with live API
   verification still blocked by invalid authentication.
3. **Timestamp parser and caller needed a failure contract.** Fractional seconds
   and timezone offsets are not covered by fallback parsing; resolution
   failure now fails closed and is tested.
4. **Comment polling relied on array counts/slices.** Deletion, reordering,
   truncation and pagination can miss/replay comments despite storing IDs for
   already selected comments. Stable ID discovery and synthetic multi-page
   migration tests are implemented; actual GitHub ordering still needs live
   verification.
5. **Bugwarrior live import remains unverified.** Version 2.1.0 is installed,
   but provider target configuration and operator source scope are missing.
6. **Failure review is not a durable queue yet.** Error propagation and
   baseline retention are useful safeguards, but console output and
   logs do not capture a structured per-effect operation record. A cross-system
   proposal now exists; service ownership and policy decisions remain open.

The reviewer also noted that count baselines and comment IDs must remain
consistent; branch tests verify synced comment IDs survive successful baseline
refreshes. The source worktree is writable and the changes remain uncommitted.

The baseline-aware full regression gate subsequently completed outside the
sandbox: 57 failures matched the 57-name baseline, with no new failures. The
dependency stamp now prefers active instance state and migrates an older
source-checkout stamp when no instance stamp exists.

### Continuation update (2026-11-21)

The source worktree became writable and the branch now contains the service-to-
core-tools index plus Workwarrior navigation links. Branch-local fixes and
focused mocked tests cover mapped-UDA detection, timestamp failures, stable
comment IDs, preservation of comment sync IDs during baseline refresh, and
dependency-state precedence. The focused sync/runner/dependency/ledger set
passes `140/140` against hledger `1.52.1`. The unrestricted full regression
gate reported 57 failures, matching the 57-name baseline exactly with no new
failures.

The live GitHub suite has not been repeated after these changes. `gh auth
status` reports the token at `/example/home/.config/gh/hosts.yml` is invalid; `gh
auth login -h github.com` is needed before the disposable-repository run. The
branch retrieves REST `state_reason` through `gh api`; mocked tests pass, but
post-change live API behavior remains unverified.

Bugwarrior `2.1.0` is installed. The three installed profile configs name
`my_tasks` under `[general]` but do not define the corresponding provider
section. A representative one-way import still needs an operator-selected
external relation/source, isolated Taskwarrior profile and credential policy.
Workwarrior tracks the relation decision as `TASK-ISSUES-005`; durable
per-effect failure receipts and review ownership are tracked as `TASK-SYNC-011`.
The sync baseline now fingerprints map configuration, rejects overlapping
body/label UDA ownership and includes an explicit no-write rebaseline command.
Focused map/rebaseline tests pass 4/4; the dependency migration and sync-state
suite passed 100/100, and the direct push/pull stale-baseline guard is covered
in the 4-test follow-up. Bugwarrior runner, integration safety, and hledger
floor checks pass 23/23. The full baseline gate was started again but stopped
before it produced a comparison; the prior 57/57 baseline match predates these
latest mapping/dependency changes. A synthetic 102-comment migration fixture
passes; actual ordering for an old count-only
baseline still needs live verification. The failure receipt proposal awaits
owner decisions before implementation.

### Continuation update (2026-11-22)

The full elevated regression gate passed all 1,123 tests against installed
hledger 1.52.1. The previous 57-name failure baseline was cleared because every
listed test passed. Subsequent to that broad run, the Bugwarrior GitHub wizard
was corrected to enforce the selected namespace, normalize repository filters,
disable unrelated account-wide imports, and exclude PRs. Its focused suite
passes 5/5 and the smoke suite passes 12/12; the whole suite has not been
repeated after that final wizard change. A narrow isolated configuration with
the same provider options was accepted by installed Bugwarrior 2.1.0's
`bugwarrior uda`; that schema check made no provider request or Taskwarrior
write.

The new failure receipt proposal is
`docs/overviews/sync-failure-receipts-proposal.md` in the Workwarrior review
branch. It proposes Operations-owned receipts/outbox and a review projection,
but still needs an Assemble owner to decide API ownership, authorization,
retention, and relation identity. Live GitHub sync and Bugwarrior imports remain
blocked by the invalid `gh` credential and the absent provider target in the
active profiles.

### Continuation update (2026-11-22): existing Workwarrior Operations receipts

The Workwarrior checkout already implements Operations v1 with scoped
plan/apply request receipts, idempotent request keys, and an append-only
`observe` event journal. `observe` deduplicates a producer/source-event pair and
rejects changed content for a reused identity. This should be evaluated as the
candidate foundation for per-effect sync receipts before specifying a separate
store or API.

This does not close GX-11: Operations receipts attest to an applied Operations
request, not an external GitHub mutation. The service has no GitHub effect
state machine, unresolved-failure projection, or reviewer retry/adjudication
operation. A viable extension needs explicit effect intent/outcome events,
stable relation and effect IDs, observed source revisions, and a safe way to
reconstruct partial outcomes if delivery or recording fails. The remaining
owner decision is whether the contract extends Operations or belongs to
Operator/a dedicated issue-exchange service. Workwarrior's draft is at
`docs/overviews/sync-failure-receipts-proposal.md` on the review branch.
