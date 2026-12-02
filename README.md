# Assemble

Assemble describes how an organization expresses intentions, agrees on work, prepares and executes it, reviews evidence, integrates accepted changes, and produces useful views and outputs.

This repository brings together the architecture, contracts, schemas, design proposals and planning records previously scattered across the specification project, WORK, MAKE, ABC, Autos, Publish and supporting local records. It is a documentation and planning consolidation, not a merged implementation or a ready-to-install system.

## Start here

1. [Vision and service responsibilities](docs/VISION-AND-SERVICES.md)
2. [Contracts, events, logs and derived views](docs/CONTRACTS-LOGS-AND-VIEWS.md)
3. [What is established, proposed and unresolved](docs/STATE-AND-DECISIONS.md)
4. [Roadmap and work tracking](docs/WORK-TRACKING.md)
5. [Source library](reference/README.md) and [source manifest](provenance/sources.json)
6. [Next-agent handoff](docs/HANDOFF.md)

The most recent source synthesis is the [29 November generative-design proposal](reference/work/docs/assemble-stream-generative-design-synthesis-2026-11-29.md). The [general specification](reference/foundation/build/GENERAL-SPEC.md) and [story brief](reference/foundation/docs/STORY-BRIEF.md) preserve the earlier architecture. They serve different purposes; neither silently overrides the other.

The current [Stream applicability and Assemble Reader study](docs/STREAM-APPLICABILITY-AND-READER.md) compares the operation basis with Assemble requirements, records synthetic r2 probes, and proposes a model-driven Reader. It remains a design proposal.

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
