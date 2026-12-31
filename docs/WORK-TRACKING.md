# Work tracking and maintenance

The source of truth for work owned by this repository is the [task register](../tracking/tasks.csv); decisions and unresolved architecture choices are in the [decision register](../tracking/decisions.csv). [index.csv](../tracking/index.csv) declares the sheet set. CSVs are editable source; a workbook, if later generated, is not.

WORK/Tasktivity continues to coordinate organizational work. Component repositories retain their implementation tasks and native records. Do not create a second authoritative service task by copying its imported backlog: record an Assemble dependency and reference the owner. Linear is optional, never a prerequisite.

## Services, sources and insights

[services.csv](../tracking/services.csv) lists each service and its state.
[sources.csv](../tracking/sources.csv) lists old code and specifications, the
services they inform and how much of each has been read.
[insights.csv](../tracking/insights.csv) records what was learned; one insight
may affect any service, so file it when found and take it up when that service
is built. State the idea in general words: never copy private text or data.
Status: `proposed`, `open`, `accepted` (adopted), `superseded` (dropped).

## Record conventions

- Stable IDs: `ASM-001` for tasks and `ADR-001` for decisions.
- Task status: `open`, `in_progress`, `blocked`, `done`. Completion must name evidence and any remaining limit.
- Decision status: `accepted`, `proposed`, `open`, `superseded`. A proposal becomes accepted only with an attributable decision.
- Record scope, source, update date and next action. Preserve prior decisions when superseding them.
- Keep imported registers under `reference/` historical; they are evidence, not the active backlog.

## Next implementation sequence

1. Reconcile the generative model against the earlier responsibility/contract catalogues. Identify genuinely missing semantics instead of promoting every old noun into a primitive.
2. Define a synthetic contract-to-Dispatch-to-Join-to-view trace with explicit actor authority and versions.
3. Exercise one shared-log and one grouped/service-log topology, including retry, replay, unavailable participants and partial visibility. Use stubs until Stream offers a qualified version.
4. Decide master-record meaning and coordinating-runtime ownership from those results.
5. Specify the versioned adapter and Reader/View Pack interface; decide how Autos and Reader setup divide responsibilities.
6. Only then plan an actual Stream integration and Sitesical conversion against a named compatible version.

## Updating the collection

Preserve source provenance, capture exact revisions, review identifying information, and update export hashes. Do not overwrite reference snapshots with unattributed current prose. Add a source revision or explicitly document a transformation. Validate the repository after changes. Source originals and their full histories remain in their existing repositories; this consolidation is additive.
