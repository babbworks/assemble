> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Assemble Extension v1 — Spatial Work worked example

Spatial Work demonstrates how GIS system development can extend the common questions → preparation → Dispatch → return → review → Join lifecycle while preserving native contracts and product interfaces.

**Design proposal only. No worker, native receipt adapter, GIS Join adapter or UI/publishing adapter is installed by this specification.**

## The motivating question

A GIS assignment might ask: improve a parcel-context service for a jurisdiction, add a new dataset or implement an overlay feature. Preparation preserves the original question and separates desired system behavior from assumptions about available data, source rights, identity stability and deployment.

## Preparation and frozen work

A Spatial Work recipe could develop the question into dataset discovery/profile tasks, code changes, transformations, validation and a demonstration. Dispatch would freeze explicit source manifests, software revisions, task dependencies, coordinate-reference expectations, target output contracts, resource limits and required evidence. These resources are proposed extensions rather than news tasks renamed as GIS.

## Two related result paths

Software changes return a source-branch/commit or PR reference with focused checks and interface implications. Spatial-data changes return content-addressed artifact manifests, provenance, dataset/schema declarations, validation reports and proposed target deltas. They can share an assignment while retaining distinct review, integration and release states.

## Review, Bays and Join

Native receipt first checks the common identity/return integrity. Domain review examines the actual spatial and software claims. A spatial Join adapter would produce exact baseline-bound data changes and an isolated candidate Bay; a source PR remains a separate code review. A product needing both can declare the dependency without claiming one approval grants the other.

## Tools, local sites and products

Operator can index the common work lineage while a spatial adapter supplies dataset metadata and previews. Explore can consume a reviewed spatial Records projection. Publish can render an explicitly selected map/report/catalogue product. Each path needs a declared consumer contract and capability state; this design does not claim current news renderers or local sites already implement those adapters.

## Names and definitions

Spatial Work names the optional domain extension. A spatial work recipe develops questions; a spatial work package freezes the assignment; a spatial artifact manifest inventories outputs; a spatial validation report records checks; a spatial change proposal requests reviewed integration. GIS worker and software worker are proposed executor roles, not newly installed tools. HeavyMap/Industrial Atlas is an organization-specific product use of these general capabilities.

## Touchpoint map

| Touchpoint | Behavior | Producer / consumers | State |
| --- | --- | --- | --- |
| identity | Preserve native question/Dispatch/digest/Join IDs and source dataset/parcel/software revision references. | ABC and MAKE → all extension adapters | proposed; adapter/runtime qualification required |
| preparation | Develop a GIS development question into a scoped package covering software and/or spatial-data outcomes. | MAKE preparation plus Spatial Work recipe → Dispatch | proposed; adapter/runtime qualification required |
| dispatch | Freeze domain selector, source manifests, task dependencies, output contracts, resources and return requirements. | MAKE Dispatch adapter → assigned spatial/software worker, native receipt adapter | proposed; adapter/runtime qualification required |
| execution | Run declared spatial processing or software-development tasks with accountable actions and separate outputs. | assigned worker roles → operations, receipt adapter | proposed; adapter/runtime qualification required |
| outputs | Return typed dataset profiles, spatial artifacts, software change references and validation reports under a content manifest. | Spatial Work worker → validation, review, Join adapters | proposed; adapter/runtime qualification required |
| validation | Check declared schemas, dataset metadata, coordinate-reference declarations, geometry/identity expectations, software checks and output lineage as applicable. | domain validators → review, operations | proposed; adapter/runtime qualification required |
| review | Review the returned package, domain candidates, identity effects and exact proposed writes as distinct decisions. | MAKE review plus domain review interface → Join, Operator | proposed; adapter/runtime qualification required |
| join | Use typed proposal adapters for spatial-data promotion; link software PR review separately with explicit build/release dependencies. | domain Join proposal adapter → native Join review, staged spatial bay | proposed; adapter/runtime qualification required |
| storage | Retain bulk objects externally and exchange manifests, catalogue entries, previews and selected immutable working packs. | domain store owner → worker, Join, views, reconstruction | proposed; adapter/runtime qualification required |
| operator-index | Expose generic work lineage and status plus links to spatial artifacts and checks through a declared projection adapter. | MAKE/ABC native export adapters → Operator Index, Operator | proposed; adapter/runtime qualification required |
| web-views | Provide a metadata/detail presentation for spatial work and optional map previews through versioned adapters. | Operator/Explore view adapters → private local websites, approved public views | proposed; adapter/runtime qualification required |
| publishing | Offer a report/map/catalogue/software-release product adapter where required; let unaffected news products retain their existing input contract. | Publish domain/product adapter → web, PDF/report, email if selected | proposed; adapter/runtime qualification required |
| operations | Record scoped assignments, attempts, returns and technical agreement observations with actual producer attribution. | WW operations and Mach adapters → Operator, technical agreement checks | proposed; adapter/runtime qualification required |
| reconstruction | Declare source/runtime dependencies, optional GIS capabilities, configuration templates and data-pack requirements. | extension/package maintainers → Autos, Mach, spec collector | proposed; adapter/runtime qualification required |
| compatibility | Declare consumer support by artifact and contract version, migration rules, qualification scenarios and explicit not-applicable reasons. | extension maintainer and affected consumers → all tools and sites | proposed; adapter/runtime qualification required |
