> **Imported reference — working-file-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../docs/IMPORT-POLICY.md).

# Assemble system file, change, and decision index

**Version:** 1.0 · **Prepared:** 2026-11-21  
**Purpose:** numbered navigation for the services, sequence, files/records,
changes, agent choices, human decisions, and handoffs in the total Assemble
system.

![Vertical Assemble lifecycle and index map](assemble-file-and-decision-index.svg)

## 1. Scope and reading key

This is an exhaustive **system-lifecycle inventory based on the available
architecture and service records**, not a filename dump of every line of code
in every repository. It names stable file/record classes and exact native paths
when known. A future store, interface, or company-specific filename is marked
open instead of invented.

IDs are navigation labels, not runtime identities. Runtime native IDs,
revisions, event IDs, hashes, and receipts remain allocated by their owner.

| Prefix | Meaning |
|---|---|
| L00–L10 | Ordered architecture layers |
| F001–F060 | Files and native record classes |
| C001–C020 | Meaningful record/file changes |
| A001–A018 | Agent/script decision points |
| H001–H018 | Human/owner decision points |
| T001–T016 | Service handoffs |
| N001–N012 | Narrative artifact types |

**Status:** Present = found/implemented in inspected source; Partial = boundary
exists, integration/qualification remains; Planned = agreed but incomplete;
Open = owner choice/identity unresolved; Parked = deliberately deferred.
Present is not a production qualification claim.

## 2. System-wide authority and file rules

1. Each business record has one owning service. Consumers read through its
   contract or a declared, hash-bound snapshot.
2. Narratives are readable projections. They never replace native records,
   reviewer decisions, journals, approvals, or delivery receipts.
3. Lineage uses native IDs, revisions, hashes, and typed relations. Titles,
   paths, timestamps alone, or similar text are not identity.
4. Corrections create a new revision/event/artifact and link the prior bytes;
   never silently rewrite history.
5. Human/agent attribution records who was declared to act; it grants no
   authority by itself.
6. A hash identifies bytes. It does not establish truth, source authority, or
   approval.
7. Exact research URLs and company material remain private. Public code excludes
   service-data, user records, and test records.
8. Stream records observations and clock basis. Time gaps do not imply pauses,
   attention, completion, or useful work.
9. Operations records assignments, attempts, observations, outcomes, and
   receipts. Tasktivity owns tasks and review suggestions. Operations does not
   depend on Workwarrior; its Workwarrior adapter is optional.
10. Linear is optional. WORK/Tasktivity and repo-owned registers are the task
    authority.
11. BASICS is selected per work (`off`, `light`, named profile). Assessments
    report evidence against rule IDs; they do not decide facts, Join acceptance,
    or publication.
12. Operator sites project native state and invoke bounded service operations;
    they do not become a second writer. UI work is parked until system work is
    complete.

## 3. End-to-end sequence

| Seq. | Layer/owner | Main records and changes | Handoff |
|---|---|---|---|
| L00 | Human owner, ABC context, WORK, BASICS | Intent, profile, authority, private store, selected criteria | T001 approved or agent-proposed work request |
| L01 | Autos | Package/source pins, setup preview, install receipt, external config pointers | T002 runnable local services |
| L02 | WORK: Tasktivity + Operations | Tasks, revisions, commitments, assignments, attempts, outcomes, receipts | T003 work/task and execution context |
| L03 | MAKE request/questions | Immutable request, question revisions, compact context, linked candidate, hygiene report | T004 exact selected question snapshots |
| L04 | MAKE preparation + BASICS | Frozen composition, criteria, profile selection/hash, preparation review | T005 readiness evidence |
| L05 | MAKE Dispatch + human/operator + Mach enrollment | Frozen manifest/hash, gate history, assignment and executor | T006 authorized bounded execution |
| L06 | MAKE harness, Mach, providers, Stream | Run journal, provider events, fetch events, output files, sealed report | T007 sealed return package |
| L07 | MAKE returns/digest | Arrival receipt, file hashes, DG revision and disposition | T008 accepted-for-next-stage or rework/reject |
| L08 | MAKE/Join | Exact typed change proposal, validation, native review/authorization, stage receipt | T009 reviewed Join reference |
| L09 | MAKE Bay + issue package | Append-only events, rebuilt state, accepted/pending membership, item choices and immutable package/index/brief | T010 issue-package plan; T011 eligible reviewed package |
| L10 | Publish + destination owner + readers | Build manifest/output/checks/release decision/delivery receipt; read-only projections and navigation | T012 explicitly delivered artifact; T014 reader projection; decisions return to native owners |

Cross-cutting from L02–L10: Stream observations, Operations receipts, Tasktivity
commitments, optional BASICS evidence, common artifact indexes/narratives,
bounded recovery, and exact source lineage.

## 4. Architecture layer register

### L00 — Intent, authority, governance, context

People: owners, reviewers, operators, members, agents, and service processes.
Context: company, product, project, work profile, constraints, permissions,
BASICS selection, and private service-data location. ABC/company-layer work is
planned; the current gaps are question-bank ownership, Join-to-admin writes,
internal publication, ABC-to-MAKE routing, and Autos as front door.

**Decisions:** H001 sets intent/authority; H002 selects profile/private storage;
H003 sets outputs, constraints, budget, acceptance evidence. A001 may classify
the request and show missing inputs; it cannot infer owner intent or authority.

**Records:** F001 source/revision pointers; F002 work profile/scope; F003
external configuration/private store pointer; F004 ABC/company-native intent.

### L01 — Autos setup and service discovery

Autos is intended as the single setup front door. Setup choices should cover
user/profile, company/product/project context, services, local stores, Operator
access, optional Workwarrior, BASICS defaults, and a publication target. The
installer records pointers to private service-data, never copies it into public
source.

**Decisions:** H004 chooses setup options; A002 resolves dependencies and
previews exact packages/effects; H005 approves apply. Service start, scheduling,
repository creation, push, publication, or deployment is a separate action.

**Records:** F005 exact package/source manifest; F006 setup plan/preview; F007
install/upgrade/rollback receipt; F008 external config and private-store refs.
Installation alone does not imply service enablement.

### L02 — WORK, Tasktivity, Operations, optional Workwarrior

Tasktivity owns task identity/revisions/status, commitments, human/agent
provenance, suggestions, and owner review. Operations owns scoped assignments,
attempts, observations, outcomes, usage basis, return metadata, event receipts,
outbox, and source-conflict evidence. Operations is independent of the `ww`
dispatcher. Optional Workwarrior projection writes to personal resource tools;
it does not replace either service.

**Decisions:** A003 creates tagged agent-proposed/direct tasks within its
authority; A004 suggests a disposition; H006 accepts/rejects/revises against an
exact task revision. H007 oversees assignments/outcomes. A005 reports observed
attempt results; status approval remains a Tasktivity decision.

**Records:** F009 Tasktivity external store/export; F010 Operations SQLite store
and event journal; F011 cross-service outbox/ack receipts; F012 bounded Mach or
MAKE-fetch intake preview/apply receipts; F013 optional Workwarrior projection
state.

### L03 — MAKE request, question banks, refinement

Intake captures intent, scope, window, constraints, budget, acceptance criteria,
and missing inputs. Question banks hold versioned profiles. Refinement creates a
linked candidate, never edits/accepts the original in place. Adjustment context
is compact, append-only, and bound to the exact question revision. Company,
product, and project bank inheritance remains open.

**Decisions:** A006 selects questions/proposes rewrite/appends context; H008
owns question wording and candidate acceptance/rejection/supersession; A007
calculates hygiene findings but does not edit a bank. Owner guidance can be
versioned and tuned independently.

**Records:** F014 request document/profile/revision/hash; F015 question profile
and stable identity/revision; F016 linked candidate revision; F017 question
context `events.jsonl`; F018 hygiene JSON + optional narrative; F019 native
question review event.

### L04 — Preparation and BASICS

Preparation binds request to exact question snapshots, support/recipe versions,
methods, budgets, output types, and completion criteria. Stale pins/blockers are
visible before Dispatch freeze. BASICS is `off`, `light`, or named profile;
missing selection is “not supplied,” not implicit `off`. Agents may choose
within guidance on their own unauthorized proposals; they cannot weaken a
human-directed selection.

**Decisions:** A008 composes preparation and flags omissions; A009 chooses a
permitted BASICS strength; H009 reviews readiness/selection. A BASICS
assessment can report rule failures and evidence, never decide truth, Join, or
release.

**Records:** F020 Preparation Bundle revision/composition; F021 exact question
snapshots; F022 reference/recipe/support pins; F023 preparation review; F024
`tasktivity-basics-handoff/v1` task/revision/selection hash; F025
`assemble-basics-assessment/v1` evidence.

### L05 — Frozen Dispatch and authorization

The immutable manifest binds scope, questions, method, input hashes, budget,
expected artifacts, criteria, BASICS selection, and required evidence. Gate and
assignment state remain separate.

**Decisions:** A010 checks completeness/compatibility; H010 authorizes exact
manifest and executor; Mach enrollment confirms its execution boundary. A
manifest is not itself permission to run.

**Records:** F026 native `DP` profile/revision; F027 frozen `dispatch.json` (or
native equivalent) + SHA; F028 assignment/executor enrollment; F029 gate and
approval history; N003 `dispatch-brief`.

### L06 — Execution, Mach, Stream, fetch capture

MAKE's harness journals reserved actions, action finishes, checkpoints,
repairs, and closure. Mach routes commands and captures process boundaries.
Codex, Claude, Cursor, and Grok have provisional metadata adapters; Ollama is
deferred. Occurrence time, collector receipt, and monotonic elapsed time remain
distinct. No reasoning, credentials, or unrestricted tool body enters routine
telemetry.

News Researcher fetch capture records request/cache/attempt/retry/completion,
status/reason/observed bytes, source/request refs, UTC and monotonic timing.
Exact URLs stay in owner-only `request-urls.jsonl`. `fetch-events.jsonl` is
bounded at 100,000 rows or 7 MiB; Operations' importer reads only the metadata
journal and is manual preview/apply, not scheduled.

**Decisions:** A011 runs only frozen authorized work and marks interruption
honestly; A012 normalizes only supported structured provider events; A013
appends Stream observations and never infers attention or successful completion.
H011 stops/retries/redirects by creating linked continuation work; it does not
rewrite the original Dispatch.

**Records:** F030 Mach `activity.jsonl`; F031 private capped transcript, only
when separately required; F032 MAKE run manifest + hash-chained `events.jsonl`;
F033 sealed `report.json`/event head; F034 private `fetch-events.jsonl`; F035
owner-only `request-urls.jsonl`; F036 gather/candidate/output refs and hashes;
F037 run plan/checkpoint/recovery files.

### L07 — Return and digest

Return intake validates and records exactly what arrived. The digest reviewer
decides disposition against the exact result/manifest. A digest is not factual
acceptance, Join authorization, or publication.

**Decisions:** A014 checks structure, hashes, provenance, coverage and
limitations. H012 chooses accept-for-next-stage, rework, reject, or review.

**Records:** F038 News Researcher `result.json`; F039 output files/path/media
type/role/size/hash; F040 arrival receipt; F041 native `DG` revision and input
hashes; F042 review event and attribution; N005 `execution-report`, N006
`return-summary`, N007 `digest-summary`.

### L08 — Join proposal/review/staging

Join forms typed changes and exact proposal bytes; validates structure and
lineage; records native item decisions and authorization; stages into an
isolated target. The target service remains the native writer. Company admin
register adapter waits for schema/ID owner/review classes.

**Decisions:** A015 proposes/validates; H013 reviews exact proposal hash and
accepts/returns/rejects; H014 explicitly authorizes stage/merge where required.

**Records:** F043 Join `JN` revision; F044 proposal bytes/SHA; F045 validation
report; F046 item/review/authorization events; F047 isolated files and
`join-receipt.json`; N008 `join-proposal-summary`.

### L09 — Shared Bay and issue package

A shared purpose-matched Bay holds multiple accepted and pending Joins. Its
append-only journal is the telemetry source; the state projection is rebuildable.
Include/exclude/defer choices and headline/note/details edits are issue-local.
Selective edits stop at operator adjustment or controlled agent/script work;
a full rerun creates new Dispatch/Join lineage.

**Decisions:** A016 groups compatible purpose and proposes contents; H015
retains native Join acceptance state; H016 chooses each issue-item disposition
and editorial field; H017 directs selective repair or full rerun.

**Records:** F048 Bay `events.jsonl`; F049 rebuilt Bay state; F050 immutable
`issue-package.json`; F051 package `artifact-index.json`; F052 issue Markdown;
F053 item decisions/adjustment artifact/events; F054 package-generation event,
revision/predecessor/index digest; F055 operation/timing event refs and source
head; N009 `bay-summary` (planned), N010
`regional-news.issue-package-brief`.

### L10 — Publish and reader surfaces

Publish checks eligible reviewed inputs, integrity, accessibility, rendering,
and selected BASICS evidence. Build readiness, editorial release, send/deploy,
and destination receipt are separate. The internal target remains undeclared.
The existing advanced Operator site is useful; the empty/Blue site's identity
is unconfirmed. UI work stays parked; file viewing is a baseline.

**Decisions:** A017 builds and reports check results; H018 approves editorial
release and send/deploy with exact target and access policy.

**Records:** F056 Publish input/build manifest; F057 outputs in arbitrary
declared formats (text, HTML/PDF, images, tables, CAD/GIS, archives, future
types); F058 check report; F059 human release event; F060 destination receipt;
N011 `publication-summary` (planned), N012 namespaced domain narrative.

## 5. File and record catalog

| ID | File/record class | Owner and normal location | Change/authority rule |
|---|---|---|---|
| F001 | Source repo, commit, package revision/inventory | Owning Git repository | Code changes and provenance; source owner decides |
| F002 | Work profile, scope, constraints | WORK/ABC native store | Human-owned; MAKE reads exact revision |
| F003 | External config/credentials references/private store pointer | User-chosen config root | Secrets stay outside source; one service writer |
| F004 | Company/product/project intention/contract | ABC/company store (future integration) | Company-owned native data |
| F005 | Autos package/source manifest | Autos | Exact source/version, no implicit activation |
| F006 | Install plan/preview | Autos local output | Shows effects before apply |
| F007 | Install/upgrade/rollback receipt | Autos local state | Installed source and resulting revision |
| F008 | External service config/store pointers | External config | Path/reference only, not business records |
| F009 | Tasktivity store/export | External WORK store | Task state, revisions, provenance, suggestions |
| F010 | Operations SQLite/store/event journal | External Operations store | Assignments, attempts, observations, outcomes |
| F011 | Operations↔Tasktivity outbox/ack receipts | Both owning stores | Stable idempotency, independent receipts |
| F012 | Mach/MAKE event-intake preview/apply receipt | Operations command output/store | Bounded source event IDs, no raw provider/url file |
| F013 | Workwarrior projection state | Optional WW profile | Separate and optional projection |
| F014 | Request document/profile/revision/hash | MAKE request store | Submitted intent; not execution authorization |
| F015 | Question profile, stable ID, revision | MAKE question bank | Bank's source of truth |
| F016 | Linked candidate question revision | MAKE question bank | Agent proposes; owner reviews |
| F017 | Question adjustment-context `events.jsonl` | Private MAKE context store | Compact append bound to source revision |
| F018 | `question-bank-hygiene.json`/report | MAKE export package | On-demand now; refresh policy open |
| F019 | Question review decision event | Native question review store | Human/owner controls wording |
| F020 | Preparation Bundle record/revision | MAKE | Composition and readiness |
| F021 | Selected question snapshots/hashes | Preparation package | Exact inputs, no mutable lookup |
| F022 | Reference/recipe/support revision pins | Owning services + prep | Reproducible method context |
| F023 | Preparation review event | MAKE | Review is separate from Dispatch authorization |
| F024 | Tasktivity BASICS handoff/hash | Prep/Dispatch package | Selection is explicit; absent ≠ off |
| F025 | BASICS assessment/evidence | WORK/MAKE references | Selected rules and exact evidence only |
| F026 | Native Dispatch profile/revision (`DP`) | MAKE | Dispatch identity and revision |
| F027 | Frozen `dispatch.json`/manifest + SHA | MAKE run input | Exact execution contract |
| F028 | Assignment/executor enrollment | MAKE/Operations | Bounded actor/executor binding |
| F029 | Dispatch gates/approval history | MAKE/Mach | Actual gate state, not inferred |
| F030 | Mach `activity.jsonl` | `~/.local/state/mach/runs/<id>/` | Minimized `assemble.activity/v1` events |
| F031 | Private provider transcript (if separately needed) | Owner-only local storage | Bounded, never routine Stream output |
| F032 | Harness `run.json`/hash-linked `events.jsonl` | Private run workspace | Source execution journal |
| F033 | Sealed `report.json`/event head | Return package | Integrity evidence, not factual approval |
| F034 | `fetch-activity/fetch-events.jsonl` | External MAKE run workspace | Bounded metadata-only events |
| F035 | `fetch-activity/request-urls.jsonl` | Same workspace, file mode 0600 | Exact URL map private; importer never reads |
| F036 | Gather/source/candidate files and hashes | Private run/archive | Source/ref/evidence chain |
| F037 | Run plan/checkpoint/recovery/output files | External run workspace | Resume/retention evidence |
| F038 | Return `result.json` | MAKE return store | Exact arrival summary |
| F039 | Returned artifacts: path/type/role/size/hash | Private package | Native bytes and provenance |
| F040 | Arrival validation receipt | MAKE returns | What was received and validation outcome |
| F041 | Digest native record/revision (`DG`) | MAKE digest store | Disposition source of truth |
| F042 | Digest reviewer event | MAKE digest log | Exact input and decision attribution |
| F043 | Join record/revision (`JN`) | MAKE/Join | Typed integration record |
| F044 | Join proposal bytes/SHA | Join package | Exact proposal target for review |
| F045 | Join validation report | Join service | Evidence for reviewer |
| F046 | Join item/review/authorization events | Native Join store | Human decision/authorization |
| F047 | Isolated stage output/`join-receipt.json` | Private staging | No production merge implied |
| F048 | Bay append-only `events.jsonl` | MAKE Bay store | Membership, review, operation, editorial events |
| F049 | Rebuildable Bay state projection | MAKE Bay store | Read projection; rebuild from events |
| F050 | Immutable `issue-package.json` revision | Package folder | Accepted and pending items separated |
| F051 | Package `artifact-index.json` | Package folder | Paths, hashes, sizes, relations, source head |
| F052 | Issue Markdown/brief | `narratives/`/package output | Readable, not released |
| F053 | Per-item decisions/adjustment files/events | Bay/package | Issue-local choices and before/after hashes |
| F054 | `issue-package.generated`, predecessor, digest | Bay event/package history | Rebuild/replay identity |
| F055 | Operation/timing event refs/receipts | Operations + Bay links | Telemetry only |
| F056 | Publish build input manifest | Publish workspace | Eligible exact inputs |
| F057 | Any declared output files | Domain/Publish output | Arbitrary future media types permitted |
| F058 | Build/accessibility/integrity/render checks | Publish workspace | Readiness evidence |
| F059 | Release/send/deploy decision event | Publisher/target | Human release authority |
| F060 | Destination delivery receipt | Target/Publish | Evidence of delivery action |

## 6. Common index and narrative types

An export/package may contain:

```text
<result>/
  artifact-index.json       # make-artifact-index/v2
  narratives/<key>.md       # make-narrative-artifact/v1
  outputs/...               # arbitrary declared domain artifacts
```

Index metadata includes unique key/type/title/purpose/audience; relative body
path/media type/SHA/bytes; lifecycle stage; producer/version and attribution;
creation time; status (`draft`, `final`, `superseded`); native lineage; caveats;
and typed related files. `final` means narrative bytes complete for this stage,
not that claims or decisions were approved. Missing/changed refs become index
issues, not silent omissions.

| ID | Narrative type | Stage and source | Authority limitation |
|---|---|---|---|
| N001 | `request-brief` | Request document/revision | Does not select questions or authorize |
| N002 | `preparation-summary` | Frozen prep composition | Does not authorize Dispatch |
| N003 | `dispatch-brief` | Frozen manifest/SHA | Gates and assignment linked separately |
| N004 | `question-bank-report` | Optional exact question hashes/revisions | No edits/approval implied |
| N005 | `execution-report` | Sealed run report/head | Does not approve findings |
| N006 | `return-summary` | Arrival receipt and file hashes | Arrival ≠ digest acceptance |
| N007 | `digest-summary` | DG/review event/inputs | Digest ≠ factual acceptance/Join |
| N008 | `join-proposal-summary` | JN/proposal/review refs | Summary ≠ authorization |
| N009 | `bay-summary` (planned) | Bay projection/event head | Projection only |
| N010 | `regional-news.issue-package-brief` | Immutable issue package/index | Package ≠ publication |
| N011 | `publication-summary` (planned) | Build and target receipt | Requires declared target |
| N012 | Namespaced domain extension | E.g. `industrial-atlas.parcel-assessment` | Uses same index envelope, domain owns meaning |

## 7. File-change/event catalog

| ID | Change | Native evidence | Proposer/decider | Preserve |
|---|---|---|---|---|
| C001 | Source code/contract revision | Git commit and package inventory | Agent proposes, maintainer commits | Exact diff/source hash |
| C002 | Install/upgrade/rollback | Autos preview/apply receipt | Operator approves | Source pin, effects, rollback evidence |
| C003 | Task create/update/archive | Tasktivity revision/event | Human or tagged agent | Prior revision, provenance, fields changed |
| C004 | Task status/disposition suggestion | Suggestion event | Agent suggests; human reviews | Exact task revision |
| C005 | Assignment/attempt lifecycle | Operations events/receipt | Authorized workflow | IDs, actor basis, outcome/time basis |
| C006 | Source event ingestion | Preview/apply/cursor/receipt | Explicit adapter/operator | Input hash, event IDs, conflict evidence |
| C007 | Question profile update | New revision + review event | Owner/reviewer | Previous revision and decision |
| C008 | Compact question context append | Question `events.jsonl` | Agent/script | Exact question hash/revision |
| C009 | Hygiene report refresh | New JSON/narrative | Explicit command/future approved schedule | Full source revision list |
| C010 | Preparation composition | New bundle revision | Agent proposes, human reviews | Request, snapshots, readiness |
| C011 | BASICS mode change | Selection revision/hash | Agent only within authority; owner otherwise | Prior selection, rationale, rules |
| C012 | Dispatch freeze/authorization | Manifest + gate event | Builder then authorized human | All input hashes, criteria, executor |
| C013 | Work start/pause/resume/finish/interruption | Harness/Mach/Stream append | System/provider/human basis | Event ID, clock, attempt, incomplete status |
| C014 | Fetch/cache/retry/response | Fetch `events.jsonl` | News Researcher | Request/source refs; private URL remains separate |
| C015 | Return/validation | Receipt + file index | Return service | Dispatch/report/result refs and hashes |
| C016 | Digest disposition | DG review event | Human reviewer | Exact result and manifest hashes |
| C017 | Join propose/review/authorize/stage | JN revision/events/receipt | Agent proposes; native reviewer decides | Proposal SHA, item/evidence IDs |
| C018 | Bay membership/item edit/rerun | Append event + state rebuild | Operator; scripts may propose | Prior head, Join refs, before/after, new attempt |
| C019 | Issue package rebuild | New package/index/event | Builder after preview | Predecessor, Bay head, decision digest |
| C020 | Publish build/release/delivery | Manifest/check/release/receipt | Automation builds; human releases | Inputs, target, check and delivery evidence |

## 8. Agent and human decision register

### 8.1 Agent/script points

| ID | Decision | Allowed output | Stop/escalate when |
|---|---|---|---|
| A001 | Classify intake | Route and missing-input list | Intent/authority ambiguous |
| A002 | Plan installation | Exact package preview | External/destructive effect lacks approval |
| A003 | Create task | Tagged task revision/receipt | Outside assigned authority |
| A004 | Suggest disposition | Revision-bound suggestion | It would silently change approved task state |
| A005 | Report attempt | Outcome/evidence/usage basis | Outcome uncertain; mark unknown/review |
| A006 | Refine question | Linked candidate + compact context | Bank ownership/scope unclear |
| A007 | Run hygiene checks | Hash-bound report | Would edit bank or imply approval |
| A008 | Prepare composition | Frozen candidate/omission report | Required input absent/stale |
| A009 | Select BASICS strength | Permitted `off/light/profile` | Would weaken human-directed selection |
| A010 | Check Dispatch | Deterministic completeness/readiness | Authorization/input missing |
| A011 | Execute/retry | Journaled authorized attempt | Scope changes or retry safety unclear |
| A012 | Parse provider stream | Minimized known event | Schema unknown; avoid raw routine capture |
| A013 | Collect Stream event | Observation with basis/timing | Missing end; preserve incomplete |
| A014 | Validate return | Integrity/provenance/limitations report | Cannot decide factual truth/Join |
| A015 | Prepare Join | Typed exact proposal + validation | Cannot approve own proposal |
| A016 | Prepare Bay package | Purpose-compatible preview | Mixed purpose or unclear pending state |
| A017 | Build/check publication | Build/check artifacts | Target/release authority absent |
| A018 | Reconcile effects | Same-key replay/visible conflict | Identity/content changed; don't overwrite |

### 8.2 Human/owner points

| ID | Decision | Exact binding to retain |
|---|---|---|
| H001 | Work purpose and authority | Owner, scope, request ID |
| H002 | Company/profile/private store | Profile revision and private config ref |
| H003 | Output/constraints/acceptance | Task/request revision and criteria |
| H004 | Setup choices | Exact Autos plan/package hashes |
| H005 | Apply installation | Inspected preview hash and receipt |
| H006 | Accept/reject/revise task suggestion | Task revision and review event |
| H007 | Assignment/outcome oversight | Attempt/outcome/artifact refs |
| H008 | Question ownership and wording | Question revision/hash/reviewer |
| H009 | Preparation/BASICS review | Bundle revision and selection hash |
| H010 | Authorize Dispatch | Manifest/hash, executor, gate event |
| H011 | Stop/rerun/change direction | Original stays immutable; link new attempt |
| H012 | Digest disposition | DG revision/input hashes/reviewer |
| H013 | Join proposal/item review | JN revision/proposal hash/evidence |
| H014 | Stage/merge authorization | Authorization and isolated receipt |
| H015 | Preserve native Bay acceptance state | Join revision/decision hash |
| H016 | Include/exclude/defer/edit issue items | Package revision/item/before-after hashes |
| H017 | Choose selective repair vs full rerun | New attempt lineage and reason |
| H018 | Release/send/deploy | Build hash, destination, reviewer, receipt |

## 9. Handoff register

| ID | From → to | Payload/binding | Receiver must not infer |
|---|---|---|---|
| T001 | ABC/owner → WORK | Intent, scope, company/product/project ID | Request is approved work |
| T002 | Autos → installation | Package pin, preview, receipt | Installation activates a service |
| T003 | Tasktivity ↔ Operations | Task refs, attempt refs, request/target receipts | Attempt changes task status |
| T004 | Question bank → preparation | Question ID/revision/snapshot SHA | Mutable current text equals snapshot |
| T005 | Preparation/BASICS → Dispatch | Frozen plan, selection/profile/hash | Missing BASICS means off |
| T006 | Dispatch → Mach/harness | Manifest/hash/executor/budget/approval | Manifest alone grants permission |
| T007 | Execution → Returns | Sealed report/files/hashes/limitations | Files are accepted or factual |
| T008 | Returns/digest → Join | Receipt and exact DG/evidence refs | Digest is Join approval |
| T009 | Join → Bay | JN/proposal/decision/stage refs | Membership accepts the Join |
| T010 | Bay → package builder | Purpose, members/states, event head, item decisions | Pending inputs are accepted |
| T011 | Issue package → Publish | Package/index hash and eligibility | Package generation is release |
| T012 | Publish → destination | Build, release authorization, target receipt | Delivery proves facts/readership |
| T013 | Mach/MAKE → Operations | Bounded JSONL, stable IDs, explicit preview/apply | Observation proves useful work |
| T014 | Index → viewer/Operator | Relative path/type/size/hash/relation | File existence is approval |
| T015 | BASICS assessment → reviewer | Profile/version/rule IDs/input hashes | BASICS decides truth/Join/release |
| T016 | Operations → optional Workwarrior | Explicit projection and separate receipt | Workwarrior is required/authoritative |

## 10. Privacy, timing, and recovery rules

1. Keep `occurred_at`, `collector_observed_at`, `recorded_at`, and monotonic
   elapsed values distinct; leave unknown occurrence time null.
2. Starts/stops/pauses are explicit. Missing stops stay incomplete; gaps create
   no pause, success, or attention inference.
3. Activity JSONL remains append-only. Identical stable event IDs are counted
   as duplicates; changed stable content is a conflict, never silent overwrite.
4. Fetch event rows exclude URL strings. `request-urls.jsonl` is owner-only and
   never read by Operations metadata intake. Exact query-text policy Q-AB-05
   remains open.
5. Recorder failure must not repeat research or erase native MAKE journal;
   retain an incomplete marker/visible reconciliation path.
6. Service handoffs use stable keys and separate receipts. Retry the same key
   after lost acknowledgement; changed source identity becomes conflict.
7. Reports expose coverage/limitations. Empty result is not proof that nothing
   occurred.
8. Company data, original research, and transcripts are private service-data.
   Public code exports omit native/user records and secrets.
9. Fictional tests use invented IDs and `.invalid` links; no user records as
   public test fixtures.
10. Code generation does not start services, create schedules, make external
    writes, push public source, release, or deploy.

## 11. Open questions and parked areas

### Open before dependent work

- **Q-AB-01/03:** company/product/project bank ownership/inheritance and global
  versus bank-specific refinement controls.
- **Q-AB-02:** single-item question review or bounded same-bank/same-decision
  batch with preview/per-item receipts.
- **Q-AB-05:** exact query text versus hashes/normalized keyword features and
  allowed private retention.
- **Q-AB-06:** provider capture defaults/opt-in and retention outside explicit
  MAKE/Mach runs.
- **Q-AB-12:** event-driven/scheduled hygiene snapshot refresh policy.
- **Q-CL-01/02/03/04:** Join admin register; internal target; ABC-to-MAKE
  request contract; Autos required/optional prompts.
- **Q-OP-01/02:** history-aware Operations source transfer; automatic/manual
  retry worker and safety policy.
- **Q-BS-02:** when a Dispatch requires explicit BASICS `off/light/profile`.
- **Q-AU-01:** exact standalone Mach deployment package boundary.
- **Q-TS-01:** Tasktivity per-field text limits.
- **Q-AB-07/08/09/10:** MAKE executable name, company warehouse authority,
  GIS/bulk storage, private GIS-helper source home.

### Parked

1. Operator UI changes; advanced site remains a reference, unidentified empty
   site remains excluded.
2. Workwarrior personal click/scroll/focus/leave-return productivity telemetry.
3. Ollama activity mapping.
4. Public push, repo creation, release/publication, live services, schedules,
   and production-store changes without their specific authorization.

## 12. Existing documents to reuse

1. `work/docs/assemble-architecture-freeflow-v2.md` — vertical map, authority
   boundaries, status key, surfaces, preceding diagram.
2. `work/docs/assemble-architecture.proposed.json` — proposed service ownership
   and boundaries; not an install manifest.
3. `work/docs/make-artifact-lifecycle-map.md` — MAKE artifacts and cross-stage
   lineage.
4. `work/docs/tasktivity-operations-gap-map.md` — status, detailed checkpoints,
   owner questions and company-layer gaps.
5. `work/docs/make-stream-event-map.md` — fetch/harness/Mach clocks and
   Operations intake.
6. `work/docs/stream-provider-fixture-coverage.md` — provider coverage and
   qualification plan for Codex/Claude/Cursor/Grok; Ollama deferred.
7. `make/docs/narrative-artifact-contract-draft.md` — common index/narrative,
   Bay telemetry, status semantics, first slice.
8. `make/docs/architecture/activity-observation-contract.md` — event envelope,
   clocks, privacy, fetch capture and collector sequence.
9. `make/docs/bay-event-log.md` — Bay event families/state reconstruction.
10. `make/docs/service-interface.md` — service boundary and export behavior.
11. `work/docs/question-review-queue-proposal.md` — high-volume review options.
12. `work/docs/question-refinement-guidance-proposal.md` — compact guidance
    and tuning controls.
13. `work/docs/basics-work-selection.md` and
    `make/docs/agent-references/basics-make-handoff.md` — BASICS selection and
    hash-bound handoff.
14. `work/docs/operations-source-transfer-plan.md` — proposed Operations
    history-aware ownership transfer.
15. `work/registers/company-layer-gaps/index.csv` — five company-layer gaps.
16. `github-issue-exchange-map.md` — companion extension mapping GitHub issue
    import, linked two-way sync, automation triggers/results, relation policy,
    retry/failure review and proposed Assemble hand-offs. It adds no lifecycle
    authority and keeps the master index canonical.

## 13. How this index evolves

Add new IDs without renumbering old ones. For each new record or decision,
record its owner, exact shape/path when known, creation/change event, identity
or hash, proposer, decider, and authority limit. Update the companion SVG and
link the owning service contract. Retire entries explicitly; never recycle IDs.

This index and its SVG are navigation aids, not new service authorities,
installation contracts, or claims that planned components already exist.
