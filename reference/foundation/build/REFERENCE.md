> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Assemble component reference

Generated upward from component-owned bundles. See collection-lock.json for exact provider commits.

## Assemble

The company work system: intentions and evidence enter MAKE, then feed distinct products and business lines.

`assemble` · system · parent: none · declared

Commands: No separately audited CLI.

## Assemble Specs

Maintain service-owned descriptions and aggregate them into a reproducible architecture, glossary and setup blueprint.

`assemble-specs` · specification-product · parent: assemble · declared

Commands: `python3 tools/spec.py`

## ABC

Model company entities, arrangements and decisions; preserve originals and native company identities.

`abc` · top-level-service · parent: assemble · observed-source

Commands: `abc`

## MAKE

Prepare and realize company work through typed native production workflows.

`make` · top-level-service · parent: assemble · observed-source

Commands: `assembly`

Open gaps: The assembly executable replacement name remains undecided; no rename is performed here.

## Preparation Bundles

Turn intentions and reusable recipes into bounded preparation bundles.

`make.preparation` · microservice · parent: make · observed-source

Commands: `assembly preparation`

## Dispatch

Freeze scope and identity for assigned work and validate typed returns.

`make.dispatch` · microservice · parent: make · observed-source

Commands: `assembly pipeline`

## News Researcher

Run news research harnesses and produce attributable, typed candidate returns.

`make.news-researcher` · microservice · parent: make · observed-source

Commands: `news-researcher`

## Join

Propose and stage reviewed information integration against exact native authorizations.

`make.join` · microservice · parent: make · observed-source

Commands: `join-service`

Open gaps: The installed join-service CLI exposes propose and stage. Edition commands belong to regional-news/MAKE; older descriptions need correction.

## Digest and record review

Review digest arrivals and individual candidate records before exact Join decisions.

`make.review` · microservice · parent: make · observed-source

Commands: `assembly pipeline`

## Regional News

Apply the common factory to regional desks, news scans and reviewed edition exports.

`make.regional-news` · domain-adapter · parent: make · observed-source

Commands: `regional-news`, `assembly route`

## Sector Research

Retain reusable sector research maintenance code; original evidence stays external.

`make.sector-research` · domain-adapter · parent: make · observed-source

Commands: No separately audited CLI.

## WORK

Coordinate people, providers, repository checkpoints, priorities and handovers.

`work` · top-level-service · parent: assemble · observed-source

Commands: No separately audited CLI.

## Autos

Install exact reviewed code releases and orchestrate declared export and transfer operations.

`autos` · top-level-service · parent: assemble · observed-source

Commands: `autos`

## Operator Index

Index company structure and work for Operator; link substantive Records without replacing them.

`operator-index` · read-projection · parent: autos · observed-source

Commands: `autos exchange`

Open gaps: Conceptual name adopted; records filesystem namespaces, schemas and native service references require a separately coordinated migration.

## Mach

Manage machine configuration and explicit execution through the machine-flows conventions.

`mach` · top-level-service · parent: assemble · observed-source

Commands: `mach`

## Workwarrior

Provide scoped profiles, work tracking, streams and execution records.

`workwarrior` · top-level-service · parent: assemble · observed-source

Commands: `ww`

## Operations

Provide scoped work requests, receipts, events and source observations for ABC/MAKE.

`workwarrior.operations` · microservice · parent: workwarrior · observed-source

Commands: `ww-operations`

## Stream

Capture append-only actor events and derive views and journal integrations.

`workwarrior.stream` · subsystem · parent: workwarrior · observed-source

Commands: `ww stream`

## Operations telemetry

Describe scoped source observations and execution status; remote live feeds remain unqualified.

`workwarrior.telemetry` · subsystem · parent: workwarrior · observed-source

Commands: `ww-operations events`, `ww-operations lens`

Open gaps: A complete live remote observation feed has not been qualified.

## Publish

Prepare and render reviewed Desk exports as website, PDF and email drafts.

`publish` · top-level-service · parent: assemble · observed-source

Commands: `publish`

## Service Data

Version consistent private checkpoints and selected exports; native stores remain authoritative.

`service-data` · data-packaging · parent: assemble · observed-source

Commands: No separately audited CLI.

## HeavyMap / Industrial Atlas

Build industrial intelligence around parcel identity, geographic context and qualified claims.

`heavymap` · product-system · parent: assemble · observed-source

Commands: No separately audited CLI.

Open gaps: Bulk storage folders do not prove dataset migration; Mac receives catalogue/previews/selected packs rather than the full library. Ten local helper scripts still have a recorded source-home gap.

## Parcel identity

Construct the parcel identity spine through explicit GIS inputs.

`heavymap.ids` · subsystem · parent: heavymap · observed-source

Commands: `python3 -m heavymap.ids`

## Context overlays

Generate geographic context overlays with source and jurisdiction limits.

`heavymap.overlays` · subsystem · parent: heavymap · observed-source

Commands: `python3 -m heavymap.overlays`

## Parcel dossiers

Assemble parcel context dossiers from explicit datasets and registries.

`heavymap.dossier` · subsystem · parent: heavymap · observed-source

Commands: `python3 -m heavymap.dossier`

## Atlas prepublication

Prepare prepublication outputs subject to jurisdiction and publication gates.

`heavymap.prepublish` · subsystem · parent: heavymap · observed-source

Commands: `python3 -m heavymap.prepublish`

## Issues

Track priorities and delivery issues; Linear is the current external provider.

`issues` · top-level-service · parent: assemble · catalogued-boundary

Commands: No separately audited CLI.

Open gaps: Provider-local bundle placement pending; this named folder is an interim specification home.

## Repos

Host and review source repositories; GitHub is the current external provider.

`repos` · top-level-service · parent: assemble · catalogued-boundary

Commands: No separately audited CLI.

Open gaps: Provider-local bundle placement pending; this named folder is an interim specification home.

## Operator

Provide a private operator interface over published read projections and approved request channels.

`operator` · application · parent: assemble · catalogued-boundary

Commands: No separately audited CLI.

Open gaps: UI implementation on MacBook is not inventoried here; provider-local placement requires its current checkout. Provider-local bundle placement pending; this named folder is an interim specification home.

## Records

Describe substantive company, sector, product, process, geographical, news and evidence records across native owners.

`records` · information-capability · parent: assemble · catalogued-boundary

Commands: No separately audited CLI.

Open gaps: Provider-local bundle placement pending; this named folder is an interim specification home.

## Explore

Enable unified discovery and investigation across databases of relevant assets and entities, with distinct internal-company and public views.

`explore` · application · parent: assemble · catalogued-boundary

Commands: No separately audited CLI.

Open gaps: Existing application checkout and current Records view need a dedicated source audit before claiming an implemented Explore contract. Provider-local bundle placement pending; this named folder is an interim specification home.

## Machine Flows

Maintain shared machine instructions, configuration resources and inventories through tier manifests.

`machine-flows` · configuration-collection · parent: mach · catalogued-boundary

Commands: No separately audited CLI.

Open gaps: Configuration stays in its tiered authority tree; do not mirror that tree into this product. Provider-local bundle placement pending; this named folder is an interim specification home.

## Syncthing working transport

Exchange Inbox working files and selected shared projections between authorized machines.

`syncthing` · external-provider · parent: assemble · catalogued-boundary

Commands: No separately audited CLI.

Open gaps: Provider-local bundle placement pending; this named folder is an interim specification home.

## Assemble Extension v1

Define the universal registration, compatibility and lifecycle approach for extending Assemble.

`assemble-extension` · specification-protocol · parent: assemble-specs · specification protocol

Commands: No separately audited CLI.

Open gaps: Runtime registration/adapters and consumer qualification remain unimplemented.

## Spatial Work extension proposal

Demonstrate the proposed GIS and spatial-software development path through the general Assemble lifecycle.

`spatial-work` · domain-extension · parent: make · proposed design only

Commands: No separately audited CLI.

Open gaps: Runtime registration/adapters and consumer qualification remain unimplemented.
