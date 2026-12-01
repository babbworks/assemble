> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Assemble service boundaries and legacy research reorganization

Current implementation, installation and routing: [regional-news handover](regional-news-handover.md). This supersedes the dated reorganization proposals below.

Worker/Join source has been assigned and callers migrated; each now has an independent installation. Domain source stays owned by regional services rather than being copied into MAKE. MAKE owns routing/control and native review IDs.

Owner clarification, 7 November 2026 · LEGACY-388. The goal is to bring Assemble into line with a microservices philosophy and retire na-research's legacy organization. Progress means an owned capability with a declared interface, state owner and deployment lifecycle. Repository folders organize source; they do not establish those properties by themselves.

## Recommended boundaries

| Capability | Owns | Current implementation / next boundary |
|---|---|---|
| ABC company service | Company intentions, original submissions, contracts, native requests and company decisions | Existing ABC application and explicit provider adapters. Keep its issuer/store. |
| MAKE production coordination | Questions, prepared work, frozen Dispatches, workflow/control state and references to outcomes | Existing MAKE core. New make-service/v1 exposes read-only discovery, profile reads and verified Dispatch inspection. |
| Research worker | Domain execution journal, evidence and returned artifacts for an assigned work package | Installed news-researcher/v1 command; harness implementation now services/news_researcher/harness.py. External artifact/runtime configuration; remaining domain adapters are compatibility dependencies. |
| Join integration | Exact change proposals, review/authorization records and isolated bay lineage | MAKE retains control/review records; installed join-service/v1 now owns proposal/stage/inspect commands and services/join/integration.py. Both commands currently share the research release. Target stores retain their own writers; approval is distinct from staging and production promotion. |
| Geospatial/domain processors | Spatial algorithms, stable parcel/dataset semantics and domain artifacts | Existing HeavyMap/GIS tools. MAKE supplies the production contract and receives results. Ten private helper source homes remain deferred. |
| Operations Service (WORK contract; current source in Workwarrior) | Assignments, attempts, heartbeats, returns, usage and operational event/lens records | Standalone `operations-service` command and external scoped store; no Workwarrior profile required. WORK owns the contract/lifecycle. Source relocation awaits a history-preserving single-source transfer path. Neither an executor nor factual reviewer. |
| Workwarrior resource adapter | Optional TaskWarrior task views, TimeWarrior intervals and JRNL checkpoints | Separate from Operations attempts and store; MAKE invokes it only through its optional Workwarrior sync path. |
| Mach execution | Machine capabilities, routing, execution permission and actual tool-run records | Installed Mach. The final MAKE/WW executor bridge and automatic observation feed remain unfinished. |
| Publish products | Verified input projections, edition builds and presentation artifacts | Installed publish command; consumes reviewed outputs through the installed worker provider. Sending/deployment remain separate explicit actions. |

Autos installs/configures these components from reviewed source declarations. WORK supplies coordination policy and discovery. company-data supplies immutable checkpoints and readable views. The operator website supplies projections and supported interactions. Those roles do not require independent business-data services merely to fit a diagram.

## Apply the philosophy simply

Use versioned JSON contracts and installed argument-vector commands for the first local deployment. A component can start as a short-lived process while we establish its interface and native-state ownership. HTTP, worker queues, distributed leases and independently deployed Join are later capabilities, not claims made by this change. Add each when an actual remote/execution/recovery requirement justifies it.

Each native store has one declared writer. Consumers use its supported API or an explicitly declared, dated read-only snapshot; they do not become writers by reading a shared database file. Keep interface/schema versions and producer/consumer compatibility explicit. Retain issuer IDs, input/target hashes, actual run identity, clock and measured/reported/estimated usage basis. Retry by retained request identity; never repeat a committed business effect just because a response was lost.

Domain schemas and accepted records remain with their owners. News packets, GIS layers and company-model objects need different contracts. A common work envelope can bind them without making articles/events the universal data model. Join is a data-PR workflow: the proposal describes exact typed changes, a bay previews the resulting state, and review/staging/promotion are separate events. A successful source-code PR or worker run grants none of those native decisions.

This direction follows the primary architecture guidance to organize services around business capabilities and domain-data ownership, and to avoid overly chatty or consistency-breaking splits: [Microsoft architecture guidance](https://learn.microsoft.com/en-us/azure/architecture/microservices/) and [data sovereignty](https://learn.microsoft.com/en-us/dotnet/architecture/microservices/architect-microservice-container-applications/data-sovereignty-per-microservice). These principles guide the boundary; they do not require its Azure infrastructure or technology stack.

## First implemented increment

[MAKE PR 2](https://example.invalid/source/make/pull/2) adds make-service/v1 and explicit --root / MAKE_DATA_ROOT configuration. It exposes capabilities, record.list, record.get and dispatch.inspect through the current assembly command. Service data reads require configured external state; repository-example fallback is refused. Native validation, IDs and review meanings remain unchanged. No mutation router, daemon, queue or HTTP listener is added.

The API is a small usable contract for an operator-site adapter. Existing MAKE-site Python imports remain legacy coupling until the website work migrates them; this task does not change that website. ABC's existing MAKE connection remains compatible. MAKE's command rename is still undecided, and its internal package/schema names need not change with the executable.

Thirteen new service tests plus thirty existing CLI/draft/Dispatch-inspection tests passed with synthetic stores. Independently installed code is pinned to the explicit feature commit; source main remains unchanged and the draft PR is not merged. This is a local development deployment, not a production-wide microservices certification.

## Retire the legacy research organization in bounded increments

1. Record each capability's current code, configuration, state, artifacts and callers. The existing 619-file map supplies the starting inventory; its proposed repository owners are source groupings, not deployment claims.
2. Put the worker behind frozen input/result contracts, with external configuration and artifact/run roots. Preserve a temporary na.py compatibility entrypoint and old read references while callers migrate.
3. Reorganize question/work planning into MAKE coordination; research execution into the worker; review/materialization into Join's boundary; editorial rendering into Publish. Rehome regional taxonomies/methods with their owning worker/adapter. Keep authority and tests with each implementation as it moves.
4. Update Autos installation declarations, Publish verification calls, ABC/WW adapters, cloud entrypoints and schedules deliberately. Hash-bound historical runs retain their original enrollment; new configurations apply to new runs.
5. Retire duplicate implementations and archive na-research read-only only after active callers use the new services. Original evidence, protected research, accepted records and unique GIS artifacts remain accounted for. No bulk relocation of local-data is required to establish the service boundaries.

The next implementation should be the explicit news-researcher contract/root boundary. Separately, define Join's exact request/result/ownership contract before splitting its deployment or changing production-store integration. Keep existing operator approvals throughout.

## Implemented continuation

The owner authorized proceeding with a simple first implementation and deferred
Muse returns/PR review. Research Worker and Join now have separate implementation
folders and installed versioned JSON command interfaces. Legacy imports delegate
to those same modules; they are not duplicate implementations. New output/run
mutations use an external configured artifact root. Native frozen inputs,
returned-report seals, typed proposals, exact reviews and isolated-bay checks
retain their existing meanings.

These are distinct process interfaces in a shared installed research bundle.
Some research/news planning, schema and store-adapter dependencies remain there;
this is an honest transition, not a claim that every legacy module is independent
or that the na-research repository can already be deleted. Accepted data, original
evidence, protected targeted research and historical config-bound runs were not
moved. Production promotion and distributed execution ownership remain separate.

Publish has its own installed command and provider interface. Autos supplies a
small reviewed code-owned exact-archive deployment recipe. Source editing and
branch switching do not update these installations. Machine endpoint now also
runs installed code and installed Mach, while source Git status is explicit.

The source-only cloud profile and executable bounded setup check are in
environments (`source reference: ../environments/README.md`). Actual cloud creation/publication and
a real return/integration round trip remain unqualified from this local session.
