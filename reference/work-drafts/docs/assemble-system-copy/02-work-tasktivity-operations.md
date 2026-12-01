> **Imported reference — working-file-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../../docs/IMPORT-POLICY.md).

### First: “MAKE record” versus “Join record”

“MAKE record” is shorthand for several distinct records created during production; there is no single generic MAKE record.

A typical chain is:

**Bundle Request (BR) → Preparation Bundle (PB) → Dispatch → returned artifacts and Digest → Join proposal (JN) → Bay staging receipt**

- The **Bundle Request** preserves the original request and who submitted it.
- The **Preparation Bundle** records the chosen questions and exact question revisions, scope, references, intended outcomes, commentary, and any selected BASICS handoff.
- The **Dispatch** freezes what will be done: its inputs and hashes, method, assignment, budget, expected outputs, and completion criteria.
- The **return and Digest** record what came back and the review disposition for that return. A Digest decision is about whether the returned work should proceed, be reworked, or be rejected; it does not accept every underlying fact.
- The **Join record** is a separate, exact proposal for changes to authoritative stores. It points back to its production evidence and binds the proposed writes to specific hashes. Review applies to those exact proposed changes. Releasing a Join authorizes staging; it does not publish an edition.

So: MAKE records describe **the work and what it produced**. A Join record describes **a proposed change set and its review**. A Bay or publication record comes later still. Those decisions remain separate. The Preparation Bundles guide (`source reference: /example/home/main-disk-work/make/docs/preparation-bundles.md`) and local pipeline guide (`source reference: /example/home/main-disk-work/make/docs/local-pipeline.md`) document these boundaries.

### Area 1: WORK, Tasktivity, and Operations

**WORK** is the administrative and orchestration layer. It holds the system’s operating conventions, decision and gap registers, and the Tasktivity service. Linear is optional; WORK’s own records and repository registers are authoritative.

**Tasktivity** is the record of planned work and accepted task state. Its local code supports task revisions and history, human/agent provenance, idempotent requests, and review suggestions. It can represent BASICS selections and hash-bound assessments as task references. An agent recommendation does not silently change the accepted task status.

**Operations** is the record of execution activity: assignments, attempts, heartbeats, returns, outcomes, and measured intervals. One task can have multiple attempts. An attempt can report `partial` or `failed` without changing the task’s accepted status; Operations can instead recommend a disposition for a reviewer or policy to consider.

These services have separate contracts and stores. An explicit sync adapter connects Operations outcomes and suggestions to Tasktivity with request keys and receipts. Workwarrior is optional; it is not required for either service to operate.

**Current state:** both have substantial local code and synthetic qualification, but they are not installed or live. Tasktivity’s public WORK repository copy is still pending. Operations still needs its approved history-preserving transfer from the Workwarrior source tree into WORK. The sync is a manual one-shot; no background schedule is enabled.

Say **next** when you’re ready, and I’ll cover **MAKE’s production lifecycle**.
