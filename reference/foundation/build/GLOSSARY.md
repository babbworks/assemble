> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Assemble glossary

Component-owned definitions; conceptual names do not rename live implementation contracts.

## Assemble

The whole company work system spanning services, tools, people, information and products.

Owner: `assemble` · key: `assemble` · owner-adopted-vocabulary

## Top-level service

A named major Assemble responsibility with its own boundary and provider; it can contain microservices.

Owner: `assemble` · key: `top-level-service` · working-definition

## Microservice

A bounded capability within a top-level service. Packaging and deployment independence are recorded separately.

Owner: `assemble` · key: `microservice` · working-definition

## Subsystem

A contained component with a defined responsibility; the label does not imply independent deployment.

Owner: `assemble` · key: `subsystem` · working-definition

## Provider

The implementation or external service fulfilling a named responsibility.

Owner: `assemble` · key: `provider` · working-definition

## Technical agreement

An explicit interface or measurable technical obligation whose fulfillment can be observed.

Owner: `assemble` · key: `technical-agreement` · owner-adopted-vocabulary

## Promise

The human-facing value or outcome offered to operators, customers or purchasers.

Owner: `assemble` · key: `promise` · owner-adopted-vocabulary

## Business line

A commercial or organizational line served by work; shared work can feed several product lines.

Owner: `assemble` · key: `business-line` · working-definition

## System name

A descriptive component label. Stable catalogue keys identify technical references without replacing native company identities.

Owner: `assemble` · key: `system-name` · working-definition

## Service

A bounded responsibility with an identified provider, contracts and state/decision ownership.

Owner: `assemble` · key: `service` · source-derived-working-definition

## Organizational unit

A structural or responsibility grouping, distinct from a business line or a technical service.

Owner: `assemble` · key: `organizational-unit` · source-derived-working-definition

## Work type

A classification of the work performed, independent of its downstream product or business line.

Owner: `assemble` · key: `work-type` · source-derived-working-definition

## Authority boundary

The scope of an actor or provider's permitted consequential decisions and writes.

Owner: `assemble` · key: `authority-boundary` · source-derived-working-definition

## Approval

An attributable decision against a stated scope and exact inputs; it does not automatically approve subsequent effects.

Owner: `assemble` · key: `approval` · source-derived-working-definition

## Domain adapter

A capability specializing common work contracts for a domain's inputs, methods, outputs and review rules.

Owner: `assemble` · key: `domain-adapter` · source-derived-working-definition

## Self-assembly

Reconstruct architecture and code setup from versioned specifications through reviewed provider tools.

Owner: `assemble-specs` · key: `self-assembly` · working-definition

## Specification bundle

The same eight resources held by each component and collected upward into system bundles.

Owner: `assemble-specs` · key: `specification-bundle` · working-definition

## Declaration

A stated design or desired contract, distinct from observed implementation.

Owner: `assemble-specs` · key: `declaration` · working-definition

## Observation

A dated inspection of source, installation or command construction with provenance.

Owner: `assemble-specs` · key: `observation` · working-definition

## Qualification

Recorded evidence that an explicit workflow or contract works in a stated environment.

Owner: `assemble-specs` · key: `qualification` · working-definition

## Reconstruction plan

A read-only ordered setup description; it neither executes installation nor enables native authority.

Owner: `assemble-specs` · key: `reconstruction-plan` · working-definition

## General specification

The reusable Assemble architecture, including contracts, approvals, identities, lifecycle and extension rules.

Owner: `assemble-specs` · key: `general-specification` · source-derived-working-definition

## Organization profile

A base-version-bound account of an organization's uses, products, provider choices, extensions and explicit deviations.

Owner: `assemble-specs` · key: `organization-profile` · source-derived-working-definition

## Effective specification

The generated result of applying a validated organization profile to its exact general baseline.

Owner: `assemble-specs` · key: `effective-specification` · source-derived-working-definition

## Specification deviation

An explicit replacement of a base declaration, retaining the previous value, rationale and decision basis.

Owner: `assemble-specs` · key: `specification-deviation` · source-derived-working-definition

## Specification extension

An explicit addition absent from the base, retaining its reason and implementation state.

Owner: `assemble-specs` · key: `specification-extension` · source-derived-working-definition

## Native identity

An identity issued only by its authoritative native service; descriptive catalogue keys are not native IDs.

Owner: `abc` · key: `native-identity` · working-definition

## Native writer

The sole authorized process or machine mutating a native store. Restoring a checkpoint does not grant this role.

Owner: `abc` · key: `native-writer` · working-definition

## Original capture

Preserved original submission text and attribution, kept separate from drafted interpretation.

Owner: `abc` · key: `original-capture` · source-derived-working-definition

## Contract

A described arrangement with participants, roles, scope, exchanges, acceptance, exceptions and evolution; adoption remains a separate decision.

Owner: `abc` · key: `contract` · source-derived-working-definition

## Mandate

A native scoped authorization recorded through the owning company service, subject to its actual actor and revision boundary.

Owner: `abc` · key: `mandate` · source-derived-working-definition

## Comment anchor

An exact record revision/hash and path or verified span to which commentary refers.

Owner: `abc` · key: `comment-anchor` · source-derived-working-definition

## Supersession

An explicit relationship that an element replaces another under stated conditions; the assertion alone need not establish the adopted organizational position.

Owner: `abc` · key: `supersession` · source-derived-working-definition

## MAKE

The shared preparation and realization service at the center of the information factory.

Owner: `make` · key: `make` · working-definition

## Question

A native registered intention for inquiry, retaining its own identity and revisions.

Owner: `make` · key: `question` · working-definition

## Native store

The authoritative service-managed persistence for records, histories and decisions.

Owner: `make` · key: `native-store` · working-definition

## MAKE profile

A native typed control record holding identity, fields, pointers, hashes and history rather than copied foreign implementation or business content.

Owner: `make` · key: `profile` · source-derived-working-definition

## Retirement

An explicit lifecycle change retaining history while preventing normal continued use under the owning service's rules.

Owner: `make` · key: `retirement` · source-derived-working-definition

## Output family

A declared group of domain outputs required from work; its schema and acceptance semantics belong to the domain contract.

Owner: `make` · key: `output-family` · source-derived-working-definition

## Preparation bundle

A bounded collection of intention, recipe, inputs and acceptance criteria used to prepare work.

Owner: `make.preparation` · key: `preparation-bundle` · working-definition

## Bundle Request

The native BR request preserving original text and actor at an immutable external artifact.

Owner: `make.preparation` · key: `bundle-request` · source-derived-working-definition

## Question bank

The authoritative native collection of questions and exact-content review states reused by preparation.

Owner: `make.preparation` · key: `question-bank` · source-derived-working-definition

## Question review

Acceptance, rework or rejection of exact question content, independent of bundle composition review.

Owner: `make.preparation` · key: `question-review` · source-derived-working-definition

## Bundle review

A decision against exact preparation composition, independent of the selected questions' review decisions.

Owner: `make.preparation` · key: `bundle-review` · source-derived-working-definition

## Supporting library

A versioned external catalogue of selectable reference, taxonomy, framing and rule blocks.

Owner: `make.preparation` · key: `supporting-library` · source-derived-working-definition

## Preparation readiness

Current acceptance of a composition and its selected question snapshots; it does not prove complete execution metadata or coverage.

Owner: `make.preparation` · key: `readiness` · source-derived-working-definition

## Finalization

Previewed binding of reviewed preparation, recipe, time plan and attempt into a frozen Dispatch.

Owner: `make.preparation` · key: `finalization` · source-derived-working-definition

## Dispatch

A frozen assignment describing identity, scope and required return contract.

Owner: `make.dispatch` · key: `dispatch` · working-definition

## Typed return

A worker result validated against its declared schema and Dispatch references; validity does not approve its facts.

Owner: `make.dispatch` · key: `typed-return` · working-definition

## Work recipe

Versioned authored preparation/development instructions binding intentions to bounded tasks, supports, outputs and resources.

Owner: `make.dispatch` · key: `work-recipe` · source-derived-working-definition

## Work package

The frozen task/context/output requirements assigned for execution under a named domain contract.

Owner: `make.dispatch` · key: `work-package` · source-derived-working-definition

## Execution occurrence

A compatible scope/period/part/attempt binding used to identify and replay prepared work.

Owner: `make.dispatch` · key: `execution-occurrence` · source-derived-working-definition

## Attempt

An explicit execution/preparation retry distinction; changed bound inputs require the owning protocol's attempt rules.

Owner: `make.dispatch` · key: `attempt` · source-derived-working-definition

## Routing packet

Artifacts binding a frozen assignment to an executor/machine and its permitted local execution paths.

Owner: `make.dispatch` · key: `routing-packet` · source-derived-working-definition

## Domain output contract

The schema, lineage, validation and review requirements for a particular domain's result artifacts.

Owner: `make.dispatch` · key: `domain-output-contract` · source-derived-working-definition

## News Researcher

The MAKE worker service for attributable news research and candidate returns.

Owner: `make.news-researcher` · key: `news-researcher` · working-definition

## Evidence

Preserved source material and attribution supporting claims; availability and confidence are recorded separately.

Owner: `make.news-researcher` · key: `evidence` · working-definition

## Arrival

A sealed worker-return package bound to native Dispatch identity, inputs, report and artifact hashes.

Owner: `make.news-researcher` · key: `arrival` · source-derived-working-definition

## Execution journal

Durable records of task/action attempts, reservations, outcomes and checkpoints under the harness contract.

Owner: `make.news-researcher` · key: `execution-journal` · source-derived-working-definition

## Execution report

The sealed accountable report of task outcomes, resource basis, defects, repairs, coverage and stopping reasons.

Owner: `make.news-researcher` · key: `execution-report` · source-derived-working-definition

## Coverage

An explicit account of attempted and unattempted scope, with limitations; counts do not prove recall or completeness.

Owner: `make.news-researcher` · key: `coverage` · source-derived-working-definition

## Execution checkpoint

A retained task/action state usable under its execution protocol; distinct from a whole-company data snapshot.

Owner: `make.news-researcher` · key: `execution-checkpoint` · source-derived-working-definition

## Resource reservation

A declared budget allocation before bounded tool work, with actual usage and its measurement basis retained.

Owner: `make.news-researcher` · key: `resource-reservation` · source-derived-working-definition

## Join

The reviewed integration process from a bound request through exact proposed changes, approval and isolated staging; service, native Join record and production promotion have distinct meanings.

Owner: `make.join` · key: `join` · working-definition

## Bay

A bounded accumulation or staged integration workspace. The general MAKE Bay profile describes a time-limited accumulation branch; the current Join bay is an isolated filesystem data state. Neither implies production promotion.

Owner: `make.join` · key: `bay` · working-definition

## Join service

The bounded MAKE integration implementation with explicit proposal and staging interfaces.

Owner: `make.join` · key: `join-service` · source-derived-working-definition

## Join review record

The native JN control/review record pointing to an exact proposed integration change-set.

Owner: `make.join` · key: `join-record` · source-derived-working-definition

## Join request

The propose-only request derived from an accepted digest and bound to its native lineage.

Owner: `make.join` · key: `join-request` · source-derived-working-definition

## Join proposal

Exact proposed typed changes, baseline and before/after hashes together with supporting lineage and deferred material.

Owner: `make.join` · key: `join-proposal` · source-derived-working-definition

## Join authorization

A native release artifact binding acceptance of an exact proposal to staged-bay-only permission.

Owner: `make.join` · key: `join-authorization` · source-derived-working-definition

## Bay profile

The native MAKE B kind describing a time-limited accumulation branch and related period/store; not automatically every staged filesystem bay.

Owner: `make.join` · key: `bay-profile` · source-derived-working-definition

## Bay staging

Creation of a separate authorized resulting state after revalidating exact proposal, source baseline and hashes.

Owner: `make.join` · key: `bay-staging` · source-derived-working-definition

## Production promotion

A separate authorized action moving reviewed staged changes into the designated production state.

Owner: `make.join` · key: `production-promotion` · source-derived-working-definition

## Integration baseline

The exact source state against which a proposal was computed and reviewed; changed baselines require renewed consideration.

Owner: `make.join` · key: `baseline` · source-derived-working-definition

## Digest

A typed grouping of returned candidate material for native intake and review.

Owner: `make.review` · key: `digest` · working-definition

## Record review

A granular decision about a candidate record that preserves evidence and attribution.

Owner: `make.review` · key: `record-review` · working-definition

## Digest review

A native decision about a returned package, separate from the approval of individual facts and exact Join writes.

Owner: `make.review` · key: `digest-review` · source-derived-working-definition

## Candidate record

Proposed information retaining source evidence and uncertainty until the relevant granular review.

Owner: `make.review` · key: `candidate-record` · source-derived-working-definition

## Identity review

A decision relating candidate mentions or keys to native canonical identities, independent of scanner suggestions.

Owner: `make.review` · key: `identity-review` · source-derived-working-definition

## Review workspace

An isolated staging area for candidate inputs, evidence and granular decisions before exact integration proposal.

Owner: `make.review` · key: `review-workspace` · source-derived-working-definition

## Edition

A region-specific editorial collection whose draft, review and release states remain distinct.

Owner: `make.regional-news` · key: `edition` · working-definition

## Information source

An attributable origin or preserved source artifact supporting claims, with access and date roles retained.

Owner: `make.regional-news` · key: `source` · source-derived-working-definition

## Claim

An attributable assertion whose support, interpretation, confidence and review remain explicit.

Owner: `make.regional-news` · key: `claim` · source-derived-working-definition

## Field evidence

Support binding a proposed or reviewed field value to a source and locator.

Owner: `make.regional-news` · key: `field-evidence` · source-derived-working-definition

## Derived assessment

A method-backed interpretation or metric retaining inputs, scope, units, uncertainty and relevant population/denominator.

Owner: `make.regional-news` · key: `derived-assessment` · source-derived-working-definition

## Information conflict

An explicit disagreement between sources, observations, identities or interpretations requiring retained provenance.

Owner: `make.regional-news` · key: `conflict` · source-derived-working-definition

## Taxonomy

A versioned domain-owned classification vocabulary whose adoption and allowed values remain explicit.

Owner: `make.regional-news` · key: `taxonomy` · source-derived-working-definition

## Inquiry lens

A declared perspective used to frame or classify inquiry without discarding separately retained aspects.

Owner: `make.regional-news` · key: `lens` · source-derived-working-definition

## Time plan

Explicit reporting/retrieval bounds, time zone, cutoff and related date roles for a work occurrence.

Owner: `make.regional-news` · key: `time-plan` · source-derived-working-definition

## Handoff

A durable description of scope, evidence, state and remaining decisions for the next operator.

Owner: `work` · key: `handoff` · working-definition

## Acceptance criteria

Stated conditions for accepting work or a proposed change, under the relevant decision owner.

Owner: `work` · key: `acceptance-criteria` · source-derived-working-definition

## Blocker

An identified prerequisite or unresolved condition preventing intended progress.

Owner: `work` · key: `blocker` · source-derived-working-definition

## Decision register

Attributable adopted/proposed decisions with reasons, scope, versions and supersession context.

Owner: `work` · key: `decision-register` · source-derived-working-definition

## Runbook

A maintained operating procedure with prerequisites, actions, expected outcomes and recovery boundaries.

Owner: `work` · key: `runbook` · source-derived-working-definition

## Capability state

An explicit distinction among proposed, specified, implemented, checked and operational support.

Owner: `work` · key: `capability-state` · source-derived-working-definition

## Source repository

The maintained Git source used for development, separate from installed code and native state.

Owner: `autos` · key: `source-repository` · working-definition

## Installed release

A versioned deployed code package identified by an explicit source revision and receipt.

Owner: `autos` · key: `installed-release` · working-definition

## Provenance

The source references, revisions and hashes allowing an artifact or observation to be traced.

Owner: `autos` · key: `provenance` · working-definition

## Installation receipt

Provenance describing an explicitly deployed code release and its source/artifact binding.

Owner: `autos` · key: `installation-receipt` · source-derived-working-definition

## Idempotent replay

Recognition of an already recorded identical request/effect, preserving its identity and refusing changed conflicting retries.

Owner: `autos` · key: `idempotent-replay` · source-derived-working-definition

## Configuration

External provider or machine settings, separate from installed code, credentials and native data.

Owner: `autos` · key: `configuration` · source-derived-working-definition

## Operator Index

The private index of company structure and work, including ABC/MAKE read projections and related operational references. It can link substantive Records. Existing records export namespaces remain legacy implementation names.

Owner: `operator-index` · key: `operator-index` · owner-adopted-vocabulary

## Machine run

An actual execution-gateway record with executor, approval and output/transcript lineage.

Owner: `mach` · key: `machine-run` · source-derived-working-definition

## Execution gate

A machine/tool permission checkpoint distinct from preparing or transporting an assignment.

Owner: `mach` · key: `execution-gate` · source-derived-working-definition

## Operational scope

The explicit organization, instance and profile used to bind work/resource records.

Owner: `workwarrior.operations` · key: `operational-scope` · source-derived-working-definition

## Receipt

A retained acknowledgement or outcome bound to its source request/effect, without granting unrelated approvals.

Owner: `workwarrior.operations` · key: `receipt` · source-derived-working-definition

## Stream

Append-only actor activity records supporting reconciliation and derived operational views.

Owner: `workwarrior.stream` · key: `stream` · source-derived-working-definition

## Operational lens

A declared interpretation or weighting of operational records, distinct from the original events.

Owner: `workwarrior.stream` · key: `operational-lens` · source-derived-working-definition

## Telemetry

Scoped observations of work or infrastructure behavior; event availability alone does not establish agreement fulfillment.

Owner: `workwarrior.telemetry` · key: `telemetry` · working-definition

## Technical agreement observation

Attributable evidence about an exact agreement revision/check, retaining met, partially met, unmet or not-observable status.

Owner: `workwarrior.telemetry` · key: `technical-observation` · source-derived-working-definition

## Reconstructed observation

A historical/imported account explicitly distinguished from live capture and without invented timers.

Owner: `workwarrior.telemetry` · key: `reconstructed-observation` · source-derived-working-definition

## Publication

An externally released edition or artifact following the applicable editorial and owner approvals.

Owner: `publish` · key: `publication` · working-definition

## Editorial state

An explicit judgment of an item's product/publication eligibility, separate from factual review and rendering.

Owner: `publish` · key: `editorial-state` · source-derived-working-definition

## Public projection

A selected, reviewed representation permitted for public disclosure without private source/control details.

Owner: `publish` · key: `public-projection` · source-derived-working-definition

## Publication channel

A presentation/delivery form such as web, reader, print/PDF or email, with its own constraints.

Owner: `publish` · key: `channel` · source-derived-working-definition

## Publication release

An explicitly authorized external version or distribution event; distinct from rendering an unpublished draft.

Owner: `publish` · key: `release` · source-derived-working-definition

## Correction

A versioned response to changed or misleading information retaining original evidence, interpretation and release history.

Owner: `publish` · key: `correction` · source-derived-working-definition

## local-data

A local filesystem grouping for distinct native stores and working records; it is not itself a Git repository or one interchangeable database.

Owner: `service-data` · key: `local-data` · working-definition

## Service Data

The logical data supplied or maintained by services. The private service-data repository holds selected checkpoints and exports, while large GIS objects can remain outside Git.

Owner: `service-data` · key: `service-data` · working-definition

## Checkpoint

A versioned consistent copy of selected state for inspection or restoration, without authority transfer.

Owner: `service-data` · key: `checkpoint` · working-definition

## Projection

A derived read model whose native source retains mutation authority.

Owner: `service-data` · key: `projection` · working-definition

## Artifact

An identifiable file or structured output retained under a declared content, ownership and lineage contract.

Owner: `service-data` · key: `artifact` · source-derived-working-definition

## Immutable working pack

A deliberately selected set of source/derived objects for a bounded task, with manifest and provenance.

Owner: `service-data` · key: `immutable-working-pack` · source-derived-working-definition

## Catalogue

A lightweight discoverable description of available resources; inclusion does not imply acceptance or local possession.

Owner: `service-data` · key: `catalogue` · source-derived-working-definition

## Issues

The top-level service for priorities and delivery tracking, currently provided by Linear.

Owner: `issues` · key: `issues` · owner-adopted-vocabulary

## Repos

The top-level service for source hosting and review, currently provided by GitHub.

Owner: `repos` · key: `repos` · owner-adopted-vocabulary

## Records

Substantive sector, company, product, process, place, geography, news, source and evidence information across native owners. Records is distinct from the Operator Index.

Owner: `records` · key: `records` · owner-adopted-vocabulary

## Explore

The application intended to provide a unified view across aggregated databases of assets and entities relevant to different parties, with distinct internal-company and public views retaining native ownership, provenance and visibility rules.

Owner: `explore` · key: `explore` · owner-adopted-vocabulary

## Inbox

The shared working and handoff layer transported by Syncthing; native live databases and Git worktrees are excluded.

Owner: `syncthing` · key: `inbox` · working-definition

## Assemble Extension

A versioned domain/capability addition declaring all affected lifecycle, interface, view, storage and reconstruction touchpoints.

Owner: `assemble-extension` · key: `assemble-extension` · proposed-v1-definition

## Extension touchpoint

A named place where an extension inherits, extends or explicitly does not apply to the base system.

Owner: `assemble-extension` · key: `extension-touchpoint` · proposed-v1-definition

## Consumer capability

An explicit declaration of supported artifact types, contract versions, actions and presentation behavior.

Owner: `assemble-extension` · key: `consumer-capability` · proposed-v1-definition

## Extension preflight

Validation of required registrations, producer/consumer compatibility, dependencies and input readiness before consequential execution.

Owner: `assemble-extension` · key: `extension-preflight` · proposed-v1-definition

## Extension qualification

Bounded evidence that the declared extension works across its affected native and product interfaces.

Owner: `assemble-extension` · key: `extension-qualification` · proposed-v1-definition

## Spatial work package

A proposed frozen GIS assignment with source/software baselines, typed outputs, constraints and validation requirements.

Owner: `spatial-work` · key: `spatial-work-package` · proposed-v1-definition

## Spatial artifact manifest

A proposed content/provenance inventory for dataset, layer, validation and preview outputs.

Owner: `spatial-work` · key: `spatial-artifact-manifest` · proposed-v1-definition

## Spatial validation report

A proposed attributable account of domain checks and their pass/fail/unknown/not-applicable results.

Owner: `spatial-work` · key: `spatial-validation-report` · proposed-v1-definition

## Spatial change proposal

A proposed exact, baseline-bound request to integrate reviewed spatial artifacts or deltas.

Owner: `spatial-work` · key: `spatial-change-proposal` · proposed-v1-definition

## Software change reference

A source revision or PR reference with checks and compatibility implications, retaining separate software review and deployment state.

Owner: `spatial-work` · key: `software-change-reference` · proposed-v1-definition
