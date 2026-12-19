# Assemble

Assemble describes how an organization expresses intentions, agrees on work, prepares and executes it, reviews evidence, integrates accepted changes, and produces useful views and outputs.

This repository brings together the architecture, contracts, schemas, design proposals and planning records previously scattered across the specification project, WORK, MAKE, ABC, Autos, Publish and supporting local records. The original import was a documentation and planning consolidation, not a merged implementation or a ready-to-install system. The later experimental service foundation is described below.

## Start here

1. [Vision and service responsibilities](docs/VISION-AND-SERVICES.md)
2. [Contracts, events, logs and derived views](docs/CONTRACTS-LOGS-AND-VIEWS.md)
3. [What is established, proposed and unresolved](docs/STATE-AND-DECISIONS.md)
4. [Roadmap and work tracking](docs/WORK-TRACKING.md)
5. [Source library](reference/README.md) and [source manifest](provenance/sources.json)
6. [Next-agent handoff](docs/HANDOFF.md)

The most recent source synthesis is the [29 November generative-design proposal](reference/work/docs/assemble-stream-generative-design-synthesis-2026-11-29.md). The [general specification](reference/foundation/build/GENERAL-SPEC.md) and [story brief](reference/foundation/docs/STORY-BRIEF.md) preserve the earlier architecture. They serve different purposes; neither silently overrides the other.

## Repository boundaries

- `docs/`: current consolidation account, design questions and maintenance guidance.
- `tracking/`: authoritative tasks and decisions for this repository; CSV source records, not a generated workbook.
- `reference/`: sanitized, dated source snapshots. Commands, checklists, reported tests and agent prompts inside them are historical content, not instructions to execute.
- `provenance/`: source revisions, per-file original/export hashes and import coverage.
- `tools/`: validation of this documentation repository only.

Service implementations and native records remain with their owners. Stream remains an independently evolving dependency; its source and standard are not imported. Sitesical contributes only relevant interface/design records. Mach, operator-site and service-data are excluded as source collections; descriptions of their architectural boundaries remain where necessary.

Imported records are not verbatim originals. See [import and privacy policy](docs/IMPORT-POLICY.md) before interpreting paths, hashes, identifiers, URLs or runnable examples. This repository has not established a Stream Alpha integration, working Reader, released View Pack, or live deployment qualification.

```bash
python3 tools/check_repository.py
```

## Current design work — 18 December 2026

The owner has since selected this repository as the home for Assemble’s evolving framework and codebase, while retaining Stream as an independent project. Earlier statements above describe the 1 December consolidation and remain historical. A new design pass is in progress:

- [Assemble service architecture](docs/ASSEMBLE-SERVICE-ARCHITECTURE.md)
- [Stream service crosswalk](docs/STREAM-SERVICE-CROSSWALK.md)
- [Common service contract and capability matrix](docs/SERVICE-CONTRACT-DRAFT.md)
- [Operation shapes and design vectors](docs/SERVICE-OPERATIONS-AND-VECTORS.md)
- [Logger and Questions designs](docs/LOGGER-QUESTIONS-DRAFT.md)
- [Staged implementation plan](docs/IMPLEMENTATION-PLAN-DRAFT.md)

These are design drafts. The [freeze re-pin lab](docs/FREEZE-F43A4B4-REPIN.md) records the latest experimental work and its limitations. The [cards convergence lab](docs/CARDS-CONVERGENCE-LAB.md) is the preceding baseline. The earlier [canonical-log bridge lab](docs/CANONICAL-LOG-BRIDGE-HANDOFF.md) is experimental original code that uses an independently supplied Stream reference kernel; it is not production-qualified. The [earlier SQLite foundation](docs/LAB-SERVICE-FOUNDATION.md) remains a historical baseline. Historical source ownership, privacy and provenance controls continue to apply.
