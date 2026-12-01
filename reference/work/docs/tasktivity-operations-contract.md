> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Tasktivity and Operations Service boundary

Status: owner-confirmed service boundary, updated 2026-11-22. Tasktivity and
Operations have exact code-only package inventories and separate contracts and
stores. Operations history is now in WORK; Workwarrior retains a compatibility
forwarder. The transferred package passed 50 Python tests and five focused
BATS checks in scratch. Neither service is installed; the local Autos feature
branch now routes the package from WORK, but its pins remain unpushed and are
not yet stranger-fetchable.

## Service roles

**Tasktivity**, owned by WORK, is the system of record for planned work and
accepted task lifecycle. It owns tasks, task status, task history, provenance,
and the human/agent review queues for proposed changes.

**Operations Service**, also part of WORK, is the system of record for
execution activity. It owns assignments, human and agent attempts, heartbeats,
attempt outcomes, returns, usage, operational events, and agent disposition
recommendations. One Tasktivity task may link to many Operations attempts.

The services have independent versioned contracts and stores from the first
implementation. Deploying them together is allowed; direct reads or writes to
the other service's store are not. Workwarrior remains optional, but its role is
broader than a task-list projection: when enabled, its stream and telemetry
capabilities should be captured and exchanged through an adapter, linked to
Operations assignments/attempts and Tasktivity task IDs. `ww operations` is a
separate adapter boundary; it must not make Workwarrior's stream a second
authority for Operations outcomes or Tasktivity status. `ww stream` reliability
and the exact event/telemetry mappings remain an explicit implementation gap.

## Accepted shared values

Tasktivity accepted task status:

`proposed`, `ready`, `in_progress`, `waiting`, `review`, `done`, `canceled`,
`archived`.

An Operations attempt outcome:

`succeeded`, `partial`, `no_change`, `failed`, `interrupted`, `returned`.

An agent disposition recommendation:

`complete`, `review`, `continue`, `revise`, `wait`, `escalate`, `stop`.

Recommendations and attempt outcomes never silently change accepted Tasktivity
status. Explicit policy may accept a subset of recommendations automatically;
record the policy and actor for every resulting status transition. Uncertainty
is a separate attributed note/field, not a disposition value.

## Provenance and review

Every task records who created it, how it entered the system, and the history of
authorization. Required filter facets:

- origin: agent-proposed, agent-created-under-direction, human-entered, or
  imported;
- authorization: none, human-directed, or human-approved;
- actor identity and timestamp for creation, direction, approval, and later
  status changes.

Human-entered and human-directed tasks are distinct. An agent proposal later
approved by a person remains distinguishable from a task that person entered
or explicitly directed. UI tags may be derived from these immutable facets;
free-form tags cannot replace or rewrite provenance.

Task creation starts with authorization `none`. A later `task.authorize` event
records human approval or direction against the current task revision. The local
CLI requires a `human` actor kind for that operation, but actor labels remain
caller-asserted until an authenticated Operator/API identity boundary is added.
Mutation actors use exactly `{kind, id}`; IDs are bounded to 500 characters and
must not have surrounding whitespace. Revision preconditions require a positive
JSON integer (booleans are rejected). This validates the envelope, not the
identity or authority of the named actor.

## Optional BASICS work selection

WORK may attach `assemble-basics-selection/v1` as a typed entry in the task's
`references` array. Tasktivity validates its mode, pinned standard metadata,
named profile or criteria, lifecycle points, selection attribution and
timezone-bearing timestamp. It exposes recognized entries under
`basics_selections` with a canonical selection hash. Because references are
part of the task revision, changing a selection creates ordinary revision and
event history without a second BASICS store.

Selections are optional and can be scoped by `work_package_id`; a task can
carry one per independently reviewable package. `off` carries no profile,
criteria or lifecycle points; `light` names a checklist or criteria; `profile`
names a profile and its rule IDs. A selection controls which assessments MAY
run. It does not itself create an assessment, approve an exception, authenticate
the selector, or confer factual, Join or publication authority.

The BASICS document remains the rule source. MAKE must consume the exact task
selection and preserve its hash through preparation, Dispatch and artifact
assessment. That cross-service propagation is not implemented by this
Tasktivity slice. Tasktivity v1 records a selection as part of a task revision;
it does not yet provide a pending review state for BASICS changes. Until that
review contract is settled, agents must not change the selection on a
human-directed or human-approved task without explicit owner direction.

Tasktivity also recognizes `assemble-basics-assessment/v1` references and
projects them under `basics_assessments` with a canonical assessment hash. Each
assessment binds the exact selection hash, lifecycle point, target identity and
artifact hash, per-rule result/requirement, hashed evidence references, assessor
attribution and timestamp. Its selection hash must resolve to the current or
historical selection in the same task's append-only revision events. This keeps
old assessments interpretable when the active selection changes. Validation
does not authenticate the assessor, prove that evidence exists, or decide
whether a finding is correct. Assessment references record evidence; they do
not approve a task, fact, Join or publication. This implementation is local and
unqualified.

## Ownership and exchange

- Tasktivity owns task ID, accepted status/revisions, provenance, comments and
  task-level review decisions.
- Operations owns assignment ID, attempt ID, source event ID, attempt outcome,
  usage/return receipt and agent recommendation. It stores Tasktivity IDs as
  revision-bound references, not as copied task records. The current Operations
  increment records these references and recommendations in its own receipts;
  Tasktivity delivery and task-creation requests require a separate retryable
  adapter and are not implied by recording the reference.
- An Operations request to create a Tasktivity task uses a stable request key.
  Retrying the same key and payload returns the original receipt; changed
  payload under that key is refused. The Tasktivity Operations adapter derives
  this key from the Operations instance and assignment ID. The created task is
  tagged `agent_proposed` or `agent_directed`, starts at `proposed` with no
  human authorization, and retains the Operations assignment reference and
  `created_via` provenance.
- When a task is created for an existing Operations assignment, the caller
  stores the returned Tasktivity ID/revision back through the Operations
  `link-task` plan/apply action. The Operations service never reads the
  Tasktivity database.
- If Tasktivity commits a mutation but the Operations acknowledgement is
  interrupted, the unacknowledged source is retried. Tasktivity's stable request
  key returns the original receipt; the adapter can then finish the Operations
  acknowledgement without creating a second task or suggestion.
- An Operations recommendation enters a Tasktivity suggestion queue with its
  originating Operations instance and attempt ID and exact task revision. Acceptance/rejection is a
  Tasktivity decision. The adapter derives a stable key from Operations
  instance and attempt ID; retrying the same payload returns the original
  receipt, while changed payload under that key is refused.
  Accepting a suggestion requires its exact task revision to remain current.
  If the task has changed, acceptance is refused but a human can still reject
  the stale suggestion by explicitly binding rejection to the current task
  revision; that append-only review event records the revision inspected and
  that the suggestion was stale. A fresh recommendation must be submitted
  against the new task revision.
- MAKE retains all native research, Dispatch, digest, Join and Bay records.
  Operations references their IDs/hashes. A downstream failure retries
  reconciliation by source identity; it never repeats a committed MAKE action.
- Workwarrior projections carry both service IDs and their own projection
  receipt. Workwarrior cannot change Tasktivity status or Operations history by
  editing a mirrored task.

## First local interface shape

Use the WORK service conventions: versioned JSON request/response envelopes,
installed argument-vector commands, explicit external data roots, preview/apply
for mutations where an action has meaningful side effects, stable request
identity, and human-readable export/checkpoint files. These are local process
boundaries first; HTTP, queues and distributed leases are not prerequisites.

Candidate protocol names: `tasktivity-service/v1` and
`operations-service/v1`. Candidate initial Tasktivity operations: capabilities,
task.create, task.get, task.list, task.revise, task.status, task.authorize,
suggestion.submit, suggestion.list, suggestion.review, export. Candidate initial Operations operations: capabilities,
assignment.create, attempt.start, attempt.heartbeat, attempt.finish,
attempt.get, attempt.list, task.create-request, task.suggest-disposition,
observe, export.

These operation names are a bounded starting proposal, not frozen API promises.
Implementation should first ship task create/read/list/status history and
Operations task linkage plus attempt outcome/recommendation. Broader Linear-like
features (projects, cycles, dependencies, Pulse, custom workflows and views)
remain later slices after this core operates independently.

The first local CLI records actor and provenance values supplied by the caller;
these are attribution data, not authenticated authority. A later Operator/API
boundary must derive human approval identity natively before human-approved or
human-directed actions are treated as verified.

## Decisions still needed before implementation

1. Which non-task element types may Operations create in the first increment?
   Recommended: create Task records only; retain checkpoints and decisions as
   linked references until their lifecycle and approval semantics are specified.
2. Should the first Tasktivity store be transactional SQLite with a documented
   portable JSON export/checkpoint, matching Operations' proven local pattern?
   Recommended: yes.
3. Should the first install expose the services as two commands under WORK, or
   should Operations code immediately move to its own source repository?
   Recommended: separate commands/contracts/stores now; keep source placement
   in WORK for Tasktivity and defer moving Operations source until its contract
   is implemented and the provider extraction is bounded.

## Acceptance for the next coding slice

1. Tasktivity can create, read, list and status-transition a task with full
   provenance and append-only history, without Linear or Workwarrior.
2. Operations can link multiple human/agent attempts to that task, record the
   agreed outcomes, and submit a revision-bound disposition recommendation.
3. Task creation and suggestion delivery are idempotent under retries.
4. A human can inspect and accept/reject a suggestion without the accepted task
   status being overwritten by the agent's recommendation.
5. Both services can export their own records and retain independent stores.

## Local Tasktivity command

The first implementation is a local argument-vector command. Its exact code-only
package is declared in `services/packages.json`; the launcher resolves its
installed release path so an Autos command symlink works outside the source
checkout. Its service core enforces that the resolved SQLite store is outside
the source checkout both at initialization and on later direct service opens.
Every mutation prints a preview and plan hash;
repeat the same request with `--apply --plan-sha256 HASH` to apply it. Mutations
also require a stable `request_key` in the JSON input for safe retries.

```sh
bin/tasktivity capabilities
bin/tasktivity --store "$TASKTIVITY_STORE" init
bin/tasktivity --store "$TASKTIVITY_STORE" init --apply --plan-sha256 HASH
bin/tasktivity --store "$TASKTIVITY_STORE" service task.create --input task.json
bin/tasktivity --store "$TASKTIVITY_STORE" service task.get --input request.json
bin/tasktivity --store "$TASKTIVITY_STORE" service suggestion.list --input queue.json
# Operations handoffs use the same preview, then --apply --plan-sha256 HASH.
bin/tasktivity --store "$TASKTIVITY_STORE" service operations.task-create --input operations-task.json
bin/tasktivity --store "$TASKTIVITY_STORE" service operations.suggest-disposition --input operations-suggestion.json
# One read-only outbox sweep by default; add --apply only after reviewing it.
bin/tasktivity-operations-sync --operations-command PATH --operations-store PATH \
  --scope-json '{"organization":"ORG","instance":"INSTANCE","profile":"PROFILE"}' \
  --tasktivity-command PATH --tasktivity-store PATH
```

`operations.task-create` requires an Operations instance, stable request ID,
agent actor, title, and origin (`agent_proposed` or `agent_directed`). A
directed task also requires a `direction_reference`; either origin may carry an
assignment ID. The task starts proposed and with authorization `none`; its
provenance records the Operations request, direction reference and optional
assignment. The adapter uses a deterministic key from instance plus request
ID, so the same request replays the original receipt and changed content is
rejected. A separate human `task.authorize` action records approval or
direction.

For a request tied to an existing Operations assignment, take `task_id` and
revision from the returned Tasktivity task receipt, then plan/apply Operations
`link-task` with the current assignment pin and
`{"service":"tasktivity-service/v1","task_id":"TT-…","revision":1}`.
That records the link without crossing store boundaries.

`operations.suggest-disposition` requires the Tasktivity task ID and revision,
Operations instance and attempt IDs, agent actor, disposition and reason. It
uses a deterministic key from instance plus attempt ID. Tasktivity verifies
that the task is still at the referenced revision; it stores a pending
suggestion and never applies the suggested status. These commands are explicit
handoffs. `bin/tasktivity-operations-sync` reads the Operations outbox and
previews by default. With explicit `--apply`, it submits each handoff and
records its receipt in Operations. After interruption, rerunning the command
reuses deterministic Tasktivity keys and Operations receipt keys. Failures
remain pending and are reported for review; item-level errors include the
source ID, failing service stage, structured error code when the service
provides one, and a bounded message. A timeout or unavailable command is
reported with an adapter code. These fields aid diagnosis but do not classify a
failure as safe to retry or authorize changing the source record. No background
schedule is added. A sweep-level failure that prevents reading the outbox keeps
the existing top-level `error` message and adds `stage` and `code` fields.
Malformed or unrecognized individual outbox items are reported without
aborting unrelated items; an invalid or non-advancing page cursor fails closed
instead of repeating a page indefinitely. Each CLI sweep reads at most 100
Operations records per page to bound the handoff's batch size; it follows the
stable cursor until all pending pages are drained.

The first slice supports tasks and a revision-bound suggestion queue. The
`operations.task-create` and `operations.suggest-disposition` operations are
explicit adapter entry points; callers pass records across the service
boundary and never share stores. They use Tasktivity's preview/apply CLI and
deterministic request keys, so a caller can retry after a lost result. The
one-shot `bin/tasktivity-operations-sync` command consumes Operations outbox
records and stores acknowledgements in Operations. It is manually invoked and
does not run as a background service. Each suggestion identifies its
Operations instance and attempt. Actor/origin labels are caller-asserted in
this local implementation; they are not an authentication or approval
mechanism. Export writes a `tasktivity-export/v1` portable JSON snapshot to a
new path. It includes store identity, tasks, task and suggestion histories, and
idempotency receipts with stored results, so an inspection or migration can
retain retry identity. It refuses to overwrite an existing file or write into
the source tree. The CLI streams each table from one SQLite read transaction
and writes rows incrementally; peak memory follows the largest row, not the
total export. One unusually large record can still require equivalent memory.
The returned SHA-256 matches the exact file bytes, including its final newline.
Use the SQLite checkpoint instead when exact database recovery is required.

## Store checkpoint and recovery

Tasktivity can create a standalone SQLite checkpoint through SQLite's online
backup API. Checkpoint creation is previewed and bound to the source store,
destination and current store summary; applying requires the exact plan hash.
The destination is new and cannot overwrite the source or an existing file.
`verify-checkpoint` opens the checkpoint read-only and checks SQLite integrity,
foreign-key consistency, standalone journal mode, the Tasktivity protocol
marker, required tables, record counts, a logical database hash and file hash.
The logical hash is calculated from a consistent SQLite read transaction so a
same-row-count change in the live WAL invalidates a stale checkpoint preview.
These checks establish structural readability, not authenticity or semantic
correctness of every event.

Restore writes a verified checkpoint to a new path, rechecks that the input did
not change after preview, and verifies the copied bytes. It never promotes or
replaces the active store. Operators must inspect the restored path and decide
separately whether it should become a service's configured store.

```sh
bin/tasktivity --store "$TASKTIVITY_STORE" checkpoint --out "$TASKTIVITY_BACKUP"
bin/tasktivity --store "$TASKTIVITY_STORE" checkpoint --out "$TASKTIVITY_BACKUP" \
  --apply --plan-sha256 PLAN_HASH
bin/tasktivity verify-checkpoint --input "$TASKTIVITY_BACKUP"
bin/tasktivity restore-checkpoint --input "$TASKTIVITY_BACKUP" \
  --out "$TASKTIVITY_RESTORED_STORE"
bin/tasktivity restore-checkpoint --input "$TASKTIVITY_BACKUP" \
  --out "$TASKTIVITY_RESTORED_STORE" --apply --plan-sha256 PLAN_HASH
```

No store is initialized, copied, or replaced by a preview.
The no-store `tasktivity capabilities` command lists these checkpoint commands
and their effects for local setup tooling.
