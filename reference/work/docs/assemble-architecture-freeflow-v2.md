> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Assemble system architecture — vertical freeflow view

**Purpose:** update the conceptual map in `~/Downloads/assembly-system-freeflow-1.jpg` against the service boundaries and MAKE lifecycle audited on 2026-11-20, then record the MAKE fetch and Operations intake implementation added 2026-11-21. This is an architecture map, not a claim that every target or adapter is deployed. UI implementation remains parked.

## How much of the original holds true

The image remains a strong strategic map. It correctly places owners, members,
identities, governance, demand, companies and users around a system that turns
goals and questions into bounded work, then routes outputs through review,
durable stores, Bays and readable products. Its emphasis on registries, digests,
checks, notifications, history and external APIs also remains useful.

The picture compresses the implementation into a single chain. Current design
requires distinct capability and authority boundaries: WORK coordinates;
Operations records attempts and outcomes; Tasktivity owns task state; MAKE
prepares and tracks production; Mach executes; Stream observes attributable
events; Join proposes and records native review; Bays group compatible work and
issue decisions; Publish builds and delivers through an explicit target. No
upstream success grants a downstream decision. In particular, a digest does not
accept facts, Join does not decide publication, and a generated issue package
does not mean an edition was released.

The original terms map approximately as follows: “Regional/Assembly” becomes
Assemble and its company/product/project context; “Services” becomes the
capability services below; “Goals/Questions/Dispatch” stays central in WORK and
MAKE; “Scan/File” becomes execution and typed artifacts; “Join/Stores/Bays”
stays, but with explicit reviewers and event lineage; “Move/Line” becomes
bounded handoffs and optional integrations. “Linear” is an optional adapter,
not the source of truth. “Timers” are event timestamps and measured intervals,
not a requirement for a scheduler. “Promises” become versioned contracts,
acceptance evidence and accountable decisions.

## Diagram

Rendered image: PNG (`source reference: assemble-system-diagram.png`) · [scalable SVG](assemble-system-diagram.svg).
Those images are the 2026-11-20 rendering. The Mermaid source below is current
through the 2026-11-21 fetch-capture changes; regenerate the images before using
them as a current visual reference.

!Assemble total system architecture (`source reference: assemble-system-diagram.png`)

Status key: **[Now]** implemented or present in the audited system; **[Partial]**
working boundary with qualification or integration still open; **[Planned]**
agreed direction not yet complete; **[Parked]** explicitly deferred; **[Open]**
owner choice or purpose remains unresolved. “Now” does not mean production-wide
qualification.

```mermaid
flowchart TB
  subgraph CONTEXT[Owners, members, identity, governance and demand]
    OWNER[Human owners and reviewers]
    ACTORS[Users, operators and agents]
    ABC[ABC / company, product, project context<br/>[Planned: company-layer gaps follow core prep]]
    PROFILE[Work profile: purpose, scope, inputs, outputs, constraints]
    BASICS[BASICS selection per work item<br/>off / light / named profile; hash-bound handoff<br/>[Partial: MAKE freezes selection; assessment evidence open]]
    PRIVATE[Private company and service data<br/>configured stores; never presumed public]
    OWNER --> ACTORS
    ABC --> PROFILE
    PROFILE --> BASICS
    ABC -. context and authorization .-> PRIVATE
  end

  subgraph ENTRY[Setup and system entry]
    AUTOS[Autos setup and service discovery<br/>single front door [Partial: installer/package closure open]]
    MACH[MACH command and service routing<br/>capability, permission, execution record [Partial]]
    AUTOS --> MACH
  end

  subgraph WORK[WORK — administrative and orchestration layer]
    INTAKE[Work intake and owner intent]
    OPS[Operations Service<br/>assignments, attempts, heartbeats, outcomes, usage<br/>separate store and contract [Partial]]
    TASK[Tasktivity<br/>tasks, commitments, human/agent provenance,<br/>suggested status and owner decisions [Partial]]
    LINEAR[Optional Linear adapter]
    WWOPS[Optional WW Operations adapter<br/>Workwarrior resource/task views]
    INTAKE --> TASK
    INTAKE --> OPS
    OPS -->|tagged task creation / outcome| TASK
    TASK -. optional sync .-> LINEAR
    OPS -. optional resource bridge .-> WWOPS
  end

  subgraph MAKE[MAKE — bounded production lifecycle]
    QB[Question banks and refinement<br/>versioned questions, paged compact adjustment context,<br/>hygiene reports and owner review]
    PREP[Preparation room<br/>scope, selected question revisions, methods,<br/>budgets, expected artifacts and acceptance checks]
    DISPATCH[Frozen Dispatch<br/>exact inputs + hashes, assignment, gates,<br/>method, budget, completion contract]
    EXEC[Execution<br/>worker / script / external agent through Mach]
    FETCHOBS[News Researcher fetch observations<br/>assemble.activity/v1 + private request-to-article-to-candidate-review lineage<br/>[Partial: bounded capture and read-only Join projection; unqualified]]
    RETURN[Return room<br/>sealed evidence, result files, lineage,<br/>coverage limits, optional fetch-link sidecar and arrival receipt]
    DIGEST[Digest room + disposition review<br/>accept for next stage / rework / reject;<br/>not factual acceptance]
    JOIN[Join room<br/>exact typed change proposal, validation,<br/>article/request lineage, review and authorization]
    QB --> PREP --> DISPATCH --> EXEC --> RETURN --> DIGEST --> JOIN
  end

  subgraph OUTPUT[Typed outputs, shared Bays and publication]
    ART[Artifact index + standard narrative artifacts<br/>request brief, preparation summary, dispatch brief,<br/>question-bank hygiene, execution, return, digest,<br/>Join, Bay/issue brief, publication summary<br/>[Partial: core lifecycle narratives plus opt-in hygiene; issue brief exists; persistent hygiene, Bay state and publication summaries remain open]]
    BAY[Shared purpose-matched Bay<br/>accepted and pending Joins distinct;<br/>append-only membership, review, adjustment and operation timing events]
    ISSUE[Issue package per edition / purpose<br/>item decisions plus hash-bound headline/note/details edits;<br/>rebuild before review; item histories, revision chain and decision digest; Operation attempt link open]
    BUILD[Publish build and checks<br/>reviewed inputs, integrity, accessibility,<br/>rendering and declared BASICS evidence]
    TARGET[Internal or external publication target<br/>build != editorial release != send/deploy<br/>[Open: internal target not yet declared]]
    CONSUME[Readable artifacts and products<br/>files + Operator review rooms]
    JOIN --> BAY
    BAY --> ISSUE --> BUILD --> TARGET --> CONSUME
    ART -. indexed evidence and narratives .-> CONSUME
    RETURN -. exact artifact bytes and hashes .-> ART
    DIGEST -. decision projection .-> ART
    JOIN -. review projection .-> ART
    ISSUE -. package narrative .-> ART
  end

  subgraph OBS[Observation, evidence and recovery]
    STREAM[Assemble Stream<br/>occurrence + collector times, opaque provider refs,<br/>fetch/harness events, pauses and handoffs<br/>[Partial: Mach receipt timing and MAKE fetch capture coded; runtime coverage open]]
    EVIDENCE[Native records and append-only event logs<br/>IDs, revisions, hashes, actor, clock basis,<br/>measured/reported/estimated evidence]
    RECOVERY[Bounded retries, resume, idempotent handoff,<br/>visible sync/storage/dependency failures]
    WWPERSONAL[Workwarrior personal productivity Stream<br/>separate design and measures [Parked]]
    OLLAMA[Ollama activity mapping [Parked]]
    STREAM --> EVIDENCE
    STREAM --> RECOVERY
  end

  subgraph SURFACES[Operator and external surfaces]
    OPADV[Existing advanced Operator site<br/>review projection and controls]
    OPEMPTY[Alternate Blue / Preparation Bundles surface<br/>documented planner role; identity as owner's empty site unconfirmed<br/>parked, outside current default plan]
    UI[Unified Dispatch review home with a room per lifecycle stage<br/>[Planned; UI work parked until system work is complete]]
    GH[GitHub / source repositories / package releases<br/>source publication requires separate approval]
  end

  ACTORS --> AUTOS
  PROFILE --> INTAKE
  BASICS -. selected contract and evidence rules .-> PREP
  TASK -. task / commitment reference .-> INTAKE
  INTAKE --> QB
  DISPATCH -. authorized execution request .-> MACH
  MACH --> EXEC
  MACH --> STREAM
  EXEC --> STREAM
  EXEC --> FETCHOBS
  FETCHOBS --> STREAM
  STREAM -. explicit bounded preview/apply; no automatic transfer .-> OPS
  RETURN --> OPS
  DIGEST --> OPS
  QB --> EVIDENCE
  PREP --> EVIDENCE
  DISPATCH --> EVIDENCE
  RETURN --> EVIDENCE
  DIGEST --> EVIDENCE
  JOIN --> EVIDENCE
  BAY --> EVIDENCE
  OPS --> EVIDENCE
  TASK --> EVIDENCE
  RECOVERY -. recoverable handoff .-> DISPATCH
  PRIVATE -. configured owner stores .-> OPS
  PRIVATE -. configured domain stores .-> QB
  OPADV --> UI
  UI -. reads native projections; writes stay service-specific .-> OPS
  UI -. reads native projections; writes stay service-specific .-> PREP
  OPEMPTY -. purpose decision .-> OWNER
  TARGET -. destination policy .-> OWNER
  GH -. code and release provenance .-> AUTOS
```

## Authority and scope notes

- WORK's Operations Service records what was attempted and observed; it does
  not execute work or decide factual truth. Tasktivity remains a distinct task
  and commitment service. Optional Linear and Workwarrior adapters do not
  replace either native store.
- MAKE's preparation review, frozen Dispatch, validated return, digest
  disposition, Join review, Bay membership/item decisions and Publish release
  are separate records. Each downstream step links the exact upstream IDs,
  revisions and hashes; a narrative is a readable projection, not authority.
- A Bay may contain multiple related accepted and pending Joins. A purpose- and
  edition-specific issue package is generated from that Bay; item-level
  decisions stay attributable and rebuildable. A rerun creates new execution
  lineage rather than silently rewriting the original Dispatch or Join.
- Stream capture should minimize agent-authored bookkeeping while retaining
  timestamp source/uncertainty and attributable process/tool boundaries. Search
  query retention is an open owner choice; capture of secrets or unrestricted
  command contents is not implied. Workwarrior's personal click/focus/scroll
  telemetry is separate and parked.
- BASICS is selected per work. A software profile can demand measured resilience,
  low-bandwidth, older-device and degraded-mode evidence; a news scan may select
  light or off. An assessment reports conformance to selected rules and never
  decides facts, Join acceptance or release.
- ABC/company-layer features, company-owned question banks, Join-to-admin
  register adapter, internal publication target, routine ABC-to-MAKE path and
  Autos as single front door remain the separately tracked company-layer gaps.
  Their placement here shows intended context only; it does not claim they are
  complete. Service-data stays private and is a setup recommendation, not a
  public-repo payload.
- Operator UI changes remain parked. The advanced Style B site is the preferred
  existing surface. An alternate Blue branch is documented as a Preparation
  Bundles/planning workspace for question grouping, nested commentary, shared
  question review and draft composition; the available evidence does not prove
  this is the same empty site the owner recalled. The current Autos default
  excludes the alternate. Keep the identity question open and do not implement
  or advertise that surface until the owner confirms it.

## Sources and limits

This view is reconciled with WORK [service boundaries](service-boundaries.md),
the [Tasktivity/Operations gap map](tasktivity-operations-gap-map.md), and the
[MAKE artifact lifecycle map](make-artifact-lifecycle-map.md), plus MAKE's
`services/README.md`. It is a system-level conceptual view, not a deployment
topology or a guarantee that every service interface is fully qualified. Exact
current per-service deployment and public-copy readiness still need their own
release audit.
