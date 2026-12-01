> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../../../docs/IMPORT-POLICY.md).

# Work and Assembly: independent products or an integrated operating system

Architecture analysis and two proposals · 2026-11-02 · LEGACY-367

State: proposals for owner review, not an implementation decision. The owner has named the multi-tool standardization/interface system **Work** and the inquiry/production system **Assembly**. This analysis supersedes the earlier assumption that coordination necessarily grows inside Assembly; that was a prior recommendation, not a settled owner decision. The original 66-role reference remains unchanged.

**Tracking authority update (owner decision 2026-11-21):** WORK/Tasktivity and
repo-owned registers are authoritative for tasks, priorities and decisions.
Linear is optional integration only; no Linear ticket, account, availability or
quota is required. This dated analysis remains useful for domain boundaries,
but any earlier Linear authority or required-ticket language below is
superseded.

**Follow-up, 2026-11-03:** the owner supports the general integrated vision in Proposal B while leaving implementation separation open. The proposed company interface is now reframed as **ABC123 / ABC — Automated Business Contracts**, a common contract language for systems, business lines and services. See [the subsequent ABC analysis](abc123-contract-architecture.md). The analysis below remains the dated foundation; ABC command semantics and coding boundaries are not implemented or settled by that endorsement.

## 1. Finding and recommendation

Work and Assembly have distinct, durable purposes:

- **Work organizes an undertaking:** intent, responsibility, collaboration, decisions, commitments and representations across tools.
- **Assembly constructs outcomes:** questions, prepared assignments, acquisition/creation, evidence, integration, staged composition and qualified movement toward usable products.

Their distinction is a matter of authority and meaning. It cannot be drawn by provider, file type, human versus AI participation, or planning versus execution alone. A specification can govern work and be an assembled output. A PR can contain an Assembly-produced change while carrying Work's coordination and GitHub's code-review/merge state.

Recommendation for Example Organization's present intentions: choose **Proposal B, one integrated company product with Work and Assembly as explicitly owned domains**, implemented initially as a modular application over existing providers and domain stores. Preserve Proposal A's clean boundary contracts and independence tests so the domains can evolve or be packaged independently later. This is a concrete product choice: one project context, workspace, action interface, relationship index and company CLI, rather than two products connected only by an integration.

Proposal A remains preferable if Work and Assembly acquire substantially different adopters, owners, release requirements or security boundaries. Those are legitimate reasons to choose independent products, not architectural failures.

Three parallel read-only analyses examined Work's intentions, Assembly's original diagram/current contracts and adversarial scenarios. This report synthesizes those analyses and additional source/code inspection. External sources inform general principles; the recommendations themselves are architectural judgments.

## 2. Owner intentions and preserved constraints

Explicitly recorded owner direction includes:

1. Work applies across Example Organization projects and progressively provides an interactive product that reduces tool switching.
2. GitHub, Linear and private documentation are the first connected services; cloud storage and other support services can interweave later.
3. Work supports nonlinear and asynchronous participation. A person may enter through a field, document, issue, review, experiment or result.
4. Dedicated files, CSVs and scripts can support this work before the UI. A standard company CLI should provide accountable actions for humans and agents.
5. Prefer two or three principal company CLIs; `na` is the candidate company front door, with `mach` retaining machine/execution responsibilities.
6. The previous na-research command family is being subsumed into Assembly. Its implementation and command compatibility must be deliberately migrated, not discarded.
7. Assembly has an independent company-level purpose beyond industrial news. Existing owner decisions include profiles/pointers in its core, project code/data outside it, central creation/identity allocation and Bays as time-limited accumulation branches.
8. Regional news has equal editorial and cumulative-intelligence outcomes. Assembly includes internal-data scans and subsequent derived assessments, not only web discovery.
9. Original question wording, expansion/decomposition, richly prepared assignments, bounded context, repeated scans, operator commentary and distinct reviews matter.
10. Style B is the future UI base. UI implementation is paused; provider configuration/synchronization awaits the organization App/token. Final Mach integration awaits the owning work.

The diagram's precise Line/Promise/Acts semantics and some Store/Bay/Move relationships remain design questions. This report proposes mappings and does not silently settle those terms.

## 3. What each intention entails

### Work: a collaborative operating environment

Work should let different team members and agents join the same undertaking with different tools, at different times, without repeatedly reconstructing its purpose or manually duplicating its state.

Its primary questions are:

- What are we trying to accomplish, and why?
- What has been decided and what remains proposed?
- Who is responsible, who can decide, and who needs attention?
- What is blocked and what does the team currently commit to?
- What does a capability's readiness claim actually mean?
- Which record or field is authoritative in each tool?
- What may be public, what is private, and what representation is appropriate for each audience?
- What changed, did the intended update actually succeed, and what needs reconciliation?

Work therefore owns a real product model. It is more than a synchronization script: relationships, edit sessions, proposals, scoped decisions, commitments, service bindings, audience projections and action receipts have meaning beyond any single provider.

It should retain GitHub's authority over repository objects and merge outcomes, WORK/Tasktivity's authority over tasks and planning, and document/storage providers' resource authority. A configured Linear adapter may exchange selected task records without taking over that authority. Work adds coordination and attributable relationships; it does not declare cached copies of all provider data canonical.

### Assembly: accountable production and composition

Assembly starts before research execution and ends after evidence receipt. The original diagram includes regional purpose/governance, internal/external services, demand, goals, questions and lenses; Dispatch; Scan and File; Join; Stores; Bays; checks/timers/notifications; Move; Line and promises/acts. It also includes recirculation through APIs and ongoing questions.

Its primary questions are:

- What do we need to establish, create, integrate or make available?
- How should an original inquiry become specific, tractable questions or a prepared assignment?
- Which existing evidence, methods, taxonomies, code and context should support it?
- What exact inputs, limits, date framing and expected outputs define this occurrence?
- What was actually performed, what returned and what remains unknown?
- Which claims, components or changes meet the applicable domain's requirements?
- What exact revisions may enter an accepted store, staged composition or publication package?
- What reached an actual audience or operating environment, and what feedback should generate new work?

This reaches beyond ETL. Assembly can produce new knowledge, code proposals, data, documents, editorial material and combinations of components. Its future software path must gain its own contracts rather than treating a code patch as a CSV Join.

### Four functions that should remain distinguishable

1. **Coordinate:** organize commitments and collective participation.
2. **Produce:** develop or transform substantive material.
3. **Authorize:** decide whether a specific action or crossing is allowed.
4. **Execute:** perform an action through an appropriate provider/machine.

Work emphasizes coordination; Assembly emphasizes production. Both need authorization and action evidence. Mach retains agreed machine/agent execution responsibilities. Authorization is evaluated by the relevant domain and provider, not inferred from the label of the calling application.

## 4. Ground truth and prospective extensions

| Area | Current evidence | Architectural implication |
| --- | --- | --- |
| Work | Preserved 66-role reference, coverage crosswalk and CLI/workspace proposals | Its synchronization engine, team graph and generalized asynchronous workspace are not implemented. |
| Assembly preparation | Question/request/bundle records, source preservation, independent exact reviews, bounded pinned supports | Reuse proven revision/action discipline; do not weaken domain semantics to obtain generic coordination. |
| Dispatch | Authored recipes, exact preparation binding, occurrence/attempt rules and frozen inputs | A valuable production-control pattern, not proof of arbitrary software-production support. |
| Research execution/intake | Structured harness/returns, budgets, artifact hashes, typed evidence and reviews | Integrity/accountability are meaningful; they do not establish factual truth or comprehensive recall. |
| Join and release | Exact proposed changes, separate review and authorization for staged Bays | Current release does not mean production merge, live deployment, email delivery or public publication. |
| Regional specialization | Native grouping/validation includes region, cadence, intake, origin, trust and sensitivity; inquiry mapping uses domain lenses | Generalization needs domain profiles and compatibility contracts. Software work should not acquire an invented region or industrial lens. |
| Identity | Existing managed creation and canonical identities | Preserve existing IDs and allocation authority; do not invent a second competing registry while naming Work. |
| Concurrency | Coordinating writers share a single-root lock and revision checks | This is not verified distributed multi-writer or offline multi-host safety. |
| Actor attribution | Current local operations carry actor labels | Multi-user authorization needs authenticated principals and policies; a text label is not authentication. |
| UI and CLI | Existing Style B prototype and research/core commands | Useful starting points; new Work capabilities and company command routing remain proposals. |

## 5. Overlap: same resource, different questions

| Shared subject | Work's concern | Assembly's concern | Governing distinction |
| --- | --- | --- | --- |
| Purpose | Organizational/project commitment | Purpose of a specific inquiry or production effort | Link the goal; bind task-specific interpretation explicitly. |
| Specification | Governing project agreement and maintained representation | Input to production, or a produced revision proposal | Accepted specification authority stays with its designated maintainer. |
| Question | A coordination query or decision needing clarification | An inquiry to be developed and answered through a production method | Not every conversational question becomes an Assembly research-bank record. |
| Context | Team knowledge, project history and provider representations | Exact selected material used for an assignment/inference | One living document can have many immutable input snapshots. |
| Assignment | Responsibility, priority, commitment and delivery dependency | Exact production request, inputs, method, limits and deliverables | Assignment to a person is different from freezing an execution occurrence. |
| Proposal | Product or coordination change | Inquiry, evidence, output or integration change | Shared revision machinery; typed effects and different decision authority. |
| Review | Acceptance of a project decision or delivery obligation | Qualification of questions, evidence, change-sets and outputs | A generic `approved` flag cannot replace typed decisions. |
| Dependency | Team sequencing and blocker representations | Input/version, contract, execution and acceptance prerequisites | These are separate edge types, with different failure behavior. |
| Publication | Public project/doc/roadmap representation | Qualified substantive material or live product composition | One publishing adapter can enforce different policies for different output types. |
| Readiness | Capability delivery and operational-adoption claims | Validity of particular production crossings | Work cites authoritative observations; it cannot manufacture acceptance. |
| History | Activity, responsibility, decisions and tool changes | Source, transformation, derivation and acceptance lineage | Activity history and provenance complement each other. |
| Reuse | Discover and coordinate use across projects | Compose outputs using exact applicable input versions | Discovery access does not imply reuse/publication permission. |

The same artifact can satisfy both perspectives. Keep one authoritative live resource reference and, where needed, immutable snapshots for past production. A snapshot is historical evidence, not a competing editable master.

For a PR containing a specification revision, GitHub owns the actual branch, commits, comments, reviews and merge observation. The designated specification maintainer/domain policy owns acceptance of the proposed specification revision. Work owns its capability/commitment relationship and authorized planning projection. Assembly owns its frozen production inputs, returned artifact and lineage. A GitHub approval satisfies a specification decision only when policy explicitly maps the qualified reviewer, exact revision and decision scope. A comment can remain one provider artifact while several domains reference it for different purposes.

## 6. Proposal A: independent, complementary products

### A1. Product boundaries

**Work** is independently useful for project and company coordination: product/specification/capability representation, decisions, responsibility, planning, tool bindings, public/private projections, collaboration and accountable updates.

**Assembly** is independently useful for inquiry and production: intent/question development, preparation, task/context construction, acquisition/creation, evidence qualification, integration and controlled movement toward useful outputs.

Work should be usable by a team doing manual engineering, design, onboarding or operations that never runs an Assembly production workflow. Assembly should be usable for recurring research or other production without a Linear project or GitHub Project.

Each has its own domain model, release criteria and documented API. Both could initially run in one process or repository if that makes development economical; true independence is defined by usefulness and authority, not a premature server count. Packaging them as separate products remains a real option in this proposal.

In this option, a cross-domain workspace composes two independently owned relationship views. The connector is responsible for relating their resources; neither product promises a complete joint model as part of its own core product.

```mermaid
flowchart LR
  W["Work: coordination product"] <-->|"Versioned requests, results and references"| A["Assembly: production product"]
  W --> T["GitHub, Linear and documentation"]
  A --> D["Domain stores and delivery targets"]
  A --> M["Mach and agreed execution providers"]
```

### A2. Minimal cooperation contracts

| Boundary operation | Sender and recipient | Meaning |
| --- | --- | --- |
| Initiate production | Work → Assembly | Link a commitment to a production request with purpose, references, audience, scope and actor/policy context. |
| Report preparation/output | Assembly → Work | Refer to draft/assignment/output revisions, actual status, evidence, limitations and decisions needed. |
| Propose follow-up work | Assembly → Work | Offer a defect, schema/capability improvement or later investigation for Work to adopt, deduplicate, defer or reject. |
| Adopt a constraint | Work → Assembly | Pass an explicit versioned/scoped decision into future preparation; a casual comment is not standing policy. |
| Observe delivery | External authority → both | Reference a merge, staged change, deployment, publication or delivery receipt without inferring a different event. |

These are messages/commands with stable references and accountable results, not shared writable domain tables. Replays reuse the same request identity. Notifications say that something changed; the authoritative source can be read for detail. A receiver records acceptance/refusal/deferral instead of pretending a notification applied a change.

A completed Assembly occurrence remains valid if Work or Linear is unavailable. Work can keep planning if a researcher/provider is unavailable. Authorized recurring work can continue against its pinned mandate while new decisions wait.

### A3. Shared foundations with limits

Reuse contracts or small libraries for actor/resource references, revisions/hashes, artifact references, action requests, operation receipts, review envelopes and provider capability descriptions. Each domain keeps its own schemas, transition rules, permission decisions and authoritative state.

Existing canonical company identities remain bound to Assembly's allocation authority until an explicit migration decision. Work can use native provider IDs as namespaced references and retain creation requests as pending when canonical allocation is unavailable. It should not fabricate competing canonical company IDs. Independent adoption outside Example Organization can bind an identity provider through the contract. Canonical identity allocation does not confer authority over every field of the identified resource. A Work commitment may remain Linear-backed rather than becoming a second editable task record.

Do not share a common database whose meaning requires both products to coordinate every write. Shared infrastructure must not make either product unable to operate independently.

### A4. Interface and CLI

Each product has a coherent home and focused workflows. Work can embed a sourced Assembly panel, and Assembly can show linked commitments or follow-up tasks. Style B components can be reused, and a federated shell can reduce navigation. The products remain separately coherent behind that shell.

Proposed namespaces, not current installed routes:

```text
na work project ...
na work spec ...
na work sync ...
na assembly question ...
na assembly preparation ...
na assembly dispatch ...
na assembly join ...
mach ...
```

This respects the two-main-CLI intention while allowing independent service evolution. Existing research commands are migrated into Assembly with explicit compatibility aliases. The CLI resolves configured service versions and authorities; it does not become a third workflow engine.

### A5. Independent growth

| Work can deepen | Assembly can deepen |
| --- | --- |
| Rich asynchronous document/table editing | Dual-direction question development |
| Cross-tool project and capability views | Specific, bounded preparation and context selection |
| Authority-aware public/private projections | Higher-yield discovery and internal analytical scans |
| Reusable project/service/decision registers | Evidence qualification, conflict and identity handling |
| Coordinated multi-service actions and recovery | Domain-specific integration and staged compositions |
| Team knowledge retrieval and compact agent handoffs | Code/document/editorial production adapters |
| Operating commitments, retrospectives and exception handling | Qualified publication, operating feedback and reuse |

Assembly can independently grow the same software, product-composition and target-specific delivery contracts described in Proposal B. Independent products can construct complete live experiences. The difference is whether Work participates through a connector or as a domain in an integrated platform, not the ambition of Assembly's production capability.

### A6. Benefits and real costs

Independence supports different adopters, distinct product ownership, different release cadence and stronger permission/fault boundaries. Assembly's immediate regional pipeline can keep improving without waiting for Work's broad coordination capabilities. Work can evolve beyond production-heavy projects.

A particularly strong case for separation is the difference between untrusted production inputs and organizational write authority. Assembly handles external web/file material and returned agent/build outputs; Work adapters may be authorized to modify company repositories, private records and public representations. Both options need bounded actions and least-privilege credentials. Separate workers or runtimes may be justified immediately even within one product; a shared interface or policy vocabulary never grants production workers broad organizational credentials.

The cost is a real integration boundary: context may need transfer, versions must be negotiated, and different releases can disagree about supported actions. Two teams may duplicate draft/review/search features. Users can face ambiguity about where to enter a problem. Stable shared contracts and a federated UI mitigate those costs; they do not eliminate them.

The worst version is two products that synchronously require each other on every action. That creates the operational burden of separation without independent usefulness.

### A7. Acceptance tests for independence

- Work can manage a software project without creating a Question, Dispatch or digest.
- Assembly can complete a bounded occurrence and review its returns with GitHub/Linear absent.
- Both refer to one source artifact without competing editable masters.
- A Work outage affects coordination freshness, not the integrity of a finished research occurrence.
- An Assembly provider failure affects production state, not access to Work's specifications.
- Neither system's notification authorizes the other's domain acceptance.
- Either product can upgrade or be removed without requiring a data migration or coordinated release of the other, while negotiated boundary contracts remain supported.

## 7. Proposal B: a fully integrated product with Work and Assembly domains

### B1. Product definition

One company product provides a common project context, workspace, action interface, company CLI, artifact relationship index and policy framework. Work and Assembly remain named domains within it. Choosing the overall brand is separate from this architecture decision.

This is more than displaying two backends in one page. A person can open a capability and traverse its specification, governing decisions, inquiries, preparation, returned evidence, implementation changes and actual deployment observations through one authorized relationship model. Actions share draft/revision/preview/receipt behavior.

Maintaining that joint relationship model is a first-class responsibility of the integrated product. Work and Assembly remain authoritative for their own facts; the platform owns authorized navigation, relationship indexing and consistent action behavior across them. This is the substantive difference from an optional federated shell over two independent products.

Integration does not move source code, research warehouses or every provider record into the coordination repository. The integrated graph consists largely of typed references to authoritative resources plus native coordination/production control records and snapshots where history requires them.

### B2. Concrete modular structure

| Layer | Responsibility |
| --- | --- |
| Shared resource/action foundation | Canonical references, actor/policy context, revisions, drafts, proposals, exact action plans, receipts and reconciliation |
| Work domain | Projects, capability commitments, decisions, ownership, team collaboration, authority mappings and public/private projections |
| Assembly domain | Inquiry/production requests, question development, prepared assignments, exact inputs, returns, evidence and integration/publication qualification |
| Domain adapters | Research, software change, document production, editorial production and future product-specific semantics |
| Provider adapters | GitHub, Linear, document/storage services, delivery/deployment providers and the agreed Mach/execution integration |
| Read models | Permission-aware project pages, capability/evidence views, dependency matrices, search and compact agent briefs |
| Interfaces | One Style B workbench, focused embedded tools and the `na` company CLI over the same actions |

Initially these can be modules with explicit contracts, independent tests and limited write access to each other's state. Network services are extracted only for demonstrated access, scaling, runtime or ownership reasons. One integrated product does not require that all modules share one release schedule forever.

Product integration and credential/runtime isolation are separate choices. A worker reading untrusted research material should not inherit the provider credentials used for organizational updates. Scoped action workers can enforce the relevant authority and return receipts while remaining part of the same integrated product.

```mermaid
flowchart TB
  subgraph P["One company workspace and na interface"]
    W["Work domain: team process"]
    A["Assembly domain: production and composition"]
    F["Shared references, drafts, policy, actions and receipts"]
    W <--> A
    W --> F
    A --> F
  end
  F --> T["Provider adapters: GitHub, Linear, storage and delivery"]
  A --> D["Authoritative domain stores"]
  A --> M["Mach and agreed execution providers"]
```

### B3. One graph with typed, owned facts

Useful relationships include `specified-by`, `committed-to`, `implements`, `motivated-by`, `supports`, `derived-from`, `contradicts`, `depends-on`, `reviewed-as`, `included-in`, `published-as`, `observed-in` and `supersedes`.

A feature can have multiple investigations and PRs. A finding can motivate several capabilities. An artifact can support multiple projects. Each relationship identifies its source/authority, and some bind exact revisions. Delivery blockers and runtime dependencies are not collapsed into one arrow.

There is no mandatory master pipeline. A routine bug fix can start with a defect and PR. A new research question can start directly in Assembly. A private project note can remain a Work draft. A recurring research occurrence can run without opening a Linear issue for every question or finding.

The integrated platform should expose composite actions where useful. One operator review may explicitly record several typed decisions in one interaction, with each scope/hash and consequence visible. Distinct semantics need not produce repetitive human clicks.

### B4. Assembly becomes general production through domain profiles

Keep the existing regional path working as a supported profile. Introduce a general assignment envelope only where real use demands it: purpose, input references, task/dependency structure, constraints/budgets, desired outputs, return contract, policy and occurrence/attempt identity. Domain extensions supply their own metadata and validators.

| Domain | Important specific requirements | Integration/movement |
| --- | --- | --- |
| Regional intelligence | Geography, publication/retrieval/occurrence clocks, evidence, company identity, taxonomy and population limitations | Reviewed evidence/store changes and editorial candidates |
| Software | Source/base revision, component contracts, allowed change scope, tests, reviewer requirements and target environment | Patch/PR, code review, merge/build/deployment observations |
| Editorial/document production | Input eligibility, source attribution, intended audience, approved content and editorial version | Reviewed edition/document package and channel-specific delivery |
| Product composition | Compatible versions of data, code, templates, schemas and configuration | Qualified release manifest, target-specific checks and observed live outcome |

A Bay can represent a bounded staging composition through a domain adapter. A software branch may participate in one; an evidence change-set or edition workspace may participate in another. The concept should not be equated automatically with one Git branch or one CSV folder.

A product release can compose compatible code, a schema version, accepted data, presentation templates and relevant configuration. Its manifest must identify those exact inputs and their qualification, not merely a list of completed tickets. Developmental proof, publication permission, delivered version and observed usefulness remain separately attributable.

Current native `release` authorizes staged-Bay work only. General code merge, production deployment, public web delivery and email delivery remain prospective adapters/contracts. Work planning can observe these events; it must not fabricate them from issue closure.

### B5. A genuinely integrated workspace

A project/capability page can display organizational purpose, decisions, work commitments, associated questions, evidence, code/tests, staged changes, publication state and actual operational observations. Each panel shows its authoritative source and supported actions.

A research page can display original/developed questions, exact context, scope/time plan, run status, uncertainty, proposed changes, editorial candidates and linked Work improvements. A service page can show its contracts, consumers, implementation work, known failures and live bindings.

Users can enter through any of these pages and follow relationships. Agents use the same scoped action operations. Search includes only permitted resources. Public projections are explicit publishable resources rather than a visibility switch on the private workspace.

Focus can capture an edit base; typing can autosave a private draft; a meaningful checkpoint can create a validated revision. A source/document checkpoint may become a Git commit under policy. Publication and tool synchronization retain their own effects and receipts. Browser activity is not evidence that accepted content changed.

### B6. Benefits and failure modes

The integrated product gives continuity from intent to outcome, one interaction language, shared durable drafts/comments and less duplicate relationship bookkeeping. It supports the owner's ambition to progressively reduce tool switching and give agents a company-wide accountable interface.

Its largest danger is a universal model that flattens real differences. A private note must not need a research Dispatch; a code review must not become a generic evidence approval; a GitHub status must not settle a fact. An overgrown central module can couple unrelated workflows and delay actual useful research.

The remedy is specific: shared mechanics, owned domain contracts, narrow write interfaces, explicit dependency types and optional workflow templates. The user gets an integrated experience while maintainers can still locate who owns each rule.

## 8. One concrete loop, tested under both proposals

Illustrative scenario, not a claim that these events have occurred:

1. The team commits to a regional publication and a useful maintained industrial-intelligence product.
2. Assembly develops questions and prepares an appropriately scoped scan.
3. Returned evidence exposes a meaningful distinction that the present schema cannot represent.
4. Assembly retains the source evidence and produces a substantiated schema-improvement proposal.
5. Work relates it to a capability, evaluates priority and records the relevant decision and responsibility.
6. An implementation request binds the approved contract change, affected code/data, migration expectations and tests.
7. Execution produces a patch and test evidence; source-control providers report the actual PR/review/merge outcomes.
8. A compatible product composition references the code version, schema, data version and presentation assets.
9. Publication/deployment policy qualifies that composition; the delivery provider reports the actual outcome.
10. Observed behavior or new evidence produces further questions, defects or changes to the intended capability.

Under Proposal A, several steps cross a Work/Assembly connector, and each product remains useful if the other is absent. Under Proposal B, these are owned actions in one workspace and relationship model, with fewer context handoffs. In both, a schema proposal does not silently alter accepted records, and a completed coding task does not retroactively accept a research claim.

The full loop also exposes an important missing product concept: **a live outcome**. A release package is a composed candidate; a provider success is an observed delivery; product usefulness is another observation. Examples include a newsletter accessible to its intended audience, a functioning deployed UI, or a metric computed from the intended accepted population. Work completion cannot substitute for those observations.

## 9. Shared contracts useful under either proposal

| Contract | Minimum meaning |
| --- | --- |
| Typed resource reference | Authority/provider, type, stable identity, project/namespace and optional immutable revision/hash |
| Artifact manifest | Media/schema type, location, content address, provenance, audience and applicable retention |
| Action proposal | Principal, intent, affected resources, base revisions, parameters, expected effects, policy context, audience and idempotency key |
| Action receipt | Actual effects and resulting provider references/revisions; pending/partial/conflict/uncertain outcomes and recovery links |
| Typed review decision | Exact reviewed subject/revision, decision type, qualified authority, policy basis and disposition |
| Relationship | Typed/source-attributed link, optionally revision-specific; discoverability and audience constraints |
| Service capability declaration | Supported read/propose/apply operations, contract versions, limitations and binding requirements |
| Notification | Producer, subject/revision, correlation/causation, audience and authoritative retrieval reference |

These are proposed contracts, not newly implemented schemas or identities. Existing Assembly IDs and histories remain unchanged. Canonical company identity allocation and provider IDs have different purposes; GitHub's native issue identity is still a provider reference.

W3C PROV is a useful conceptual reference for entities, activities, agents and derivation. We can borrow its distinctions without adopting a full semantic-web implementation. An activity journal explains who did what; provenance explains which source, method and input revision supports an output. Neither replaces the other.

## 10. Classify the service ecosystem before drawing dependencies

The diagram's business Services/Goals/Promises concern what the company offers and undertakes. A cloud-storage capability or GitHub adapter is a technical support service. Keep business offerings linked to capabilities without treating every offered service as a running software process. Likewise, a project goal and the purpose frozen for one assignment can refer to the same canonical goal while retaining different scoped interpretations.

| Class | Examples | What the register should say |
| --- | --- | --- |
| Domain services | Project coordination, question development, Join, editorial qualification, software integration | Business meaning, authority, inputs/outputs and domain-specific transitions |
| Shared platform capabilities | Identity, authorization, artifact references, durable drafts, action receipts, retrieval | Reusable mechanics and guarantees/limitations |
| Provider adapters | GitHub, Linear, Drive, communication/calendar services, Mach integration | Actual supported operations, versioned bindings, permission scope and failure behavior |

A project's references may be stored through Drive. That does not mean the abstract Join capability inherently depends on Drive. Separate the logical requirement from the selected provider and the actual runtime availability dependency.

Generate at least the service-to-service contract matrix, capability-to-service coverage matrix and implementation-blocker view from typed records. Feedback loops are valid in the conceptual graph. A particular executable task-dependency graph may require acyclicity; that is a narrower rule.

## 11. Difficult cases and required behavior

| Case | Required behavior in either architecture |
| --- | --- |
| An agent updates GitHub but loses the response | Record uncertainty; reconcile by stable request/resource identity before retrying. |
| Linear updates but another provider fails | Retain each effect and resume the remaining work. Do not promise a cross-provider atomic transaction. |
| A person edits natively while a browser draft is open | Preserve the base and both changes; use provider revision controls where available and disclose weaker guarantees where unavailable. |
| A late AI answer references old material | Retain it as a stale proposal; it cannot overwrite the current human or accepted state. |
| A question reveals a missing database field | Preserve evidence, make a substantiated method/schema proposal and route implementation separately. |
| Routine research creates hundreds of findings | Keep production records in Assembly/domain stores; create coordination work only under scoped exception/deliverable policies. |
| A one-time comment looks reusable | Propose a scoped/versioned standing rule explicitly before applying it to future work. |
| A recurring autonomous activity | Use an adopted bounded mandate, distinct occurrences, budgets/limits and stopping conditions. |
| A private artifact is reused elsewhere | Preserve exact provenance/audience/scope; new links do not grant new publication authority. |
| Code/data need rollback or correction | Use domain-specific recovery. A code revert, evidence correction and editorial withdrawal have different meanings. |
| Work and Assembly build themselves | Work can coordinate development of Assembly, and Assembly can produce a code proposal for Work. Model explicit project instances/requests; metadata sync does not automatically trigger recursive rebuilds or research. |
| A module/provider is unavailable | Expose degraded freshness/actions while preserving unrelated reading, drafts and valid historical evidence. |

Use a durable queue/pullable receipts first where sufficient. A company-wide event bus, fully event-sourced implementation or independent deployment for every logical service is not a prerequisite.

An operation need not run a machine/agent workflow merely because it is accountable. A bounded authenticated provider metadata update can use the coordination action worker. Costly research, builds and agent work use the appropriate agreed executor. The final Work/Assembly/Mach responsibility contract must make that distinction explicit rather than sending every browser focus event through a shell task.

Actual authorization combines applicable organization/process permission, domain acceptance, audience/publication policy and provider capability. One strong typed action can satisfy these conditions without requiring a human review at every minor step. Standing mandates are scoped and revocable. A permissive generic update action must not bypass domain-specific review.

For files, distinguish editable source, private draft, immutable snapshot, pending request, receipt and rebuildable view. CSV registries and document files remain viable initially with managed writes, concurrency/recovery checks and indexes. Direct browser filesystem writes and one Git commit per keystroke are not the design. The eventual need for transactional/index storage should be demonstrated rather than assumed away.

## 12. Comparative decision table

| Criterion | Proposal A: independent products | Proposal B: one integrated product |
| --- | --- | --- |
| Primary adoption | Each product can attract/usefully serve different users | Same users traverse one connected workspace |
| Product promise | Two coherent products with a documented connector | One coherent company work/production environment |
| Shared context | Exchanged through explicit references/contracts | Directly navigable in one relationship index |
| Domain authority | Separate owned models and services | Distinct owned modules inside one product |
| Release freedom | Strong independent product cadence | Modular freedom, with shared-foundation coordination |
| Access/fault isolation | Can justify separate trust/runtime boundaries | Requires deliberate internal policy and failure isolation |
| Initial implementation | More connector/version negotiation work | Less inter-product plumbing, more discipline around shared boundaries |
| UI | Independent homes with optional federation | Integrated project/capability/research/production views |
| CLI | One `na` gateway can route to independent products | One `na` action surface with explicit owning modules |
| Broad nonproduction company work | Naturally stays within Work | Must remain lightweight and optional relative to Assembly workflows |
| Recurring autonomous production | Assembly can operate without Work | Assembly module operates under pinned mandates without ticket-per-action bureaucracy |
| Risk | Duplicate models or a distributed monolith | A universal model, overcentralized authority or platform sprawl |
| Strongest evidence for choosing it | Different adopters/owners or demonstrated independent runtime/security requirements | Shared users, rich cross-domain context and the desired unified operating product |

Product identity, domain ownership, repository organization and deployment topology are four separate decisions. A shared website does not prove unified product semantics; a shared repository does not erase domain ownership; multiple services do not prove independent usefulness.

## 13. Recommended evolutionary path

1. **Adopt the names and purpose distinction now.** Work covers team process and tool coordination; Assembly covers inquiry, production, integration and qualified outcomes. Ownership of specific shared facts must be explicit.
2. **Choose the integrated product as the present direction if the owner agrees.** Keep Work and Assembly as modules with their own records, transition rules and acceptance policies. Preserve provider/domain-store authority.
3. **Extract a minimal common foundation from actual needs.** Start with references, revisions, action plans, typed decisions and receipts; avoid writing a universal workflow language before useful paths exist.
4. **Build Work's first narrow slice.** Coordinate approved project/specification/capability material between GitHub, WORK/Tasktivity and private documentation. A configured Linear adapter is optional; no Linear credentials are needed for the native workflow. Apply the original role reference and publication policy.
5. **Continue Assembly's immediate regional capability.** Complete question-development methods and evaluate specific prepared scans and returned results. Do not let the platform vision become a dependency for useful regional outcomes.
6. **Connect one meaningful cross-domain loop.** A research finding that proposes a schema/product improvement is a strong pilot. Trace the accepted requirement to a patch, tests and actual target-specific delivery evidence.
7. **Add the unified Style B workbench over proven actions when UI work resumes.** Show source authority, drafts, proposals, exact changes and real outcomes. Avoid fake integrations or a compulsory linear wizard.
8. **Validate a second project and a nonregional production profile.** Demonstrate reuse without regional fields leaking into unrelated work.
9. **Extract separate product/deployment boundaries only when justified.** Keep versioned boundaries and exportable records from the outset so future independence is feasible.

The architecture choice should not force immediate repository moves, profile-ID changes, data migration, command breakage or new public/private synchronization. Those need their own reviewed plans. The GitHub App/token remains the prerequisite for external configuration; final Mach integration and publication are separate owner-governed work.

## 14. Evidence for deciding, rather than debating abstractions indefinitely

Before committing to a larger architecture, demonstrate:

- Work-only usefulness: a private project/specification change can be coordinated and publicly projected without a research workflow.
- Assembly-only usefulness: an authorized recurring research occurrence can complete and be reviewed while planning synchronization is unavailable.
- Shared-artifact discipline: one specification/provider record has one editable authority and exact production snapshots.
- Joint workflow: accepted research motivates a reviewed product/schema change and a traceable live outcome.
- Correct independence of decisions: issue closure cannot accept evidence; digest acceptance cannot approve exact writes; merge cannot establish deployment; deployment cannot establish product usefulness.
- Policy-respecting automation: repeat runs, repairs and coordination updates remain within bounded adopted authority.
- Recovery: uncertain and partial external actions resume without duplicate records or silent overwrites.
- Honest UI: each state displays evidence, source, freshness and remaining uncertainty.
- Baseline preservation: all 66 reference roles remain traceable to an owned capability, explicit shared contract or reasoned deferral.

These tests let us choose deployment/product separation from experience. They do not postpone the immediate decision about clear ownership.

## 15. Source and analysis register

Internal sources inspected:

- `assembly-system/docs/design.md`: original owner decisions and early inference boundaries.
- `assembly-system/docs/local-pipeline.md`: implemented production control, exact reviews, staged-only release and remaining integrations.
- `assembly-system/docs/preparation-bundles.md`: independent reviews, immutable inputs, library retrieval and finalization.
- `assembly-system/docs/operator-workspace-proposal.md`: nonlinear preparation/commentary vision and current limitations.
- `assembly-system/docs/work-system/reference/three-surface-responsibility-matrix-v1.md`: complete original 66-role baseline.
- `assembly-system/docs/work-system/company-cli-and-workspace-proposal.md`: Work preparation, command baseline and previous architectural assumption.
- `assembly-system/assembly/pipeline.py`, `preparation.py`, `locking.py`: current regional constraints, review binding and single-root writer scope.
- `na-research/research/routines/REGIONAL-CYCLE.md` and `ASSEMBLY-LOCAL-PIPELINE.md`: domain adapters, review/Join and publication boundaries.
- Original owner Assembly diagram.

External primary references:

- [Martin Fowler: Bounded Context](https://www.martinfowler.com/bliki/BoundedContext.html): distinct models and explicit relations where terms overlap. This supports domain clarity; it does not decide product packaging for us.
- [W3C PROV-DM](https://www.w3.org/TR/prov-dm/): entities, activities, agents and derivation, useful for provenance concepts without requiring a particular storage technology.
- [GitHub: deployment environments](https://docs.github.com/en/actions/concepts/workflows-and-actions/deployment-environments): target-specific deployment controls illustrate why merge/release planning and observed deployment differ.

Parallel analyses: Work intention/domain model; Assembly diagram and implementation; adversarial architecture comparison and failure cases. All were read-only. No new connector, application service, record migration, public publication, machine-flow change or source commit was performed for this analysis.

Process finding: resolve product identity, domain authority, storage and deployment as separate choices. Reusing exact-change/receipt machinery is valuable; sharing every state or approval meaning is not. Keep the earlier responsibility matrix immutable while architectural proposals evolve.
