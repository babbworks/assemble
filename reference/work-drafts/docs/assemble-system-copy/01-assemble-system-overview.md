> **Imported reference — working-file-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../../docs/IMPORT-POLICY.md).

## 1. Assemble as a whole

Assemble is a set of small, separate services that turn human intent into bounded work, preserve evidence about what happened, and route proposed changes through the right reviewers. The coded foundation is substantially present in local source checkouts, with synthetic test evidence for many paths. It is **not yet a fully installed, published, stranger-ready system**.

The main flow is:

```mermaid
flowchart TD
    Human[Owner or operator sets intent] --> WORK[WORK coordinates tasks and attempts]
    WORK --> MAKE[MAKE prepares questions, scope, and Dispatch]
    MAKE --> MACH[Mach routes and records execution]
    MACH --> Return[MAKE receives artifacts and evidence]
    Return --> Review[Digest review and disposition]
    Review --> Join[Join proposes and reviews exact changes]
    Join --> Bay[Bay groups compatible accepted and pending work]
    Bay --> Issue[Issue package and common narratives]
    Issue --> Publish[Publish builds and delivers to a chosen target]
    Stream[Assemble Stream observes attributable activity] -. evidence .-> WORK
    Stream -. evidence .-> MAKE
    Stream -. evidence .-> MACH
```

WORK, MAKE, Mach, Stream, Join, Bays, and Publish have separate responsibilities. A successful upstream step does not make a downstream decision: a completed run does not accept its findings; digest acceptance does not approve a Join; a Join does not release or publish an edition.

Three records are especially important:

- **Tasktivity** records tasks, revisions, provenance, and human or agent suggestions.
- **Operations** records assignments, attempts, intervals, and outcomes.
- **MAKE and Join records** preserve the production work, returned evidence, and exact proposed changes.

They connect through IDs, hashes, explicit handoffs, and receipts. Linear is optional; it is not an authority or prerequisite.

**Assemble Stream** is the cross-cutting activity record. Mach captures process lifecycle timing and minimized provider events; MAKE records fetch activity; Operations can preview and ingest those records. Timestamps distinguish observed time from recorded time. Stream describes system activity; it does not prove useful effort or decide task status.

**BASICS** is a selectable assessment framework for declared commitments. A work item can carry `off`, `light`, or a named profile; software is the primary current fit, and news scans may use a lighter scope or `off`. BASICS can provide evidence about declared criteria, but it cannot decide facts, approve Joins, or release publications.

The current boundary is local preparation and qualification: some service paths have focused synthetic or scratch evidence, and I made no push, publication, deployment, or live-service activation. Owner decisions still gate items such as public resource boundaries, publication targets, BASICS assessment rules, and first-install defaults. Operator-site UI, personal Workwarrior telemetry design, and Ollama mapping are parked.

The working architecture overview is assemble-architecture-freeflow-v2.md (`source reference: /example/home/main-disk-work/work/docs/assemble-architecture-freeflow-v2.md`), and the detailed progress and remaining decisions are in tasktivity-operations-gap-map.md (`source reference: /example/home/main-disk-work/work/docs/tasktivity-operations-gap-map.md`).

When you’re ready, say **next** and I’ll take the first main area: **WORK, Tasktivity, and Operations**.
