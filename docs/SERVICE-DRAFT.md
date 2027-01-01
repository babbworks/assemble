# Common service page and capability matrix

> Brought in on 2026-12-30 from `codex/assemble-repin-f43a4b4` as a **proposal**. No code from that branch is here. What it calls a service contract is now a *service*; links to documents left on that branch are plain text.

Status: design draft. The words MUST, SHOULD and MAY describe proposed contract levels, not adopted Stream law. A service is independently useful without a browser, process, server or dedicated board. The contract describes observable behavior; it does not require a particular language, transport or implementation.

## Service declaration

A service declaration MUST identify a stable name and contract version, purpose and responsible maintainer, and enumerate supported operations with their status (proposed, implemented or unavailable). Each operation MUST state input and output types and scope, caller identity requirements, dependencies, side effects, failure and recovery. It MUST distinguish read, proposal, committed Stream act, external effect, and derived result. It MUST declare compatibility with the Stream specification, profile and purpose bridge when it claims Stream support. It MUST expose provenance and uncertainty needed to interpret its output.

An operation SHOULD support a structured machine-readable result and a human-readable explanation of the same outcome. It SHOULD expose a discovery description without exposing credentials or restricted data. If an operation has a plan or preview, it SHOULD describe what was checked and what can change before application. It MAY be invoked directly or via Genero; routing does not imply authority. It MAY provide a View, Lens or CLI entry point. A capability declaration is a claim to check, not enforcement or permission.

A service operation declares only what it actually needs. Read-only does not require Writer; a pure transformation does not require a board. A stateful write operation names the Writer interface and applicable bridge, and an external effect names the actual effect owner and native authorization. Configuration must not silently fill omitted legality-bearing fields; a user interface may prefill only if the resulting opening or act explicitly carries the selected values.

## Operation description

| Field | Meaning |
|---|---|
| operation and version | Stable semantic name and contract revision; CLI spelling is an alias. |
| intent | Responsibility and expected domain meaning. |
| input / output schemas | Required fields, typed absence, value constraints, semantics and versioning. |
| scope | Organization, board and resources as applicable; read boundary separately from write authority. |
| identities | Caller, authenticated principal, underlying claimant/source, acting service and effect owner where applicable. |
| dependencies | Named Reader, Writer, Genero, other services and artifact provider versions. |
| records | Read scope and cursor; purpose kind, bridge, expected stratum/phase, roles and citation policy for each proposed act. Use “unmapped” until proven. |
| effect | Whether external work occurs, target, native authorization, artifact inputs, receipt, rollback or compensation limits. |
| retry and concurrency | Request key scope, payload fingerprint, durable receipt, conflict policy, pending state and reconciliation. |
| outcome | Structured result variants and exact evidence, including Stream's verdict, clause and code. |
| data handling | Sensitivity, redaction, retention, access, sampling, collection gaps and artifact availability. |
| conformance | Frozen vectors, implementation revision, profile and spec identity, coverage and known gaps. |

## Outcome vocabulary

A transport response must not flatten a multi-step operation into a misleading boolean. The following are service-level categories, not new Stream verdicts:

- **prepared:** inputs and optional preview are available; no promise of future legality or effect.
- **accepted-record:** Writer reports a new accepted record; include actual digest, stratum, phase and scope. This alone does not imply an enacted or external effect.
- **accepted-no-op:** the kernel accepted a correctly flagged identical retry; no new accepted record or effect was produced.
- **refused:** Writer returns the kernel's first refusal clause and code; separately label any extra diagnostics.
- **effect-completed:** an effect owner supplies sufficient evidence of its outcome. This is separate from the record outcome.
- **pending / unknown:** the final outcome is not established. Preserve request identity and reconcile with the owner before retrying an effect.
- **partial:** show each step and its outcome; no cross-system atomicity is implied.

A request key and payload fingerprint are application-level mechanisms; they are not substitutes for Stream citation, canonical act identity or grant checks. Identical request/key can return its durable prior receipt where the service guarantees this; changed payload under the same key must conflict. A new attempt gets an explicit identity. The Writer may have a durable queue and receipts, but such behavior needs design and tests before it is promised.

## Capability matrix: first pass

| Operation | Read | Stream act | External effect | Owner / caveat |
|---|---|---|---|---|
| Logger.describe | Service definitions | None | None | Logger; supported forms only. |
| Logger.capture | Optional scoped context | Candidate reported or enacted composition, bridge unmapped | Optional artifact retention | Logger + Writer; cannot infer actor or truth. |
| Logger.history | Reader scope | None | None | Reader/Lens; provenance and gaps shown. |
| Questions.capture | Optional existing context | Candidate capture, bridge unmapped | Optional artifact retention | Questions + Writer; preserve exact original. |
| Questions.list / inspect | Reader scope | None | None | Questions + Reader; derived status states method. |
| Questions.relate | Referenced questions | Candidate relationship, bridge unmapped | None | Questions + Writer; exact relation and authority unresolved. |
| Preparation.compose | Exact question versions and sources | Candidate composition/review acts, unmapped | Optional artifact build | Preparation; separate question and bundle review. |
| Dispatch.issue | Reviewed package and destination | Candidate authorized acts, unmapped | Optional transport | Dispatch + Genero; transport result separate. |
| Returns.receive | Request and returned artifacts | Candidate receipt / report, unmapped | Verify/store artifacts | Returns; receipt does not imply review. |
| Join.promote | Reviewed proposal and baseline | Candidate authorization/receipt acts, unmapped | Target write | Join and actual target; reconcile partial outcome. |
| Publishing.build | Exact approved input as required | Optional provenance record, unmapped | Build draft artifact | Publishing; build is not release. |
| Bonjour.invoke | Capability description and config | Only as requested by selected operation | As declared by that operation | Bonjour routes and reports; no implicit grant. |

The word “unmapped” is a blocker to a Stream-backed implementation of that operation, not a license to select a similar-looking verb. An operation may still be prototyped with an explicitly labelled non-Stream mock, but such a mock is not an alternative authority or a conformance result.

## Failure boundaries

Authenticate and authorize read access independently of Stream record-only acceptance. Validate request shape without presenting service validation as kernel legality. Recheck time and authority at effect as required by Stream. Serialize submissions for each board; do not claim cross-board atomicity. Propagate first refusal without rewriting it into a generic service error. If an effect succeeded but receipt recording failed, retain the successful effect and report the missing receipt; never blindly repeat an unknown effect. If an act succeeds but the effect fails, report both. No tool, View, seal or bundle name confers a grant.

A strict deployment can pin a service or View digest and enforce an allowlist at a trusted receiver. A recorded digest alone cannot prove the browser or caller executed those bytes; the trust boundary, verification method, caller authentication and revocation all require design.

See operation shapes and design vectors for concrete request/result requirements and proposed scenarios.

## Tests that would justify implementation claims

For each operation test input shape and absence; caller/read scope; exact supported bridge and profile; successful act and true first refusal; flagged retry and unflagged duplicate; concurrent calls and stale plan; projected versus reported material; missing artifact and unavailable Reader; effect succeeds/record fails and the converse; lost receipt and reconciliation. Add strict binding tests only where a trusted verifier exists. State version, corpus and unmodelled cases. These are proposed discriminating vectors, not tests already passed.

## Calling: every operation is a small API

Owner direction, 31 December 2026: agents are the main users. Each point of
control is one named operation with declared inputs, the same result shape,
stable refusal codes and safe retries, callable from code and scripts.
`/api/catalog/list` lists every operation with its inputs, read from the code.
Operations whose inputs are not declared yet show null. Owed: input types and a
one-line purpose for each.
