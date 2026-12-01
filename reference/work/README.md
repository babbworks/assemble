> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../docs/IMPORT-POLICY.md).

# WORK — Assemble coordination and agent pickup

Current implementation, installation and routing: [regional-news handover](docs/regional-news-handover.md). This supersedes the dated reorganization proposals below.

Private coordination source for ABC, MAKE, Workwarrior, Desk publishing and operator interfaces. WORK/Tasktivity and repo-owned registers own task, priority and delivery records; Linear is an optional adapter and never a prerequisite. Component repositories own source and contracts. WORK owns this map, integration pins, dependency matrix and source synchronization convention.

Start with [agent pickup](docs/agent-pickup.md), [ownership](docs/repositories.md), Example Host A inventory (`source reference: docs/deb-inventory.md`) and [sync policy](docs/sync-policy.md). `integration-lock.json` pins actual prototype feature revisions. Default branches may lag feature implementations. `python3 scripts/repo_status.py --paths deb-paths.json` audits Example Host A without committing, pushing or merging.

The original [66-role, three-surface tables and architecture proposals](docs/reference/work-system/README.md) are preserved historical design sources. Check their capability statements against current code; proposals are not implemented promises. The source snapshot hashes are retained in reference/provenance.json.

ABC models the company and its contracts; MAKE prepares and realizes production; WORK coordinates people/tools; Workwarrior records scoped execution; Publish renders reviewed outputs. Mach governs machine execution and its final native handoff remains pending. GitHub access does not confer runtime access, factual/Join authority or publication approval.

WORK's Tasktivity and Operations boundaries are being established as separate
services with separate stores. See [the current boundary and implementation
slice](docs/tasktivity-operations-contract.md) and [the code-to-gap
map](docs/tasktivity-operations-gap-map.md). Tasktivity owns accepted task state;
Operations owns execution attempts and recommendations; Workwarrior remains an
optional adapter target. The [Operations adoption path](docs/operations-service-adoption.md)
maps existing code to the extraction and adapter steps. Tasktivity now exposes
idempotent Operations handoff routes for proposed tasks and revision-bound
attempt recommendations; a preview-first one-shot sync command retries pending
handoffs, while automatic scheduling remains future work.

BASICS is selectable per work item rather than mandatory for every run. See
[the work-selection contract](docs/basics-work-selection.md) for `off`, `light`
and named-profile modes, evidence binding and the authority boundary.

For local public-copy preparation, WORK provides a reusable [exact-commit
source archive builder](docs/public-source-export.md) and a [reachable-history
marker scanner](docs/public-history-scan.md). They require explicit manifests
and an external private-marker policy; they do not publish or create remotes.

[Current handoff](docs/current-handoff.md) · Manifest-exported coordination routine (`source reference: docs/machine-flows/ai-authored/routines/work-make-abc.md`)

## Runnable system pickup

[Autos](https://example.invalid/source/autos/tree/codex/na-367-autos-foundation) owns installation and generated native connections. Its Example Region manifest pins the source organs and private [company-data](https://example.invalid/source/service-data/tree/codex/na-367-portable-company-data) snapshot; WORK retains operating conventions and checkpoint references. Read docs/current-handoff.md for actual review states and replica limits.

## Assemble information factory — LEGACY-388

Start at the operator reading hub (`source reference: OPERATOR-START-HERE.md`) for current source/data references, taxonomies, decisions and the private website brief. [The research consolidation proposal](docs/assemble-information-factory.md) and [machine-readable proposed map](docs/assemble-architecture.proposed.json) distinguish owner direction from planned migrations. Autos remains the installation authority; existing version locks remain historical qualified checkpoints.
