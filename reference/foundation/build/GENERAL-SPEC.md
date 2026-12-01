> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Assemble — general architecture

Version: 0.2.0-draft · working draft; not published or fully qualified

Universal architectural and textual account; organization-specific purposes/providers are applied through a separate profile.

Descriptive specification only. Composition, installation and reconstruction grant no native permissions.

## Purpose, intentions and the common factory

Assemble is a general system for describing, coordinating, realizing, reviewing and maintaining work across business lines.

Work can begin with a human intention, a question, an operational problem, a proposed product, an existing service description or an external submission. Preserve the original meaning before deriving tasks or interpretations. A capture can remain incomplete while its unresolved scope, authority or desired outcome is made explicit.

ABC describes the organization and its arrangements; MAKE prepares and realizes contributions; WORK coordinates continuity and priorities. Execution and integration are separate responsibilities. The same underlying work may serve several products or business lines without being assigned an artificial primary commercial destination.

The system is open to new kinds of work. News research is one domain adapter, not the definition of MAKE or Dispatch. Software development, spatial processing, operational improvement and physical production can use the common lifecycle through appropriate input, output, validation and review contracts.

The architecture is both textual and machine-readable. Terms explain meaning; service specifications explain behavior and boundaries; interfaces describe exchanges; reconstruction resources describe setup. Architecture completeness and implementation completeness are assessed separately.

Requirements:

- `purpose.1` — Preserve original submissions separately from interpretations.
- `purpose.2` — Treat the common work lifecycle as domain-independent.
- `purpose.3` — Retain unresolved choices instead of inventing missing intentions or results.

## Systems, services, microservices and dependency ownership

Compose capabilities through explicit responsibilities and interfaces, with consistent resources at every level.

A top-level service owns a major responsibility. Its microservices or subsystems carry narrower responsibilities, which may share a source repository or process. Record deployment and state ownership explicitly; a folder, descriptive name or microservice label does not prove independent operation.

Each registered component maintains component, terms, interfaces, commands, layout, reconstruction and evidence resources plus a human introduction. Shared terms have one defining owner. Consumers reference definitions and contracts; they do not maintain competing interpretations under the same key.

Architecture dependencies describe responsibilities, information flows and authority. Package dependencies describe the code, runtime, versions and prerequisites required to run an implementation. Reuse authoritative package manifests and lockfiles rather than manually recreating their dependency graphs in prose.

The independent assemble-specs product collects committed bundles upward, assembles parent and whole-system views, and explains relationships crossing service boundaries. Source pins and content hashes identify a collected snapshot. Local bindings locate sources; they are not part of universal service meaning.

Requirements:

- `composition.1` — Separate containment, information flow and installation dependencies.
- `composition.2` — Keep a single editable owner for each definition and contract.
- `composition.3` — Generate aggregate copies and retain their provenance.

## Native identity, organization and classification

Keep identities, organizational relationships, work classifications and display names distinct.

ABC native identities identify organizational objects and arrangements. MAKE preserves its own native question, Dispatch, digest and Join identities. Provider references bind existing identities without replacing or reminting them. Descriptive specification keys and catalogue anchors are vocabulary, not native company identities.

An organizational unit expresses responsibility or structure; a business line expresses a line of value or commercial output. A service reference identifies the responsible technical capability. Work type classifies the work independently of those commercial and organizational groupings.

A system reference can identify an adopted grouping. System name and type can provide display and administrative metadata, but labels do not prove identity, ownership or executable authority. Shared upstream work can retain several downstream relationships without an invented primary business-line assignment.

For projections, preserve provider, native kind and native identifier together. Native revisions, record hashes, artifact hashes and observed timestamps have different meanings. A source key suggesting a company, place or event is not a reviewed canonical identity.

Requirements:

- `identity.1` — Only the authoritative native issuer allocates its identities.
- `identity.2` — Preserve existing provider IDs and revision meanings.
- `identity.3` — Do not infer authority or organizational identity from display labels.

## Contracts, technical agreements and human Promises

Describe obligations precisely while preserving their participants, adoption state and evidence.

A contract describes participants, roles, purpose, scope, exchanges, acceptance conditions, exceptions and evolution. Structural completeness can make an arrangement reviewable; it does not by itself adopt the arrangement, establish counterpart acceptance or authorize an effect.

Technical agreements express observable obligations of tools, infrastructure and interfaces. An observation identifies the exact agreement revision and check, then states met, partially met, unmet or not observable with supporting evidence and limitations. Operational telemetry can supply evidence without becoming an agreement decision.

Human-facing Promises express value to operators, customers and purchasers. A tool meeting a technical check may support a Promise, but does not prove the human outcome. Preserve both layers and their relationship rather than using a successful infrastructure measurement as customer acceptance.

Contract changes must identify affected producers and consumers, compatibility requirements and migration decisions. Preserve old frozen work and sealed records under their original contracts. Changed live source or configuration does not retroactively alter a completed agreement observation or Dispatch.

Requirements:

- `contracts.1` — Distinguish draft, adopted and active arrangements.
- `contracts.2` — Bind consequential reviews and technical observations to exact versions.
- `contracts.3` — Retain exceptions and not-observable outcomes.
- `contracts.4` — Keep technical compliance and human benefit as separate claims.

## Approval boundaries and consequential effects

Carry permissions through explicit native decisions; success at one stage does not approve later effects.

Capture, interpretation, question review, composition review, execution permission, digest review, granular information review, exact Join approval, production promotion and external publication are distinct decisions. Each decision identifies its actor, scope, current inputs and evidence.

Preparation can freeze an assignment without approving its execution. Execution can complete without accepting its findings. A valid return can enter review without factual approval. Digest acceptance permits a propose-only Join request, while granular decisions determine which candidate records can contribute to exact writes.

An accepted exact Join proposal can authorize an isolated staged bay. Production promotion, edition selection, public disclosure and delivery to recipients retain their own boundaries. Source-code PR approval or a clean Git merge does not substitute for native information approval.

For native mutations, use the owning service's preview/apply protocol and exact revision or plan binding where supported. Failed or stale previews need fresh inspection. Never manufacture a named human review, transfer writer ownership through a snapshot, or treat an organization profile as executable permission.

Requirements:

- `authority.1` — Keep decision kinds separate even if one operator performs several.
- `authority.2` — Record the exact inputs and scope of each consequential authorization.
- `authority.3` — Invalidate affected approvals when their bound inputs change.

## Questions, requests, composition and finalization

Develop intentions into bounded, reviewable work while preserving originals and commentary.

A Bundle Request preserves the original request and attribution. A Preparation Bundle composes selected question snapshots, framing, reasons, supporting references, outcomes and anchored commentary. Native profiles hold pointers, hashes and control state; content remains in external artifact storage.

Question review concerns exact question content. Bundle review concerns exact composition. Accepting one does not accept the other. Substantive edits expose stale snapshots or reviews, while retiring a composition does not delete its questions. Readiness at this stage means current composition/question acceptance, not completed execution metadata or guaranteed coverage.

Supporting libraries supply explicitly selected, versioned reference, taxonomy, framing or rule blocks. Retrieval and ranking help operators find existing material; they do not interpret arbitrary intentions or establish factual truth. Comments retain the exact target version and their disposition rather than being silently absorbed.

Finalization binds reviewed composition, original question mapping, recipe, time plan, output location and attempt into a previewed execution occurrence. The emitted Dispatch and work package retain preparation lineage. Direct authored recipe preparation and richer future refinement remain identifiable paths.

Requirements:

- `preparation.1` — Keep question review and composition review independent.
- `preparation.2` — Freeze exact source material and recipe/support versions.
- `preparation.3` — Preserve commentary, unresolved choices and stale-state visibility.

## Dispatch, domain work packages and routing

Dispatch freezes an accountable unit of work; domain adapters define what that work produces.

A Dispatch binds native identity, selected scope, original-question development, immutable inputs, support hashes, tasks, budgets, time framing and the required return contract. It describes an execution occurrence. Replaying compatible identical preparation reuses its identity; changed occurrence inputs require an explicit new attempt.

A domain work package supplies the specialized task vocabulary, contextual inputs, output families and acceptance checks. Dispatch should carry references to that domain contract rather than treating an article or event as the universal work item. Common identifiers, lineage, evidence and accountability remain available across domains.

Routing binds an already frozen assignment to an executor and machine. Transport and local adoption preserve frozen bytes while rebinding permitted local tool/artifact paths through explicit configuration. An actual execution gateway can require its own before-run approval and return an actual run identity.

Ambiguous submission must be reconciled before retry. A routing packet, worker receipt or installation does not prove the task ran. Additional non-news work packages and adapters are proposed extension work; the existing news-specific harness is not asserted to execute arbitrary GIS or software tasks.

Requirements:

- `dispatch.1` — Keep domain task semantics separate from the common Dispatch envelope.
- `dispatch.2` — Preserve frozen identity, hashes and occurrence lineage across machines.
- `dispatch.3` — Record actual execution identities and distinguish planned, submitted and observed work.

## Workers, journals, resources and returns

A worker executes bounded work and reports what happened, with explicit evidence and limitations.

Workers consume frozen assignments through a versioned domain contract. Journals and checkpoints retain task attempts, actions, input context, outcomes, dependency readiness, resource reservations and actual/reported usage. Missing, inaccessible, unsearched or contradicted evidence remains visible.

The research harness distinguishes positive research work from skeptical verification of claims. Reservations, bounded repairs, stopping reasons and usage basis make execution accountable. Logging an externally reported action does not independently meter or verify that provider.

A sealed return carries the assignment identity/hash, execution lineage, result status, artifact manifest, counts, coverage and limitations. Receipt checks contained paths, hashes, required artifact closure and contract compatibility before native intake. Integrity validation is distinct from semantic truth.

Workers do not become native issuers by receiving a restored store. Separate outputs and unique execution identities permit parallel collection; shared canonical mutation, assignment ownership and conflict reconciliation retain their native boundaries. A future generic worker protocol must declare which existing news-specific rules are retained or adapted.

Requirements:

- `execution.1` — Preserve actual producer attribution and measured/reported/estimated usage basis.
- `execution.2` — Return complete required artifacts rather than an untraceable summary alone.
- `execution.3` — Keep worker completion and factual acceptance independent.

## Digest, granular review, Join and Bays

Integration is a reviewed change process with exact baselines and separate staged outcomes.

A digest is the native receipt/review grouping for a returned package. Its counts and coverage report what was submitted; they do not establish recall, truth or regional vitality. Digest acceptance, rework and rejection remain distinct from individual record, evidence and identity decisions.

Join names a bounded integration capability and an integration operation. The native Join review record points to an exact change proposal. The proposal binds its request, Dispatch/digest lineage, source baseline, proposed rows or domain outputs, before/after hashes and deferred material. Approval concerns those exact bytes.

A Bay is a bounded accumulation or staged integration workspace. MAKE's general Bay profile describes a time-limited accumulation branch; the current information Join implementation creates a separate filesystem bay containing staged CSVs, a local SQLite mirror, provenance and receipts. Do not assume every staged bay is a Git branch or automatically has a native Bay profile.

Staging verifies exact authorization and baseline, then creates a separate resulting state. A changed baseline requires renewed proposal and review. Production promotion is a separate integration action. The data-PR analogy is useful: proposal, review and staged state are explicit, while native information decisions are not replaced by Git PR state.

Requirements:

- `integration.1` — Review exact proposed changes against an identified baseline.
- `integration.2` — Keep staging separate from production promotion.
- `integration.3` — Preserve replays, deferred pools, conflicts and changed-baseline failures.

## Records, evidence, taxonomy and read models

Preserve domain-specific information and uncertainty while offering useful, bounded projections.

Records encompasses substantive entities, products, processes, places, sources, observations, news and assessments. These retain different native schemas and review semantics. A common lineage/reference envelope can connect them without forcing all information into a news schema.

Source access, exact preserved content, publication date, occurrence date, observation time and effective time are distinct. Claims should retain field-level support, attribution, uncertainty, source independence and conflicts. A concise summary is an interpretation of evidence, not a replacement for its provenance.

Taxonomies, regional scope, lenses, output families and matching methods belong to their domain owners and adopted versions. Identity suggestions remain candidates until reviewed. Derived assessments need their inputs, method, population/denominator where relevant, units and caveats.

Operator Index is the private index of company structure and work, linking to substantive Records and their context. Explore is intended as a unified view across databases of relevant assets and entities, with distinct internal-company and public views. The views retain native source ownership and use explicit supported projections and visibility/editorial rules. Aggregation does not merge write authority or automatically make private material public.

Requirements:

- `records.1` — Keep evidence, identity, workflow, editorial and visibility states separate.
- `records.2` — Preserve domain schemas, uncertainty and contradictory evidence.
- `records.3` — Give each read model a source owner, version and visibility boundary.

## WORK, Issues, Repos and operator continuity

Coordinate priorities and changes through explicit providers while preserving native operating authority.

WORK maintains undertaking continuity: goals, priorities, milestones, assignments, dates, blockers, acceptance, review follow-up, handovers and decisions. Issues and Repos are top-level service responsibilities. Their chosen external providers are organization bindings rather than universal requirements.

Repos owns source versioning, branches, code review and implementation evidence. Issues owns delivery coordination under adopted field ownership. Native company and production services retain their runtime records and review decisions. Cross-link identities and generate selected views instead of independently editing the same field in several systems.

Agents begin with a bounded assignment, current source instructions, necessary context and explicit approval limits. They return changed source, evidence, actual checks, unresolved work and a durable handoff. Reusable lessons and documented decisions improve later operation without turning historical notes into current executable instructions.

Readiness must distinguish proposed, specified, implemented, checked and operational. A broad capability label, complete issue table or successful unit check does not establish full product operation. Compatibility, migrations, deprecations and retirement require recorded decisions and caller/state accounting.

Requirements:

- `coordination.1` — Declare field and decision ownership across providers.
- `coordination.2` — Keep source changes, delivery acceptance and native fact approval distinct.
- `coordination.3` — Preserve concise handovers and unresolved work.

## Workwarrior, streams, telemetry and technical observations

Observe scoped execution and operational resources without manufacturing business acceptance.

Workwarrior combines scoped profiles and underlying work/time/journal/accounting resources. Operations records organization, instance and profile explicitly, with requests, assignments, attempts, events and receipts. Personal profiles and historical runs are not silently enrolled into a new organization scope.

Stream records append-only actor events; lenses derive views under declared interpretation and weighting. Reconstructed observations are labeled as such. Importing historical evidence does not create live or historical timers by implication.

Telemetry retains actual producer, time, source binding and usage basis. Agreement observations reference exact technical obligations and identify what can or cannot be observed. Heartbeats, counters and an available event file do not establish a working distributed live feed.

Operational failures need durable diagnostics, ownership and reconciliation. An ambiguous already-committed business effect is reconciled before retry. Incidents, defects, unmet obligations and recovery steps remain traceable to their source, not collapsed into a single green/red completion flag.

Requirements:

- `operations.1` — Keep organization, instance, profile and actor explicit.
- `operations.2` — Distinguish reconstructed evidence from live observation.
- `operations.3` — Keep operational completion separate from information approval and human Promise fulfillment.

## Product composition, editorial decisions and publication

Compose reviewed outputs for distinct products and channels with reproducible selection and honest presentation.

Publish consumes verified, reviewed projections rather than mutating source evidence or accepting facts. An edition defines explicit membership, ordering, scope, lineage, issue identity and editorial state. An empty or limited draft can be valid without proving coverage or publication readiness.

Renderers preserve reviewed qualifications, original flags and safe public notes. Source quantities retain their stated meanings; unknown values remain unknown. Channel-specific layouts may differ while consuming the same selected membership and accepted interpretation.

Web, reader, PDF/print and email are different output channels. A prepared build is not a sent email, deployed website or approved public release. Recipient lists, public access, subscriber data and credentials remain outside general source specifications and unpublished build inputs.

Corrections and release versions should preserve the original inputs, interpretation, approval and changed evidence. This is a general architectural requirement; a specification must distinguish it from a claim that a complete release/correction subsystem is already implemented.

Requirements:

- `publishing.1` — Use explicit reviewed membership and preserve editorial labels.
- `publishing.2` — Separate rendering, release approval and external delivery.
- `publishing.3` — Keep private review notes and unsafe runtime paths out of public projections.

## Machines, installation, storage and transport

Reconstruct tools and connect machines without conflating source, installation, configuration and state.

Maintained repositories hold source; feature worktrees isolate development. Installed releases live separately, pinned to identified source revisions with provenance receipts. Configuration, credentials, live stores, unique evidence, generated artifacts and caches each have an explicit role outside operational source code.

Autos owns reviewed installation data and code deployment; Mach owns machine configuration and execution permissions. Setup requirements name capabilities and parameterized locations rather than requiring a particular user, hostname, disk or provider. Existing launchers and native ownership require explicit migration decisions.

The working transport exchanges assignments, returns, handoffs and selected immutable read projections. A transport copy does not grant write authority or prove browser refresh. Native live databases and Git worktrees require their appropriate storage and source protocols rather than indiscriminate folder replication.

Data volume can require complete lightweight catalogues, compact previews and selected immutable working packs while a designated host retains bulk originals. Backups, snapshots and restores preserve provenance and consistency. A restored inspection replica remains inactive as a native writer until ownership is explicitly resolved.

Requirements:

- `machines.1` — Keep operational installations independent of development checkouts.
- `machines.2` — Preserve one declared native writer per authoritative store.
- `machines.3` — Record storage, schedule and configuration changes in their owning inventory.
- `machines.4` — Choose replication by data role and machine capacity.

## Reconstruction, qualification, customization and extension

Maintain a general specification and explicit organization profiles with traceable differences.

General service meaning, contract approach, approval boundaries, native identities, provenance and lifecycle principles belong to Assemble. Organizations describe what they use it for, their products, adopted methods, chosen provider bindings, machines and departures from the baseline in a separate profile.

A profile names the exact general version and content hash, then records additions or replacements by stable dictionary paths. Each difference carries its reason, decision basis and implementation status. Composition produces an effective specification and a difference ledger while preserving the unchanged base. A profile is descriptive and grants no runtime permission.

Reconstruction is an ordered, reviewed setup plan derived from declared capabilities, sources and dependencies. Actual qualification needs a named scenario, environment, source revisions, input class, expected and observed outcomes and limitations. Source-only setup, fixture success and real remote workflow qualification are separate milestones.

Full architecture maintenance requires coverage accounting: original responsibilities, known record types, command surfaces, interfaces and domain catalogs should each map to a specification location or an explicit gap. Counts alone do not establish depth. New adapters and taxonomies enter through reviewed definitions and contracts; they are not assumed implemented because their names appear in a proposal.

Requirements:

- `evolution.1` — Keep the general baseline immutable during profile composition.
- `evolution.2` — Require explicit reasons and exact base binding for local differences.
- `evolution.3` — Track documentary coverage separately from implementation qualification.

## Component operating accounts

### Assemble

`assemble` · system

The company work system: intentions and evidence enter MAKE, then feed distinct products and business lines.

### Assemble Specs

`assemble-specs` · specification-product

Maintain service-owned descriptions and aggregate them into a reproducible architecture, glossary and setup blueprint.

### ABC

`abc` · top-level-service

Original intentions, typed organizational objects, arrangements and adopted decisions.

Capture preserves exact originals. Interpretation, relationship proposals, refinement, mandates, revocations and decisions retain their own records and revisions. Compilation selects explicit seeds, graph traversal and bounded context; it does not invent unrecorded relationships.

Native plan/apply binds current records, workspace identity and retry keys. Transactions preserve revisions, events and receipts. A replica does not gain issuer authority; drafted contracts do not acquire adoption from structural completeness.

Company requests can prepare MAKE work and inspect scoped operations through explicit provider adapters. Narrative Promises, technical obligations, units, services and business lines remain distinct. External counterpart acceptance and automated external-provider integration require their own evidence.

### MAKE

`make` · top-level-service

Preparation and realization of contributions across domains and business lines.

The native front door manages typed profiles, changes, retirements and supersession. Content lives at external pointers with hashes. Questions and bundle requests develop through reviewed preparation into frozen Dispatches; returned work enters digest, granular review and exact Join pathways.

Native IDs, occurrence/retry meanings, exact source snapshots and review histories remain authoritative. Planning can report missing scope without inventing it. Code-source merges do not change approval state.

Common work envelopes should support new domain adapters. News, GIS and software outputs require different schemas and validators; the current news implementation is not a completed generic execution engine.

### Preparation Bundles

`make.preparation` · microservice

Mutable, attributable development of bounded work before freezing.

Bundle Requests preserve original text and actor. Compositions reuse question snapshots, reasons, framing, outcomes, supporting blocks and anchored commentary. Question review and bundle review are separate. Readiness is recomputed from current bindings.

Finalization previews exact composition/question/recipe/time/output/attempt inputs and refuses stale changes. Comments remain recorded even when unresolved or detached by composition edits.

Versioned libraries retrieve references, taxonomies, framing and rules through explicit compatible selections. Connected AI decomposition, arbitrary nested anchors and semantic resolution remain separate capabilities.

### Dispatch

`make.dispatch` · microservice

A frozen native assignment and accountable execution occurrence.

Dispatch binds question development, scope, time plan, tasks, reference bytes, budgets, output requirements and return contract. Routing selects an executor/machine after preparation. Local adoption preserves exact assignment content and rebinds permitted installed paths.

An actual machine-run approval remains separate from assignment creation. Identical retries reuse native lineage; changed occurrence inputs require an explicit attempt. Returned identities, hashes and artifact closure must match.

General extension seams are proposed as work recipes, domain work packages, output contracts and validators. Future GIS/software execution must declare these resources rather than extending news-only fields implicitly.

### News Researcher

`make.news-researcher` · microservice

The optional domain-specific news research worker.

The harness reserves resources, journals task attempts/actions, projects focused context, handles checked dependencies, records inquiry outcomes, performs bounded repair and seals a report. Arrival packaging binds exact Dispatch and returned packet/evidence hashes.

Usage basis distinguishes measured, reported and estimated. Provider activity outside a direct adapter is not independently metered by logging it. Seal and schema checks validate integrity and accountability, not every claim.

This worker remains named News Researcher. Other domains can use additional workers behind the common Dispatch lifecycle; no generic-worker claim is made for this implementation.

### Join

`make.join` · microservice

Typed, baseline-bound integration proposals and isolated staging.

Join reads the accepted request and reviewed workspace, computes exact changes and emits machine-readable writes plus a readable review. Deferred output pools remain explicit when no approved adapter exists. Authorization binds the reviewed proposal and its lineage.

Stage requires accepted exact hashes, unchanged source tables and a separate destination. It creates an isolated bay with receipts and staged data; replay checks ownership and output hashes. Production promotion is a separate action.

The general Bay profile models an accumulation branch; the implemented information bay can be a filesystem store rather than a Git branch. Future spatial and software changes need domain-specific proposal and integration contracts.

### Digest and record review

`make.review` · microservice

Native review of returned packages and granular candidate material.

Receipt verifies the frozen input and sealed result before registering a digest. Digest acceptance, rework or rejection applies to the returned package. Record, field-evidence, identity and editorial decisions retain separate scopes and evidence.

Accepted digest status permits a propose-only request and does not approve every record. Exact Join review binds the resulting proposal bytes; changed inputs or baseline require renewed decisions.

Review interfaces may present related decisions together while keeping their native targets and meanings separate. Failed or limited results retain honest diagnostic and coverage states.

### Regional News

`make.regional-news` · domain-adapter

A reusable regional news domain adapter and editorial preparation method.

Regional profiles, explicit time plans, original question treatments, developed inquiries, source-access evidence and accepted taxonomies specialize common preparation. Candidate sources, observations, field support, assessments and conflicts retain domain schemas.

Date roles, scope, identity matching, quantity meaning and source independence remain explicit. Candidate evidence and internal assessments are not silently promoted into public factual assertions.

Specific desks, geographic membership, issue numbering and product priorities belong to the organization profile. Domain implementation does not redefine MAKE as a news-only system.

### Sector Research

`make.sector-research` · domain-adapter

Reusable sector research maintenance capabilities.

Sector-specific maintenance and validators retain their source ownership. Evidence originals and runtime records remain external. Native methods, schemas and campaign context need to be referenced rather than flattened into a generic news table.

A maintenance module is not automatically an independently installed worker or approved campaign. Preserve domain review and original-evidence boundaries.

A complete typed sector work-package/output adapter is an explicit extension gap; current source presence is not a qualified end-to-end campaign.

### WORK

`work` · top-level-service

Coordination and continuity across services, people and providers.

Maintain scope, priorities, milestones, assignments, dates, acceptance, blockers, source checkpoints, handovers and decisions. Link provider-native records under declared field ownership and publish only chosen projections.

WORK does not own native company IDs, production facts, Join approvals or executable installation manifests. Priority, technical completion, factual approval and public release keep distinct meanings.

The maintained responsibility model covers direction, planning, implementation evidence, operations, communication and synchronization. Its 66 roles are design responsibilities to account for, not 66 implemented services.

### Autos

`autos` · top-level-service

Reviewed installation, code deployment and selected transfer/export orchestration.

Installation data pins exact source commits and declared component relationships. Code deployment uses known recipes and argument vectors. Provenance receipts distinguish installed versions from checkout revisions; configuration and native state remain external.

Installation confers no fact, identity, Join, publication or multiple-writer authority. Unsafe paths, stale declarations, conflicting ownership and incompatible source inputs must be refused by the owning implementation.

Exports and assignment transfer use declared contracts. Reconstruction can reuse these capabilities while keeping source-only planning, real deployment and actual remote qualification distinct.

### Operator Index

`operator-index` · read-projection

A private read projection of organizational structure and work.

Index ABC/MAKE provider records and linked operational/enrichment references with native tuples, revisions or observed hashes. Preserve workflow, evidence, identity, editorial and visibility states separately.

Read/index operations do not become native writers. Substantive Records remain under their domain owners. Existing records-named schemas and paths are implementation aliases until a coordinated migration.

The Operator interface can consume the index alongside provider-native planning/mutation APIs. It must expose supported actions and stale/missing exports honestly.

### Mach

`mach` · top-level-service

Machine configuration upkeep and permission-aware execution.

Inventory configuration, capabilities, documents, schedules and installed tools. Route a bounded brief to an actual executor and retain the actual run identity, approval gates, transcript/return references and outcome.

A submitted brief is not proof of execution. Reconcile ambiguous runs before retry. Machine configuration and schedules change through their owner protocols and inventory records.

Organization-specific hosts, storage paths, tool choices and notification channels belong in bindings/profile data. A distributed live observation bridge is not presumed complete.

### Workwarrior

`workwarrior` · top-level-service

Scoped operational resources, actor activity and derived views.

Profiles isolate underlying task, time, journal and accounting context. Operations and streams extend that foundation with scoped requests/events and actor capture. Service categories and native provider prerequisites remain owned by the source implementation.

Do not enroll personal/historical profiles implicitly. An installed operations command is not proof that every optional underlying provider or broad service category is available.

The specification must describe operations, streams, lenses and telemetry without claiming a universal live remote feed or treating productivity state as factual acceptance.

### Operations

`workwarrior.operations` · microservice

Scoped work requests, assignments, attempts, events and receipts.

Bind organization, instance and profile; preserve provider IDs/revisions and explicit actor attribution. Preview plans and actual receipts connect operational work to company/production references.

Completion is operational evidence. It does not approve a digest, fact, Join proposal or public product. Request replay and source observations retain their original basis.

External resource adapters and imported observations require explicit connections and source scopes; historical reconstruction creates no historical timer.

### Stream

`workwarrior.stream` · subsystem

Append-only actor activity capture with derived operational lenses.

Actor events feed stream records, reconciliation, journal synchronization and lenses. Different weighting or interpretation can create different views from the same underlying activity.

Derived outputs must retain their source semantics; a lens is not an independent native authority. Actor identity and capture basis remain visible.

Full legacy Bash command categorization and fresh-machine provider setup remain documented inventory gaps, not absent capabilities.

### Operations telemetry

`workwarrior.telemetry` · subsystem

Attributable observations of technical and work behavior.

Retain source binding, actor, time, event basis and explicit agreement/check references. Separate live capture, externally reported observations, reconstructed imports and derived summaries.

Agreement fulfillment is bounded to the recorded check/revision. Missing observation yields not-observable rather than invented compliance. No automatic global live feed is implied.

Connect technical observations to human Promises through explicit reasoning; technical success alone does not demonstrate customer benefit.

### Publish

`publish` · top-level-service

Verified product composition and channel-specific draft rendering.

Read reviewed domain exports through explicit provider boundaries and verify their fingerprints/lineage. Preserve selected membership, safe public notes, quantities, dates, original flags and editorial states across web, reader, email and print/PDF views.

Do not write back to evidence/review stores or silently change statuses to satisfy a renderer. Rendering, sending, deployment, public release and correction registration are distinct effects.

Product branding, region assets, editorial voice, audience and issue numbering belong to the organization profile. Full distribution and correction automation remain separately qualified work.

### Service Data

`service-data` · data-packaging

Consistent checkpoints and selected information products, independent of native write authority.

The logical service-data category includes service-owned information and large unique objects. A repository can retain private content-addressed checkpoint objects and selected exports, while bulk spatial data can remain outside Git.

Live native stores retain their owning writers. A consistent snapshot preserves sealed bytes, IDs and accepted/unreviewed states but does not grant a second issuer or automatic merge.

Specific repository providers, data roots, retention, access and machine capacity choices belong in an organization profile and storage inventories.

### Issues

`issues` · top-level-service

The top-level responsibility for issue-based priorities and delivery tracking.

Maintain assignments, status, acceptance, blockers and milestones through an adopted provider and field ownership. Cross-link source/native references rather than replicating all record bodies.

Issue completion does not approve facts or native integration. Access permissions and workflow customizations require explicit provider administration.

Current provider selection is an organization binding. Future custom microservices are possible and are not asserted implemented.

### Repos

`repos` · top-level-service

The top-level responsibility for source versioning and review.

Maintain repositories, commits, branches, code PRs, releases and implementation evidence. Keep primary source, development worktrees and installed artifacts identifiable and distinct.

A source merge does not approve a candidate fact, native Join or publication. Preserve runtime data and credential boundaries of each repository.

Hosting provider and private/public repository choices are organization bindings. The specification product does not create or publish repositories automatically.

### Operator

`operator` · application

A private interface to organizational structure, work and supported native actions.

Consume the Operator Index and selected machine/service projections; route supported plans or requests to their actual native provider. Display stale, missing and unsupported states instead of simulating success.

A UI does not become a second database authority. Read projection visibility and native mutation permissions remain distinct. Availability on several machines does not imply shared write ownership.

Current UI implementation and refresh behavior require a source audit before claiming complete coverage. Product styling and host bindings belong to organization-specific resources.

### Records

`records` · information-capability

Substantive information about entities, products, processes, places, news and their evidence.

Preserve distinct domain schemas, source provenance, date roles, uncertainty, matching decisions and review states. Link company/production identities without reminting them from descriptive keys.

Records is not synonymous with the private Operator Index. A filtered public view needs an explicit safe projection and its own editorial/visibility decisions.

Extending domains should add reviewed adapters and type definitions. It should not force spatial layers, business contracts and articles into one universal fact table.

### Explore

`explore` · application

A unified investigative view across aggregated databases of assets and entities of concern to different parties.

Support discovery, filtering and relationships across declared native sources, including substantive Records and other relevant assets/entities. Provide distinct internal-company and public views while retaining source identities, provenance, qualifications and visibility rules.

Aggregating views does not consolidate native write authority or grant permission to disclose private records. Operator remains the work-oriented interface; Explore serves asset/entity discovery through supported read projections.

The comprehensive application and source/contract audit are pending. Earlier filtered Records views are predecessors, not proof of every planned interaction.

### Machine Flows

`machine-flows` · configuration-collection

Maintained machine configuration resources and inventories.

Keep instructions, configuration, skills, document indexes, storage roles and schedule registers in their authoritative tiered collections. Mach operates against these maintained resources.

Personal, organization-private and public projections follow their tier manifests. Machine inventory is not proof that a service is running or a schedule is installed.

Host names, actual locations, selected tools and cross-host replication choices belong to the organization or operator profile.

### Assemble Extension v1

`assemble-extension` · specification-protocol

Define the universal registration, compatibility and lifecycle approach for extending Assemble.

Declare all extension touchpoints, common contracts, consumer capabilities and explicit lineage. Compose reviewed specifications without executing domain tasks.

Specification registration grants no runtime permissions, native writer, factual approval or publication.

Spatial Work is a proposed worked example; general non-news runtime adapters remain implementation work.

## Assemble Extension v1

Allow alternate kinds of work through Assemble while preserving common service meaning, tools, local websites, data ownership and product interfaces.

v1 design specification; runtime extension registration is not implemented by these tools

### Define the domain and contribution

Start with a concrete question or required outcome. Identify the common lifecycle already sufficient and the genuinely different inputs, methods, outputs, checks and users. Name each contribution and its owner; do not create a new service merely because a folder is useful.

### Write the component and extension resources

Maintain the common eight-resource bundle in the owning extension folder. Add extension.json using assemble-extension/v1, with every touchpoint inheriting, extending or explaining non-applicability. Contract schemas and examples belong beside their owning implementation; references replace copied definitions.

### Declare producers and consumers

For every new artifact and interface, name its producer, versions, required consumers, read projection and allowed actions. Existing tools and websites must declare their supported types. Unsupported types remain visible as unsupported/not-configured; a proposed generic metadata view still needs implementation evidence.

### Plan source, configuration, storage and adapters

Reference existing package manifests and exact source pins. Identify external runtime/configuration/data roles and needed native/store/view/publishing adapters. Produce a reviewable setup plan; do not execute prose, run arbitrary declared shell hooks or enable a second writer.

### Qualify a bounded end-to-end fixture

Exercise one bounded representative case across preparation, frozen Dispatch, actual worker return, native intake/review, exact proposal and isolated staging. Check the selected local-view and publishing contracts and a retained existing-domain case. Preserve actual observations and gaps; document checks do not become runtime proof.

### Enable through the native owners

Enable only the capabilities their owners have actually implemented and qualified. Resolve required unsupported contracts before execution. Record migrations and permissions through native providers. Do not enable a runtime by changing this specification's status label.

### Evolve and retire compatibly

Version incompatible contracts and keep frozen historical work interpretable. Deprecation can stop new assignments while retaining old schemas, evidence and read paths. Account for callers and data before removing compatibility resources; no automatic rewriting of sealed artifacts.

| Touchpoint | Owner | Required account |
| --- | --- | --- |
| identity | abc | Declare native issuers, reference kinds and namespace/version rules. Preserve IDs and distinguish descriptive keys from canonical identities. |
| preparation | make.preparation | Declare original-intention development, reusable recipes, context blocks, domain vocabularies and acceptance criteria. |
| dispatch | make.dispatch | Declare the frozen domain selector, work package, task/dependency model, resources, output contract and occurrence bindings. |
| execution | mach | Declare executor requirements, supported worker roles, actual run attribution, journal/checkpoint contract and execution gates. |
| outputs | make.dispatch | Declare output artifact classes, required manifests, complete artifact closure, lineage and return-envelope compatibility. |
| validation | make.review | Declare deterministic checks and explicit unknown/not-applicable results, separately from semantic or human acceptance. |
| review | make.review | Declare package, record/evidence, identity and domain-specific decisions with their exact targets and actors. |
| join | make.join | Declare target baselines, exact change proposals, staged state, replay behavior and separate production promotion. |
| storage | target native service | Declare the target native service and its state writer, object/record placement, reference resolution and retention. Service Data supports selected export/checkpoint packaging; transport and replication preserve the target owner's authority. |
| operator-index | operator-index | Declare the private work/index projection and native links, preserving independent states and visibility. |
| web-views | operator | Declare supported consumers, summary/detail schemas, actions and visibility; specify unavailable/unknown behavior. |
| publishing | publish | Declare selected product/channel contracts and reviewed lineage; leave rendering, release and delivery separate. |
| operations | workwarrior.operations | Declare scoped requests, observations, usage basis, actual actors and technical agreement checks. |
| reconstruction | autos | Reference owned package manifests, source pins, configuration templates, capability/data requirements and setup evidence. |
| compatibility | assemble-specs | Declare producer/consumer version support, migration/deprecation rules, coexistence with existing domains and qualification state. |

## Defined terminology

### Acceptance criteria

Stated conditions for accepting work or a proposed change, under the relevant decision owner.

Key: `acceptance-criteria` · defining component: `work`

### Approval

An attributable decision against a stated scope and exact inputs; it does not automatically approve subsequent effects.

Key: `approval` · defining component: `assemble`

### Arrival

A sealed worker-return package bound to native Dispatch identity, inputs, report and artifact hashes.

Key: `arrival` · defining component: `make.news-researcher`

### Artifact

An identifiable file or structured output retained under a declared content, ownership and lineage contract.

Key: `artifact` · defining component: `service-data`

### Assemble

The whole company work system spanning services, tools, people, information and products.

Key: `assemble` · defining component: `assemble`

### Assemble Extension

A versioned domain/capability addition declaring all affected lifecycle, interface, view, storage and reconstruction touchpoints.

Key: `assemble-extension` · defining component: `assemble-extension`

### Attempt

An explicit execution/preparation retry distinction; changed bound inputs require the owning protocol's attempt rules.

Key: `attempt` · defining component: `make.dispatch`

### Authority boundary

The scope of an actor or provider's permitted consequential decisions and writes.

Key: `authority-boundary` · defining component: `assemble`

### Bay

A bounded accumulation or staged integration workspace. The general MAKE Bay profile describes a time-limited accumulation branch; the current Join bay is an isolated filesystem data state. Neither implies production promotion.

Key: `bay` · defining component: `make.join`

### Bay profile

The native MAKE B kind describing a time-limited accumulation branch and related period/store; not automatically every staged filesystem bay.

Key: `bay-profile` · defining component: `make.join`

### Bay staging

Creation of a separate authorized resulting state after revalidating exact proposal, source baseline and hashes.

Key: `bay-staging` · defining component: `make.join`

### Blocker

An identified prerequisite or unresolved condition preventing intended progress.

Key: `blocker` · defining component: `work`

### Bundle Request

The native BR request preserving original text and actor at an immutable external artifact.

Key: `bundle-request` · defining component: `make.preparation`

### Bundle review

A decision against exact preparation composition, independent of the selected questions' review decisions.

Key: `bundle-review` · defining component: `make.preparation`

### Business line

A commercial or organizational line served by work; shared work can feed several product lines.

Key: `business-line` · defining component: `assemble`

### Candidate record

Proposed information retaining source evidence and uncertainty until the relevant granular review.

Key: `candidate-record` · defining component: `make.review`

### Capability state

An explicit distinction among proposed, specified, implemented, checked and operational support.

Key: `capability-state` · defining component: `work`

### Catalogue

A lightweight discoverable description of available resources; inclusion does not imply acceptance or local possession.

Key: `catalogue` · defining component: `service-data`

### Checkpoint

A versioned consistent copy of selected state for inspection or restoration, without authority transfer.

Key: `checkpoint` · defining component: `service-data`

### Claim

An attributable assertion whose support, interpretation, confidence and review remain explicit.

Key: `claim` · defining component: `make.regional-news`

### Comment anchor

An exact record revision/hash and path or verified span to which commentary refers.

Key: `comment-anchor` · defining component: `abc`

### Configuration

External provider or machine settings, separate from installed code, credentials and native data.

Key: `configuration` · defining component: `autos`

### Consumer capability

An explicit declaration of supported artifact types, contract versions, actions and presentation behavior.

Key: `consumer-capability` · defining component: `assemble-extension`

### Contract

A described arrangement with participants, roles, scope, exchanges, acceptance, exceptions and evolution; adoption remains a separate decision.

Key: `contract` · defining component: `abc`

### Correction

A versioned response to changed or misleading information retaining original evidence, interpretation and release history.

Key: `correction` · defining component: `publish`

### Coverage

An explicit account of attempted and unattempted scope, with limitations; counts do not prove recall or completeness.

Key: `coverage` · defining component: `make.news-researcher`

### Decision register

Attributable adopted/proposed decisions with reasons, scope, versions and supersession context.

Key: `decision-register` · defining component: `work`

### Declaration

A stated design or desired contract, distinct from observed implementation.

Key: `declaration` · defining component: `assemble-specs`

### Derived assessment

A method-backed interpretation or metric retaining inputs, scope, units, uncertainty and relevant population/denominator.

Key: `derived-assessment` · defining component: `make.regional-news`

### Digest

A typed grouping of returned candidate material for native intake and review.

Key: `digest` · defining component: `make.review`

### Digest review

A native decision about a returned package, separate from the approval of individual facts and exact Join writes.

Key: `digest-review` · defining component: `make.review`

### Dispatch

A frozen assignment describing identity, scope and required return contract.

Key: `dispatch` · defining component: `make.dispatch`

### Domain adapter

A capability specializing common work contracts for a domain's inputs, methods, outputs and review rules.

Key: `domain-adapter` · defining component: `assemble`

### Domain output contract

The schema, lineage, validation and review requirements for a particular domain's result artifacts.

Key: `domain-output-contract` · defining component: `make.dispatch`

### Edition

A region-specific editorial collection whose draft, review and release states remain distinct.

Key: `edition` · defining component: `make.regional-news`

### Editorial state

An explicit judgment of an item's product/publication eligibility, separate from factual review and rendering.

Key: `editorial-state` · defining component: `publish`

### Effective specification

The generated result of applying a validated organization profile to its exact general baseline.

Key: `effective-specification` · defining component: `assemble-specs`

### Evidence

Preserved source material and attribution supporting claims; availability and confidence are recorded separately.

Key: `evidence` · defining component: `make.news-researcher`

### Execution checkpoint

A retained task/action state usable under its execution protocol; distinct from a whole-company data snapshot.

Key: `execution-checkpoint` · defining component: `make.news-researcher`

### Execution gate

A machine/tool permission checkpoint distinct from preparing or transporting an assignment.

Key: `execution-gate` · defining component: `mach`

### Execution journal

Durable records of task/action attempts, reservations, outcomes and checkpoints under the harness contract.

Key: `execution-journal` · defining component: `make.news-researcher`

### Execution occurrence

A compatible scope/period/part/attempt binding used to identify and replay prepared work.

Key: `execution-occurrence` · defining component: `make.dispatch`

### Execution report

The sealed accountable report of task outcomes, resource basis, defects, repairs, coverage and stopping reasons.

Key: `execution-report` · defining component: `make.news-researcher`

### Explore

The application intended to provide a unified view across aggregated databases of assets and entities relevant to different parties, with distinct internal-company and public views retaining native ownership, provenance and visibility rules.

Key: `explore` · defining component: `explore`

### Extension preflight

Validation of required registrations, producer/consumer compatibility, dependencies and input readiness before consequential execution.

Key: `extension-preflight` · defining component: `assemble-extension`

### Extension qualification

Bounded evidence that the declared extension works across its affected native and product interfaces.

Key: `extension-qualification` · defining component: `assemble-extension`

### Extension touchpoint

A named place where an extension inherits, extends or explicitly does not apply to the base system.

Key: `extension-touchpoint` · defining component: `assemble-extension`

### Field evidence

Support binding a proposed or reviewed field value to a source and locator.

Key: `field-evidence` · defining component: `make.regional-news`

### Finalization

Previewed binding of reviewed preparation, recipe, time plan and attempt into a frozen Dispatch.

Key: `finalization` · defining component: `make.preparation`

### General specification

The reusable Assemble architecture, including contracts, approvals, identities, lifecycle and extension rules.

Key: `general-specification` · defining component: `assemble-specs`

### Handoff

A durable description of scope, evidence, state and remaining decisions for the next operator.

Key: `handoff` · defining component: `work`

### Idempotent replay

Recognition of an already recorded identical request/effect, preserving its identity and refusing changed conflicting retries.

Key: `idempotent-replay` · defining component: `autos`

### Identity review

A decision relating candidate mentions or keys to native canonical identities, independent of scanner suggestions.

Key: `identity-review` · defining component: `make.review`

### Immutable working pack

A deliberately selected set of source/derived objects for a bounded task, with manifest and provenance.

Key: `immutable-working-pack` · defining component: `service-data`

### Information conflict

An explicit disagreement between sources, observations, identities or interpretations requiring retained provenance.

Key: `conflict` · defining component: `make.regional-news`

### Information source

An attributable origin or preserved source artifact supporting claims, with access and date roles retained.

Key: `source` · defining component: `make.regional-news`

### Inquiry lens

A declared perspective used to frame or classify inquiry without discarding separately retained aspects.

Key: `lens` · defining component: `make.regional-news`

### Installation receipt

Provenance describing an explicitly deployed code release and its source/artifact binding.

Key: `installation-receipt` · defining component: `autos`

### Installed release

A versioned deployed code package identified by an explicit source revision and receipt.

Key: `installed-release` · defining component: `autos`

### Integration baseline

The exact source state against which a proposal was computed and reviewed; changed baselines require renewed consideration.

Key: `baseline` · defining component: `make.join`

### Issues

The top-level service for priorities and delivery tracking, currently provided by Linear.

Key: `issues` · defining component: `issues`

### Join

The reviewed integration process from a bound request through exact proposed changes, approval and isolated staging; service, native Join record and production promotion have distinct meanings.

Key: `join` · defining component: `make.join`

### Join authorization

A native release artifact binding acceptance of an exact proposal to staged-bay-only permission.

Key: `join-authorization` · defining component: `make.join`

### Join proposal

Exact proposed typed changes, baseline and before/after hashes together with supporting lineage and deferred material.

Key: `join-proposal` · defining component: `make.join`

### Join request

The propose-only request derived from an accepted digest and bound to its native lineage.

Key: `join-request` · defining component: `make.join`

### Join review record

The native JN control/review record pointing to an exact proposed integration change-set.

Key: `join-record` · defining component: `make.join`

### Join service

The bounded MAKE integration implementation with explicit proposal and staging interfaces.

Key: `join-service` · defining component: `make.join`

### local-data

A local filesystem grouping for distinct native stores and working records; it is not itself a Git repository or one interchangeable database.

Key: `local-data` · defining component: `service-data`

### Machine run

An actual execution-gateway record with executor, approval and output/transcript lineage.

Key: `machine-run` · defining component: `mach`

### MAKE

The shared preparation and realization service at the center of the information factory.

Key: `make` · defining component: `make`

### MAKE profile

A native typed control record holding identity, fields, pointers, hashes and history rather than copied foreign implementation or business content.

Key: `profile` · defining component: `make`

### Mandate

A native scoped authorization recorded through the owning company service, subject to its actual actor and revision boundary.

Key: `mandate` · defining component: `abc`

### Microservice

A bounded capability within a top-level service. Packaging and deployment independence are recorded separately.

Key: `microservice` · defining component: `assemble`

### Native identity

An identity issued only by its authoritative native service; descriptive catalogue keys are not native IDs.

Key: `native-identity` · defining component: `abc`

### Native store

The authoritative service-managed persistence for records, histories and decisions.

Key: `native-store` · defining component: `make`

### Native writer

The sole authorized process or machine mutating a native store. Restoring a checkpoint does not grant this role.

Key: `native-writer` · defining component: `abc`

### News Researcher

The MAKE worker service for attributable news research and candidate returns.

Key: `news-researcher` · defining component: `make.news-researcher`

### Observation

A dated inspection of source, installation or command construction with provenance.

Key: `observation` · defining component: `assemble-specs`

### Operational lens

A declared interpretation or weighting of operational records, distinct from the original events.

Key: `operational-lens` · defining component: `workwarrior.stream`

### Operational scope

The explicit organization, instance and profile used to bind work/resource records.

Key: `operational-scope` · defining component: `workwarrior.operations`

### Operator Index

The private index of company structure and work, including ABC/MAKE read projections and related operational references. It can link substantive Records. Existing records export namespaces remain legacy implementation names.

Key: `operator-index` · defining component: `operator-index`

### Organization profile

A base-version-bound account of an organization's uses, products, provider choices, extensions and explicit deviations.

Key: `organization-profile` · defining component: `assemble-specs`

### Organizational unit

A structural or responsibility grouping, distinct from a business line or a technical service.

Key: `organizational-unit` · defining component: `assemble`

### Original capture

Preserved original submission text and attribution, kept separate from drafted interpretation.

Key: `original-capture` · defining component: `abc`

### Output family

A declared group of domain outputs required from work; its schema and acceptance semantics belong to the domain contract.

Key: `output-family` · defining component: `make`

### Preparation bundle

A bounded collection of intention, recipe, inputs and acceptance criteria used to prepare work.

Key: `preparation-bundle` · defining component: `make.preparation`

### Preparation readiness

Current acceptance of a composition and its selected question snapshots; it does not prove complete execution metadata or coverage.

Key: `readiness` · defining component: `make.preparation`

### Production promotion

A separate authorized action moving reviewed staged changes into the designated production state.

Key: `production-promotion` · defining component: `make.join`

### Projection

A derived read model whose native source retains mutation authority.

Key: `projection` · defining component: `service-data`

### Promise

The human-facing value or outcome offered to operators, customers or purchasers.

Key: `promise` · defining component: `assemble`

### Provenance

The source references, revisions and hashes allowing an artifact or observation to be traced.

Key: `provenance` · defining component: `autos`

### Provider

The implementation or external service fulfilling a named responsibility.

Key: `provider` · defining component: `assemble`

### Public projection

A selected, reviewed representation permitted for public disclosure without private source/control details.

Key: `public-projection` · defining component: `publish`

### Publication

An externally released edition or artifact following the applicable editorial and owner approvals.

Key: `publication` · defining component: `publish`

### Publication channel

A presentation/delivery form such as web, reader, print/PDF or email, with its own constraints.

Key: `channel` · defining component: `publish`

### Publication release

An explicitly authorized external version or distribution event; distinct from rendering an unpublished draft.

Key: `release` · defining component: `publish`

### Qualification

Recorded evidence that an explicit workflow or contract works in a stated environment.

Key: `qualification` · defining component: `assemble-specs`

### Question

A native registered intention for inquiry, retaining its own identity and revisions.

Key: `question` · defining component: `make`

### Question bank

The authoritative native collection of questions and exact-content review states reused by preparation.

Key: `question-bank` · defining component: `make.preparation`

### Question review

Acceptance, rework or rejection of exact question content, independent of bundle composition review.

Key: `question-review` · defining component: `make.preparation`

### Receipt

A retained acknowledgement or outcome bound to its source request/effect, without granting unrelated approvals.

Key: `receipt` · defining component: `workwarrior.operations`

### Reconstructed observation

A historical/imported account explicitly distinguished from live capture and without invented timers.

Key: `reconstructed-observation` · defining component: `workwarrior.telemetry`

### Reconstruction plan

A read-only ordered setup description; it neither executes installation nor enables native authority.

Key: `reconstruction-plan` · defining component: `assemble-specs`

### Record review

A granular decision about a candidate record that preserves evidence and attribution.

Key: `record-review` · defining component: `make.review`

### Records

Substantive sector, company, product, process, place, geography, news, source and evidence information across native owners. Records is distinct from the Operator Index.

Key: `records` · defining component: `records`

### Repos

The top-level service for source hosting and review, currently provided by GitHub.

Key: `repos` · defining component: `repos`

### Resource reservation

A declared budget allocation before bounded tool work, with actual usage and its measurement basis retained.

Key: `resource-reservation` · defining component: `make.news-researcher`

### Retirement

An explicit lifecycle change retaining history while preventing normal continued use under the owning service's rules.

Key: `retirement` · defining component: `make`

### Review workspace

An isolated staging area for candidate inputs, evidence and granular decisions before exact integration proposal.

Key: `review-workspace` · defining component: `make.review`

### Routing packet

Artifacts binding a frozen assignment to an executor/machine and its permitted local execution paths.

Key: `routing-packet` · defining component: `make.dispatch`

### Runbook

A maintained operating procedure with prerequisites, actions, expected outcomes and recovery boundaries.

Key: `runbook` · defining component: `work`

### Self-assembly

Reconstruct architecture and code setup from versioned specifications through reviewed provider tools.

Key: `self-assembly` · defining component: `assemble-specs`

### Service

A bounded responsibility with an identified provider, contracts and state/decision ownership.

Key: `service` · defining component: `assemble`

### Service Data

The logical data supplied or maintained by services. The private service-data repository holds selected checkpoints and exports, while large GIS objects can remain outside Git.

Key: `service-data` · defining component: `service-data`

### Source repository

The maintained Git source used for development, separate from installed code and native state.

Key: `source-repository` · defining component: `autos`

### Specification bundle

The same eight resources held by each component and collected upward into system bundles.

Key: `specification-bundle` · defining component: `assemble-specs`

### Specification deviation

An explicit replacement of a base declaration, retaining the previous value, rationale and decision basis.

Key: `specification-deviation` · defining component: `assemble-specs`

### Specification extension

An explicit addition absent from the base, retaining its reason and implementation state.

Key: `specification-extension` · defining component: `assemble-specs`

### Stream

Append-only actor activity records supporting reconciliation and derived operational views.

Key: `stream` · defining component: `workwarrior.stream`

### Subsystem

A contained component with a defined responsibility; the label does not imply independent deployment.

Key: `subsystem` · defining component: `assemble`

### Supersession

An explicit relationship that an element replaces another under stated conditions; the assertion alone need not establish the adopted organizational position.

Key: `supersession` · defining component: `abc`

### Supporting library

A versioned external catalogue of selectable reference, taxonomy, framing and rule blocks.

Key: `supporting-library` · defining component: `make.preparation`

### System name

A descriptive component label. Stable catalogue keys identify technical references without replacing native company identities.

Key: `system-name` · defining component: `assemble`

### Taxonomy

A versioned domain-owned classification vocabulary whose adoption and allowed values remain explicit.

Key: `taxonomy` · defining component: `make.regional-news`

### Technical agreement

An explicit interface or measurable technical obligation whose fulfillment can be observed.

Key: `technical-agreement` · defining component: `assemble`

### Technical agreement observation

Attributable evidence about an exact agreement revision/check, retaining met, partially met, unmet or not-observable status.

Key: `technical-observation` · defining component: `workwarrior.telemetry`

### Telemetry

Scoped observations of work or infrastructure behavior; event availability alone does not establish agreement fulfillment.

Key: `telemetry` · defining component: `workwarrior.telemetry`

### Time plan

Explicit reporting/retrieval bounds, time zone, cutoff and related date roles for a work occurrence.

Key: `time-plan` · defining component: `make.regional-news`

### Top-level service

A named major Assemble responsibility with its own boundary and provider; it can contain microservices.

Key: `top-level-service` · defining component: `assemble`

### Typed return

A worker result validated against its declared schema and Dispatch references; validity does not approve its facts.

Key: `typed-return` · defining component: `make.dispatch`

### Work package

The frozen task/context/output requirements assigned for execution under a named domain contract.

Key: `work-package` · defining component: `make.dispatch`

### Work recipe

Versioned authored preparation/development instructions binding intentions to bounded tasks, supports, outputs and resources.

Key: `work-recipe` · defining component: `make.dispatch`

### Work type

A classification of the work performed, independent of its downstream product or business line.

Key: `work-type` · defining component: `assemble`

## Native record and entry catalogues

12 native MAKE kind schemas are retained as reference implementation metadata. They preserve existing types and do not make all work news-shaped.

- `question` (Q): A precise question that advances the presence and obtainment of information, framed by one lens of regional industrial reality.
- `goal` (G): What a service has committed to, or an external party affirms, extends or adds.
- `service` (S): A product or service the company has committed to, internal or external.
- `unit` (U): A pillar, service, product, publication, pipeline or event the company runs.
- `repo` (R): A code base. Only a pointer lives here.
- `dataset` (D): A store of data. Only a pointer lives here; the data lives elsewhere.
- `bay` (B): A time-limited accumulation branch holding results until final checking and merger into a main store.
- `dispatch` (DP): Managed local pipeline control record; external data stays at its pointer.
- `digest` (DG): Managed local pipeline control record; external data stays at its pointer.
- `join` (JN): Managed local pipeline control record; external data stays at its pointer.
- `bundle_request` (BR): Preparation control record; original requests and revisioned composition content live at external artifact pointers.
- `preparation_bundle` (PB): Preparation control record; original requests and revisioned composition content live at external artifact pointers.

### Intentions and founding ideas

Capture starting points; specialized operations are not implied.

- `intent.express-a-founding-intention` — Express a founding intention (capture-supported)
- `intent.describe-a-problem-worth-addressing` — Describe a problem worth addressing (capture-supported)
- `intent.state-a-conviction-or-principle` — State a conviction or principle (capture-supported)
- `intent.explain-a-frustration-with-existing-practice` — Explain a frustration with existing practice (capture-supported)
- `intent.describe-a-desired-future` — Describe a desired future (capture-supported)
- `intent.record-an-original-invention-or-insight` — Record an original invention or insight (capture-supported)
- `intent.name-a-beneficiary-or-public-purpose` — Name a beneficiary or public purpose (capture-supported)
- `intent.define-what-the-company-should-avoid` — Define what the company should avoid (capture-supported)
- `intent.preserve-an-uncertain-or-contradictory-idea` — Preserve an uncertain or contradictory idea (capture-supported)
- `intent.paste-a-broad-founder-narrative` — Paste a broad founder narrative (capture-supported)

### Opportunities and possibilities

Capture starting points; specialized operations are not implied.

- `opportunity.identify-an-unmet-need` — Identify an unmet need (capture-supported)
- `opportunity.explore-a-change-in-a-market-or-region` — Explore a change in a market or region (capture-supported)
- `opportunity.consider-a-customer-request` — Consider a customer request (capture-supported)
- `opportunity.discover-uses-for-an-existing-capability` — Discover uses for an existing capability (capture-supported)
- `opportunity.explore-a-prospective-partnership` — Explore a prospective partnership (capture-supported)
- `opportunity.investigate-a-technical-possibility` — Investigate a technical possibility (capture-supported)
- `opportunity.consider-a-place-or-asset-opportunity` — Consider a place or asset opportunity (capture-supported)
- `opportunity.compare-alternative-opportunities` — Compare alternative opportunities (capture-supported)
- `opportunity.design-an-affordable-learning-experiment` — Design an affordable learning experiment (capture-supported)
- `opportunity.revisit-a-previously-deferred-possibility` — Revisit a previously deferred possibility (capture-supported)

### Business lines and offerings

Capture starting points; specialized operations are not implied.

- `offering.propose-a-business-line` — Propose a business line (capture-supported)
- `offering.describe-a-product` — Describe a product (capture-supported)
- `offering.describe-a-service-offering` — Describe a service offering (capture-supported)
- `offering.define-who-receives-value` — Define who receives value (capture-supported)
- `offering.develop-a-value-proposition` — Develop a value proposition (capture-supported)
- `offering.compare-possible-business-models` — Compare possible business models (capture-supported)
- `offering.specify-an-outward-promise` — Specify an outward promise (capture-supported)
- `offering.affirm-a-line-being-pursued` — Affirm a line being pursued (capture-supported)
- `offering.compose-several-offerings-into-a-portfolio` — Compose several offerings into a portfolio (capture-supported)
- `offering.pause-or-end-a-business-line` — Pause or end a business line (capture-supported)

### Customers beneficiaries and demand

Capture starting points; specialized operations are not implied.

- `audience.describe-a-prospective-audience` — Describe a prospective audience (capture-supported)
- `audience.record-a-customer-or-beneficiary-need` — Record a customer or beneficiary need (capture-supported)
- `audience.plan-a-demand-investigation` — Plan a demand investigation (capture-supported)
- `audience.capture-feedback-or-a-complaint` — Capture feedback or a complaint (capture-supported)
- `audience.describe-how-people-find-an-offering` — Describe how people find an offering (capture-supported)
- `audience.define-eligibility-or-access` — Define eligibility or access (capture-supported)
- `audience.explore-a-route-to-market` — Explore a route to market (capture-supported)
- `audience.set-expectations-for-an-offering` — Set expectations for an offering (capture-supported)
- `audience.assess-evidence-of-usefulness` — Assess evidence of usefulness (capture-supported)
- `audience.distinguish-a-buyer-a-user-and-a-beneficiary` — Distinguish a buyer a user and a beneficiary (capture-supported)

### Company architecture and shared capabilities

Capture starting points; specialized operations are not implied.

- `organization.sketch-the-whole-company` — Sketch the whole company (capture-supported)
- `organization.develop-a-proposed-system` — Develop a proposed system (capture-supported)
- `organization.identify-a-needed-service` — Identify a needed service (capture-supported)
- `organization.find-a-shared-capability` — Find a shared capability (capture-supported)
- `organization.group-related-contributions` — Group related contributions (capture-supported)
- `organization.map-dependencies-between-parts` — Map dependencies between parts (capture-supported)
- `organization.develop-a-complete-business-line-architecture` — Develop a complete business-line architecture (capture-supported)
- `organization.inspect-coverage-gaps` — Inspect coverage gaps (capture-supported)
- `organization.compare-alternative-organizational-arrangements` — Compare alternative organizational arrangements (capture-supported)
- `organization.elaborate-an-existing-part-in-detail` — Elaborate an existing part in detail (capture-supported)

### Governance authority and decisions

Capture starting points; specialized operations are not implied.

- `governance.describe-ownership-and-organizational-boundaries` — Describe ownership and organizational boundaries (capture-supported)
- `governance.define-who-may-decide` — Define who may decide (capture-supported)
- `governance.delegate-a-bounded-responsibility` — Delegate a bounded responsibility (capture-supported)
- `governance.state-a-company-wide-rule` — State a company-wide rule (capture-supported)
- `governance.define-an-exception-or-discretion` — Define an exception or discretion (capture-supported)
- `governance.record-a-decision-and-its-rationale` — Record a decision and its rationale (capture-supported)
- `governance.resolve-conflicting-requirements` — Resolve conflicting requirements (capture-supported)
- `governance.define-how-policy-changes` — Define how policy changes (capture-supported)
- `governance.define-representation-on-behalf-of-the-company` — Define representation on behalf of the company (capture-supported)
- `governance.inspect-current-authority-and-adoption` — Inspect current authority and adoption (capture-supported)

### People roles and capacity

Capture starting points; specialized operations are not implied.

- `people.introduce-a-person-or-organization` — Introduce a person or organization (capture-supported)
- `people.describe-a-needed-responsibility` — Describe a needed responsibility (capture-supported)
- `people.assign-a-proposed-role` — Assign a proposed role (capture-supported)
- `people.accept-or-decline-responsibility` — Accept or decline responsibility (capture-supported)
- `people.record-available-capacity` — Record available capacity (capture-supported)
- `people.define-collaboration-expectations` — Define collaboration expectations (capture-supported)
- `people.plan-onboarding-or-handover` — Plan onboarding or handover (capture-supported)
- `people.arrange-coverage-for-an-absence` — Arrange coverage for an absence (capture-supported)
- `people.resolve-overlapping-responsibilities` — Resolve overlapping responsibilities (capture-supported)
- `people.change-or-end-participation-in-a-role` — Change or end participation in a role (capture-supported)

### Members partners and collective participation

Capture starting points; specialized operations are not implied.

- `participation.explore-a-membership-arrangement` — Explore a membership arrangement (capture-supported)
- `participation.define-participation-benefits-and-duties` — Define participation benefits and duties (capture-supported)
- `participation.consider-a-sponsor-relationship` — Consider a sponsor relationship (capture-supported)
- `participation.consider-a-supplier-relationship` — Consider a supplier relationship (capture-supported)
- `participation.consider-a-partner-relationship` — Consider a partner relationship (capture-supported)
- `participation.describe-reciprocal-contributions` — Describe reciprocal contributions (capture-supported)
- `participation.define-participation-in-direction` — Define participation in direction (capture-supported)
- `participation.record-counterpart-acceptance` — Record counterpart acceptance (capture-supported)
- `participation.define-the-limits-of-an-external-representation` — Define the limits of an external representation (capture-supported)
- `participation.plan-departure-or-a-relationship-transition` — Plan departure or a relationship transition (capture-supported)

### Contracts commitments and relationships

Capture starting points; specialized operations are not implied.

- `contract.sketch-a-relationship-between-things` — Sketch a relationship between things (capture-supported)
- `contract.describe-a-flow-between-participants` — Describe a flow between participants (capture-supported)
- `contract.develop-informal-terms-into-a-structured-contract` — Develop informal terms into a structured contract (capture-supported)
- `contract.define-a-multi-party-arrangement` — Define a multi-party arrangement (capture-supported)
- `contract.reuse-a-contract-pattern` — Reuse a contract pattern (capture-supported)
- `contract.propose-scoped-adoption-of-terms` — Propose scoped adoption of terms (capture-supported)
- `contract.assess-fulfillment-of-a-commitment` — Assess fulfillment of a commitment (capture-supported)
- `contract.handle-an-exception-or-disputed-obligation` — Handle an exception or disputed obligation (capture-supported)
- `contract.revise-or-supersede-a-contract` — Revise or supersede a contract (capture-supported)
- `contract.retire-a-contract-and-settle-outstanding-duties` — Retire a contract and settle outstanding duties (capture-supported)

### Inputs outputs exchanges and interfaces

Capture starting points; specialized operations are not implied.

- `flow.describe-a-required-input` — Describe a required input (capture-supported)
- `flow.describe-a-promised-output` — Describe a promised output (capture-supported)
- `flow.connect-a-producer-and-a-consumer` — Connect a producer and a consumer (capture-supported)
- `flow.define-a-transformation-or-exchange` — Define a transformation or exchange (capture-supported)
- `flow.specify-an-interface-or-message` — Specify an interface or message (capture-supported)
- `flow.specify-units-vocabulary-and-scope` — Specify units vocabulary and scope (capture-supported)
- `flow.define-a-handoff-and-acknowledgment` — Define a handoff and acknowledgment (capture-supported)
- `flow.describe-ordering-or-parallel-dependencies` — Describe ordering or parallel dependencies (capture-supported)
- `flow.define-a-reciprocal-or-multi-party-exchange` — Define a reciprocal or multi-party exchange (capture-supported)
- `flow.resolve-an-incompatible-input-or-output` — Resolve an incompatible input or output (capture-supported)

### MAKE preparation production and delivery

Capture starting points; specialized operations are not implied.

- `make.capture-a-question-or-requirement` — Capture a question or requirement (capture-supported)
- `make.expand-a-concise-request` — Expand a concise request (capture-supported)
- `make.decompose-a-complicated-submission` — Decompose a complicated submission (capture-supported)
- `make.prepare-a-bundle-of-work-and-references` — Prepare a bundle of work and references (capture-supported)
- `make.plan-and-dispatch-work` — Plan and dispatch work (capture-supported)
- `make.acquire-or-create-a-contribution` — Acquire or create a contribution (capture-supported)
- `make.assess-and-qualify-a-return` — Assess and qualify a return (capture-supported)
- `make.integrate-accepted-contributions` — Integrate accepted contributions (capture-supported)
- `make.compose-a-staged-output` — Compose a staged output (capture-supported)
- `make.deliver-an-output-and-collect-feedback` — Deliver an output and collect feedback (capture-supported)

### WORK planning coordination and continuity

Capture starting points; specialized operations are not implied.

- `work.define-an-initiative` — Define an initiative (capture-supported)
- `work.create-or-revise-a-project` — Create or revise a project (capture-supported)
- `work.define-a-task-or-milestone` — Define a task or milestone (capture-supported)
- `work.set-priority-and-sequencing` — Set priority and sequencing (capture-supported)
- `work.record-a-blocker-or-dependency` — Record a blocker or dependency (capture-supported)
- `work.prepare-a-progress-update` — Prepare a progress update (capture-supported)
- `work.coordinate-a-review-or-decision` — Coordinate a review or decision (capture-supported)
- `work.record-and-version-an-artifact` — Record and version an artifact (capture-supported)
- `work.map-authority-across-connected-tools` — Map authority across connected tools (capture-supported)
- `work.reconcile-changed-or-conflicting-tool-records` — Reconcile changed or conflicting tool records (capture-supported)

### Knowledge research data and documents

Capture starting points; specialized operations are not implied.

- `information.log-an-inquiry` — Log an inquiry (capture-supported)
- `information.describe-a-source-or-reference` — Describe a source or reference (capture-supported)
- `information.define-an-evidence-collection-method` — Define an evidence collection method (capture-supported)
- `information.develop-a-question-taxonomy` — Develop a question taxonomy (capture-supported)
- `information.propose-a-data-field-or-schema` — Propose a data field or schema (capture-supported)
- `information.assess-a-claim-or-conflicting-evidence` — Assess a claim or conflicting evidence (capture-supported)
- `information.match-an-entity-or-integrate-records` — Match an entity or integrate records (capture-supported)
- `information.derive-an-assessment-or-metric` — Derive an assessment or metric (capture-supported)
- `information.define-provenance-freshness-and-reuse` — Define provenance freshness and reuse (capture-supported)
- `information.compose-or-revise-a-document` — Compose or revise a document (capture-supported)

### Software and code-based production

Capture starting points; specialized operations are not implied.

- `software.express-a-software-need` — Express a software need (capture-supported)
- `software.develop-requirements-and-acceptance-examples` — Develop requirements and acceptance examples (capture-supported)
- `software.propose-a-software-architecture` — Propose a software architecture (capture-supported)
- `software.define-a-code-contribution` — Define a code contribution (capture-supported)
- `software.prepare-a-development-assignment` — Prepare a development assignment (capture-supported)
- `software.build-and-test-a-change` — Build and test a change (capture-supported)
- `software.review-or-integrate-code` — Review or integrate code (capture-supported)
- `software.prepare-a-migration` — Prepare a migration (capture-supported)
- `software.release-or-deploy-a-version` — Release or deploy a version (capture-supported)
- `software.investigate-a-defect-or-product-observation` — Investigate a defect or product observation (capture-supported)

### Physical products and manufacturing

Capture starting points; specialized operations are not implied.

- `physical.describe-a-physical-product` — Describe a physical product (capture-supported)
- `physical.develop-a-product-specification` — Develop a product specification (capture-supported)
- `physical.identify-components-or-materials` — Identify components or materials (capture-supported)
- `physical.develop-a-process-plan` — Develop a process plan (capture-supported)
- `physical.develop-operator-instructions` — Develop operator instructions (capture-supported)
- `physical.prepare-machine-code-or-a-machine-program` — Prepare machine code or a machine program (capture-supported)
- `physical.plan-a-production-or-assembly-operation` — Plan a production or assembly operation (capture-supported)
- `physical.specify-inspection-and-acceptance` — Specify inspection and acceptance (capture-supported)
- `physical.arrange-an-external-production-contribution` — Arrange an external production contribution (capture-supported)
- `physical.trace-a-unit-lot-or-production-result` — Trace a unit lot or production result (capture-supported)

### Tools providers machines and automation

Capture starting points; specialized operations are not implied.

- `technology.identify-a-tool-or-provider-need` — Identify a tool or provider need (capture-supported)
- `technology.connect-a-provider-through-a-declared-adapter` — Connect a provider through a declared adapter (capture-supported)
- `technology.describe-a-human-executed-contribution` — Describe a human-executed contribution (capture-supported)
- `technology.describe-an-agent-executed-contribution` — Describe an agent-executed contribution (capture-supported)
- `technology.describe-a-machine-executed-contribution` — Describe a machine-executed contribution (capture-supported)
- `technology.specify-an-execution-environment` — Specify an execution environment (capture-supported)
- `technology.define-access-and-credential-boundaries` — Define access and credential boundaries (capture-supported)
- `technology.declare-adapter-capabilities-and-limitations` — Declare adapter capabilities and limitations (capture-supported)
- `technology.handle-an-unavailable-or-replaced-provider` — Handle an unavailable or replaced provider (capture-supported)
- `technology.inspect-an-invocation-and-its-receipt` — Inspect an invocation and its receipt (capture-supported)

### Resources budgets and economic arrangements

Capture starting points; specialized operations are not implied.

- `resources.identify-an-available-resource` — Identify an available resource (capture-supported)
- `resources.estimate-a-resource-requirement` — Estimate a resource requirement (capture-supported)
- `resources.allocate-money-or-operating-time` — Allocate money or operating time (capture-supported)
- `resources.set-an-experiment-or-execution-budget` — Set an experiment or execution budget (capture-supported)
- `resources.describe-an-operating-cost` — Describe an operating cost (capture-supported)
- `resources.explore-a-funding-or-revenue-arrangement` — Explore a funding or revenue arrangement (capture-supported)
- `resources.define-expenditure-authority` — Define expenditure authority (capture-supported)
- `resources.reserve-or-reconcile-capacity` — Reserve or reconcile capacity (capture-supported)
- `resources.assess-contribution-relative-to-operating-cost` — Assess contribution relative to operating cost (capture-supported)
- `resources.handle-a-resource-shortage-or-overcommitment` — Handle a resource shortage or overcommitment (capture-supported)

### Quality acceptance risk and obligations

Capture starting points; specialized operations are not implied.

- `quality.define-a-quality-expectation` — Define a quality expectation (capture-supported)
- `quality.define-mechanical-acceptance-checks` — Define mechanical acceptance checks (capture-supported)
- `quality.define-a-human-judgment-or-review` — Define a human judgment or review (capture-supported)
- `quality.record-uncertainty-or-an-assumption` — Record uncertainty or an assumption (capture-supported)
- `quality.identify-a-risk-or-constraint` — Identify a risk or constraint (capture-supported)
- `quality.describe-an-applicable-obligation` — Describe an applicable obligation (capture-supported)
- `quality.develop-a-representative-evaluation-case` — Develop a representative evaluation case (capture-supported)
- `quality.evaluate-a-proposed-method-against-a-baseline` — Evaluate a proposed method against a baseline (capture-supported)
- `quality.handle-a-failed-or-disputed-result` — Handle a failed or disputed result (capture-supported)
- `quality.plan-corrective-action-and-reassessment` — Plan corrective action and reassessment (capture-supported)

### Recurring operations and continuity

Capture starting points; specialized operations are not implied.

- `operations.describe-a-recurring-responsibility` — Describe a recurring responsibility (capture-supported)
- `operations.define-cadence-and-time-windows` — Define cadence and time windows (capture-supported)
- `operations.define-occurrence-and-attempt-boundaries` — Define occurrence and attempt boundaries (capture-supported)
- `operations.plan-maintenance-or-operational-care` — Plan maintenance or operational care (capture-supported)
- `operations.respond-to-an-incident` — Respond to an incident (capture-supported)
- `operations.define-interruption-and-recovery-behavior` — Define interruption and recovery behavior (capture-supported)
- `operations.plan-backup-and-restoration` — Plan backup and restoration (capture-supported)
- `operations.define-retention-and-disposal` — Define retention and disposal (capture-supported)
- `operations.prepare-continuity-and-succession` — Prepare continuity and succession (capture-supported)
- `operations.inspect-due-work-and-outstanding-obligations` — Inspect due work and outstanding obligations (capture-supported)

### Places assets equipment and access

Capture starting points; specialized operations are not implied.

- `places.describe-a-location-or-facility` — Describe a location or facility (capture-supported)
- `places.describe-equipment-or-a-shared-asset` — Describe equipment or a shared asset (capture-supported)
- `places.explore-a-hosted-or-partnered-location` — Explore a hosted or partnered location (capture-supported)
- `places.define-access-or-booking` — Define access or booking (capture-supported)
- `places.define-storage-or-custody` — Define storage or custody (capture-supported)
- `places.arrange-maintenance-responsibility` — Arrange maintenance responsibility (capture-supported)
- `places.arrange-an-asset-contribution-to-a-product` — Arrange an asset contribution to a product (capture-supported)
- `places.record-asset-availability-and-limitations` — Record asset availability and limitations (capture-supported)
- `places.arrange-transfer-or-return` — Arrange transfer or return (capture-supported)
- `places.end-access-or-retire-an-asset` — End access or retire an asset (capture-supported)

### Learning skills courses and methods

Capture starting points; specialized operations are not implied.

- `learning.identify-a-learning-or-training-need` — Identify a learning or training need (capture-supported)
- `learning.describe-an-existing-skill` — Describe an existing skill (capture-supported)
- `learning.develop-a-course-or-curriculum` — Develop a course or curriculum (capture-supported)
- `learning.develop-a-reusable-operating-method` — Develop a reusable operating method (capture-supported)
- `learning.arrange-an-instructor-or-host-contribution` — Arrange an instructor or host contribution (capture-supported)
- `learning.define-learning-materials-and-exercises` — Define learning materials and exercises (capture-supported)
- `learning.define-qualifications-or-assessment` — Define qualifications or assessment (capture-supported)
- `learning.plan-a-training-occurrence` — Plan a training occurrence (capture-supported)
- `learning.assess-outcomes-and-improve-a-method` — Assess outcomes and improve a method (capture-supported)
- `learning.package-a-capability-for-another-team` — Package a capability for another team (capture-supported)

### Communication publication and engagement

Capture starting points; specialized operations are not implied.

- `communication.define-a-communication-purpose` — Define a communication purpose (capture-supported)
- `communication.develop-an-editorial-or-disclosure-rule` — Develop an editorial or disclosure rule (capture-supported)
- `communication.compose-a-publication-or-edition` — Compose a publication or edition (capture-supported)
- `communication.prepare-web-delivery` — Prepare web delivery (capture-supported)
- `communication.prepare-email-delivery` — Prepare email delivery (capture-supported)
- `communication.prepare-a-product-or-company-announcement` — Prepare a product or company announcement (capture-supported)
- `communication.develop-a-contribution-or-engagement-channel` — Develop a contribution or engagement channel (capture-supported)
- `communication.handle-a-correction-or-retraction` — Handle a correction or retraction (capture-supported)
- `communication.record-delivery-and-audience-response` — Record delivery and audience response (capture-supported)
- `communication.turn-feedback-into-new-inquiry-or-work` — Turn feedback into new inquiry or work (capture-supported)

### Observations metrics and organizational learning

Capture starting points; specialized operations are not implied.

- `evidence.record-what-happened` — Record what happened (capture-supported)
- `evidence.record-an-execution-or-delivery-result` — Record an execution or delivery result (capture-supported)
- `evidence.record-a-fulfillment-assessment` — Record a fulfillment assessment (capture-supported)
- `evidence.define-a-metric-and-denominator` — Define a metric and denominator (capture-supported)
- `evidence.compare-outcomes-across-occurrences` — Compare outcomes across occurrences (capture-supported)
- `evidence.investigate-a-recurring-gap` — Investigate a recurring gap (capture-supported)
- `evidence.identify-a-duplicated-or-ineffective-role` — Identify a duplicated or ineffective role (capture-supported)
- `evidence.discover-a-reusable-successful-practice` — Discover a reusable successful practice (capture-supported)
- `evidence.propose-a-change-from-evidence` — Propose a change from evidence (capture-supported)
- `evidence.review-the-usefulness-of-an-operating-arrangement` — Review the usefulness of an operating arrangement (capture-supported)

### Versioning change migration and history

Capture starting points; specialized operations are not implied.

- `change.inspect-the-current-arrangement` — Inspect the current arrangement (capture-supported)
- `change.compare-exact-revisions` — Compare exact revisions (capture-supported)
- `change.branch-an-alternative-design` — Branch an alternative design (capture-supported)
- `change.assess-affected-relationships` — Assess affected relationships (capture-supported)
- `change.change-terms-without-changing-identity` — Change terms without changing identity (capture-supported)
- `change.split-or-combine-capabilities` — Split or combine capabilities (capture-supported)
- `change.adopt-a-reviewed-arrangement` — Adopt a reviewed arrangement (capture-supported)
- `change.activate-an-adopted-arrangement` — Activate an adopted arrangement (capture-supported)
- `change.migrate-ongoing-work` — Migrate ongoing work (capture-supported)
- `change.reconstruct-history-or-retire-an-arrangement` — Reconstruct history or retire an arrangement (capture-supported)

### Existing company material and imports

Capture starting points; specialized operations are not implied.

- `existing.import-an-existing-company-description` — Import an existing company description (capture-supported)
- `existing.import-documents-or-reference-files` — Import documents or reference files (capture-supported)
- `existing.import-project-or-task-records` — Import project or task records (capture-supported)
- `existing.import-a-repository-or-version-reference` — Import a repository or version reference (capture-supported)
- `existing.describe-an-existing-workflow` — Describe an existing workflow (capture-supported)
- `existing.describe-an-existing-external-agreement` — Describe an existing external agreement (capture-supported)
- `existing.map-conflicting-existing-records` — Map conflicting existing records (capture-supported)
- `existing.validate-an-inferred-organizational-architecture` — Validate an inferred organizational architecture (capture-supported)
- `existing.choose-authority-for-a-record-or-field` — Choose authority for a record or field (capture-supported)
- `existing.plan-migration-from-a-previous-tool` — Plan migration from a previous tool (capture-supported)

### Specific details and open entry

Capture starting points; specialized operations are not implied.

- `detail.start-with-a-phrase-or-term` — Start with a phrase or term (capture-supported)
- `detail.start-with-a-single-field` — Start with a single field (capture-supported)
- `detail.start-with-a-screen-or-interface-detail` — Start with a screen or interface detail (capture-supported)
- `detail.start-with-a-handoff-that-feels-wrong` — Start with a handoff that feels wrong (capture-supported)
- `detail.start-with-one-rule-or-exception` — Start with one rule or exception (capture-supported)
- `detail.start-with-one-component-or-instruction` — Start with one component or instruction (capture-supported)
- `detail.start-with-a-statistic-that-needs-explanation` — Start with a statistic that needs explanation (capture-supported)
- `detail.start-with-a-disagreement` — Start with a disagreement (capture-supported)
- `detail.start-with-an-observation-whose-scope-is-unclear` — Start with an observation whose scope is unclear (capture-supported)
- `detail.enter-something-not-covered-by-the-catalog` — Enter something not covered by the catalog (capture-supported)

## Responsibility coverage

This accounts for the original responsibility model at architectural level. Mapping does not claim each responsibility is operational or exhaustively specified.

| Responsibility | Architectural chapters |
| --- | --- |
| Product purpose and scope | purpose, composition, identity, contracts, records |
| Prospective capabilities | purpose, composition, identity, contracts, records |
| Capability inventory | purpose, composition, identity, contracts, records |
| Architecture overview | purpose, composition, identity, contracts, records |
| Component/service register | purpose, composition, identity, contracts, records |
| Microservices dependency matrix | purpose, composition, identity, contracts, records |
| Capability-to-service matrix | purpose, composition, identity, contracts, records |
| Contract specifications | purpose, composition, identity, contracts, records |
| Decision register | purpose, composition, identity, contracts, records |
| Taxonomies and terminology | purpose, composition, identity, contracts, records |
| Prototype roadmap | coordination, authority |
| Project milestones | coordination, authority |
| Feature breakdown | coordination, authority |
| Backlog | coordination, authority |
| Priorities | coordination, authority |
| Assignments | coordination, authority |
| Delivery dates | coordination, authority |
| Cycles and iterations | coordination, authority |
| Work status | coordination, authority |
| Readiness | coordination, authority |
| Blockers | coordination, authority |
| Acceptance criteria | coordination, authority |
| Source code | coordination, evolution |
| Branches and pull requests | coordination, evolution |
| Code review | coordination, evolution |
| Automated tests | coordination, evolution |
| Contract verification | coordination, evolution |
| Research harness evaluation | coordination, evolution |
| Implementation evidence | coordination, evolution |
| Defects and regressions | coordination, evolution |
| Compatibility and migration | coordination, evolution |
| Documentation quality | coordination, evolution |
| Agent implementation guidance | coordination, evolution |
| Question-development methods | preparation, dispatch, execution, integration, operations, machines |
| Preparation and Dispatch methods | preparation, dispatch, execution, integration, operations, machines |
| Digest and Join methods | preparation, dispatch, execution, integration, operations, machines |
| Actual research records | preparation, dispatch, execution, integration, operations, machines |
| Operational schedules | preparation, dispatch, execution, integration, operations, machines |
| Provider and machine integration | preparation, dispatch, execution, integration, operations, machines |
| Runbooks | preparation, dispatch, execution, integration, operations, machines |
| Monitoring and performance | preparation, dispatch, execution, integration, operations, machines |
| Backup and recovery | preparation, dispatch, execution, integration, operations, machines |
| Access and permissions | preparation, dispatch, execution, integration, operations, machines |
| Operational incidents | preparation, dispatch, execution, integration, operations, machines |
| Public feature requests | publishing, coordination |
| Public design discussion | publishing, coordination |
| Contributor onboarding | publishing, coordination |
| Public progress updates | publishing, coordination |
| Software releases | publishing, coordination |
| Public documentation site | publishing, coordination |
| Published regional outputs | publishing, coordination |
| Historical checkpoints | publishing, coordination |
| Field ownership | machines, identity, authority, evolution |
| Publication eligibility | machines, identity, authority, evolution |
| Cross-system identity | machines, identity, authority, evolution |
| Document mirroring | machines, identity, authority, evolution |
| Outbound synchronization | machines, identity, authority, evolution |
| Inbound synchronization | machines, identity, authority, evolution |
| Conflict resolution | machines, identity, authority, evolution |
| Synchronization failures | machines, identity, authority, evolution |
| Audit trail | machines, identity, authority, evolution |
| Agent starting context | machines, identity, authority, evolution |
| Agent completion routine | machines, identity, authority, evolution |
| Token efficiency | machines, identity, authority, evolution |
| Routine maintenance | machines, identity, authority, evolution |
| App/token administration | machines, identity, authority, evolution |
