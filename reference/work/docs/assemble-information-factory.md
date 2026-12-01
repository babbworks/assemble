> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Assemble: the information factory and retirement of na-research

Current implementation, installation and routing: [regional-news handover](regional-news-handover.md). This supersedes the dated reorganization proposals below.

Worker/Join source has been assigned and callers migrated; each now has an independent installation. Domain source stays owned by regional services rather than being copied into MAKE. MAKE owns routing/control and native review IDs.

Status: proposed architecture and migration sequence, 7 November 2026. [LEGACY-388](https://example.invalid/private-tracker). Naming and scope below reflect the owner's direction; file and authority migrations remain proposals. No validators, data stores, scheduled jobs or installed tools change in this increment.

## Direction

**Service-alignment clarification:** the owner is concerned with na-research’s legacy organization. [Service boundaries](service-boundaries.md) now refine this proposal: MAKE coordinates production, workers perform domain work, and Join/target-store ownership is explicit. Source groups below do not imply one monolithic MAKE process. The first read-only MAKE service interface is implemented in MAKE PR 2.


**Assemble** is the name for the whole system. **Autos** remains the setup/integration tool. There is no additional Assembly CLI or repository. MAKE's existing `assembly` executable is to be replaced; the replacement name is not selected. Keep that command functional until its callers, packaging and documentation migrate together. Do not rename persisted IDs, schema names, Python packages or GitHub organization names merely to change a product label.

MAKE should become a general information-production system. Regional news is its first working production line, not its universal data model. Company research, internal assessments, HeavyMap and GIS work should use its preparation, execution, evidence, review and integration services. Specialist applications continue to own their algorithms and records.

ABC owns company intentions/contracts and requests. WORK owns coordination policy. Autos owns installation manifests and setup. Workwarrior owns operational attempts and observations. Mach owns machine execution. MAKE owns production workflows and their typed integration decisions. HeavyMap/geospatial processors own domain transformations and parcel contracts. Publish owns edition/presentation builders. No new universal database or parallel task authority is proposed.

## What the current repository actually contains

The audited research processor is 202cec6, now included by published main 1f1ec44. It contains 72 non-test Python modules under research/news, 69 tracked test files, a packet schema and controlled vocabulary, three geography support files, three Review Desk web files, 17 intel files, operational sheet sets, sector research and historical evidence. See the complete file disposition in [research-file-map.json](research-file-map.json), and [the proposed ownership map](assemble-architecture.proposed.json).

There are at least twelve non-test modules with repository-relative parent lookups. na.py assumes a repository root, reads sheets and warehouse paths below it and performs Git actions for weekly branches. ops_sheets.py locates settings relative to its own code. The research-side assembly_bridge.py spans frozen records, candidates, CSV/SQLite bays and exports. Publish currently invokes research's CLI to verify native exports. These are explicit service reorganization seams; moving a directory and renaming na.py would leave the coupling intact.

The existing LEGACY-368 implementation already supports typed product/process/capability/training evidence and regional assessments in isolated reviewed stores. Extend and reorganize that work deliberately. Do not start a rival schema or describe its isolated-bay support as an approved production schema migration.

## Proposed destinations

| Existing responsibility | Destination | Treatment |
|---|---|---|
| Question treatment, inquiries, time/budget plans, Dispatch support and outcome contracts | MAKE production modules | Reuse generic parts; keep regional defaults out of the kernel. Preserve native interfaces while reorganizing. |
| Harness journal, reservations, checkpoints, repair/closure, evidence provenance | MAKE execution/evidence modules | Separate runtime data roots from installed code; keep actual executor identity and clock/usage basis. |
| Arrival, digest review, packet decisions, entity resolution and Join proposals | MAKE integration modules | Generic orchestration plus typed record adapters. Preserve distinct digest, record and exact Join approvals. |
| Regional source discovery, geography, scan purpose, topics, prompts and news packet shape | MAKE regional adapter/profile | A domain module in MAKE, with its schemas and tests; not another standalone research repository. |
| Sector and targeted methods | MAKE domain workflows | Transfer reusable method/specification material. Actual research content remains data, including original submissions. |
| Review Desk backend and data contract | MAKE review service | UI consolidation is separate; MAKE-site work is happening elsewhere and is untouched here. |
| Editorial projection, newsletter/Reader/email/print rendering | Publish | Define and consume reviewed MAKE exports. Preserve research provenance in MAKE. |
| Task/attempt telemetry and resource reconciliation | WW provider adapter used by MAKE | WW remains the native operations store. Mach event feeds/executor bridge stay separate unfinished work. |
| Machine capabilities, executable bindings and installed schedules | Mach/machine-flows | Keep tier/export rules. MAKE owns desired company routines; a machine scheduler owns their execution records. No clock changes in this task. |
| Controlled vocabulary, data schemas, geography definitions, review policy and source selection rules | Owning MAKE domain code/profile | Versioned definitions belong in source; owner choices/overrides belong in external configuration. Partition mixed ops sheets by purpose. |
| Accepted intel, candidate packets, decisions, source evidence, run records and native IDs | External stores and private company-data checkpoints | Data is not copied into MAKE's code tree. Keep canonical source ownership explicit before any relocation. |
| Historical reports and superseded prototypes | Indexed archive/data snapshot | Preserve provenance and unique work. Retire duplicates only after confirming replacements and inbound references. |

An initial source layout can keep the current assembly package, add focused production/evidence/integration modules and a regional domain directory. Internal package naming can wait for the CLI migration. HeavyMap's spatial algorithms do not all move into MAKE: MAKE binds their inputs/outputs, invokes an installed processor and retains the resulting review/lineage.

## A common production path, with different kinds of work

1. Capture the request and its original material, provenance and intended use.
2. Prepare an explicit, versioned work package with input artifacts, scope, time, budget and expected output contract.
3. Execute through a declared processor; retain actual run identity, outcomes, failures, artifacts and operational observations.
4. Inspect outputs against the relevant technical and semantic contract.
5. Review and Join an exact typed change proposal into its declared authoritative destination.
6. Materialize readable views, dataset releases, tiles or publication drafts from that accepted state.

A news job searches sources, records claims and proposes entity/event changes. A GIS job may retrieve an authoritative layer, inspect its licence/CRS/extent/units/identity scheme, transform it and propose a new dataset version or parcel relationship. It should not need a fake article, news event or editorial digest to count as company work. A failed download, missing geometry or stale input stays visible.

A useful owner analogy is a data PR: the Join proposal is the requested change and the bay is its inspectable result. Review/authorization, staging and production promotion remain separate. Git merges do not approve facts.

Join is the controlled integration stage, not an all-purpose CSV concatenation command. A proposal names the adapter, target version/hash, proposed additions/changes, supporting evidence, compatibility and review policy. News adapters retain their current decisions; GIS adapters will need their own approved contracts for stable parcel IDs, schema/geometry/CRS, temporal coverage and licences. Some outputs are reproducible products rather than new facts: building tiles is not itself approval of the underlying data. Existing human approvals are not generalized away by this proposal.

## What local-data means

local-data is a storage location, not one dataset, authority or synchronization mechanism. It currently mixes:

| Current root family | What it contains / authority |
|---|---|
| assembly | Native MAKE questions, preparation, profiles, issued identities and decisions; the legacy folder name is not a new system name. |
| abc123 | ABC's native company database and connection settings. |
| abc-operations and round-three-operations | WW scoped operational database, research resource profile, telemetry and reports. |
| regional-desks | Several run generations, evidence, review files, the approved isolated Join bay and unpublished editions. Some are historical/demo material; classify before cleanup. |
| heavymap-registry, dossier, hamilton-city, npca, lio, grca, hca, overlays | GIS inputs, registry/dossier artifacts and related domain work. These do not become MAKE-owned facts merely because MAKE coordinates a run. |
| tiles | Derived presentation assets; retain input lineage, build parameters and versions before considering regeneration/deletion. |
| tools and scripts | Installed utilities and local helper code mixed into data storage; utilities should be installed conventionally, unique scripts need an appropriate source home. |
| test-runs, migrations and old demos | Classify synthetic/unique/historical artifacts and references; remove only proved duplicates or regenerable artifacts after retirement. |

Keep four roles explicit: **source definitions**, **external native state**, **immutable evidence/dataset versions**, and **derived views/products**. A small storage registry can name logical roots and owners while leaving today's physical paths stable. Prefer this over a bulk rename of local-data that would break sealed references without simplifying authority.

Today research's DATA-AUTHORITY.md still makes intel/*.csv the canonical synthesized warehouse. company-data holds snapshots; an isolated reviewed SQLite bay is not automatically the production master. Before externalizing that warehouse, declare the continuing writer and destination, compare exact content/IDs and route all consumers through the same resolver. Do not create two writable copies.

## Staged retirement

1. **Map and record:** source/file inventory, naming decisions, current versus target owners, data-root classification and GitHub reading hub. This increment.
2. **Separate roots:** introduce explicit code/config/data/artifact roots and remove hidden repository-relative state assumptions. Preserve old read locations through a resolver or compatibility shim, without rewriting sealed artifacts.
3. **Reorganize generic workflow code:** move treatment/planning/harness/review/Join orchestration into MAKE with focused equivalence checks. Keep regional behavior and current IDs unchanged.
4. **Move the regional module:** migrate source selection, packet vocabulary, geography and regional policy into a MAKE domain profile; transfer only reusable sector/targeted methodology into code.
5. **Complete consumer handoffs:** Publish verifies MAKE exports through its new interface; ABC, WW observers, Autos manifests, command wrappers, prompts, cloud setup and schedules stop depending on research code paths. Select and migrate MAKE's command name coherently. Existing hash-bound telemetry runs keep their original enrollment.
6. **Classify data and retire:** preserve accepted records, original evidence and unique research separately from source; archive obsolete site/prototype/generated files after reference/reachability checks. Vineland/leads movement remains explicitly protected by LEGACY-210. Archive na-research read-only only after there is no active source dependency; delete redundant local clones after their unique work is accounted for.

A source-only service reorganization need not move any live data. That is the fastest safe first implementation. Avoid a long period with two independently evolving copies of the same module: each service reorganization identifies its new owner and a temporary compatibility adapter, followed by removal of the duplicate implementation.

## Decisions still needed before execution

- Replacement for MAKE's assembly executable; GNU make remains available.
- The exact warehouse writer/destination and typed GIS integration contracts before moving production data.
- Dataset/artifact storage and retention for bulk GIS data; GitHub holds schemas, manifests, readable snapshots and provenance, not an unexamined upload of all binary layers.
- A private source home for ten GIS helper scripts absent from the audited HeavyMap checkout. The owner chose to record this gap and decide later. Do not push them into public HeavyMap.

The owner-approved direction is to consolidate most research tooling into MAKE and support all company information production. The detailed module/data movements above remain reviewable proposals. Installation, operational success, derived views and GitHub snapshots do not confer company acceptance, fact approval, Join approval or publication permission.
