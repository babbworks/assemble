# Service operation shapes and design vectors

Status: proposed interface design, not an executable API, Stream bridge or evidence of conformance. Fields below are illustrative logical fields, not claims about Stream's wire format. The names and serialization can change; the distinctions are what matter.

## Shared request context

| Logical field | Meaning |
|---|---|
| operation / version | Capability identity and version selected by client. |
| request key | Stable identity in the service-defined caller/provider scope; exactly which scope is itself part of the contract. |
| payload fingerprint | Digest over an explicitly defined canonical service request, including relevant scope and actor; not the Stream act digest. |
| caller / authentication | Principal and evidence verified by the receiving service; credentials never enter ordinary result or log. |
| scope | Target board and readable/writable resources, or explicit absence where operation does not use Stream. |
| basis | Stream spec, board profile, bridge or operation schema identity as required by the call. |
| provenance | Claimant/source, artifact references, citations and source clock information where relevant; actor must not be guessed from claimant. |

A missing required value is a service-shape error before submission; a well-formed request can still be refused by Stream. Do not invent kernel clause/code for validation performed before the kernel. A view of supported capabilities reports implementation and bridge availability, not only vocabulary.

## Shared result shape

A result identifies operation, request key, current request state and zero or more ordered step outcomes. A Stream step contains the actual Writer verdict, citation or accepted-no-op marker and first refusal clause/code when returned. A reading step contains scope, fold position, method and caveats. An external effect step contains provider identity, target, request key, outcome and receipt reference where actually known. A partial result retains every known outcome and the next safe reconciliation action. Transport failures are not automatically kernel refusals.

A service-level receipt and its retry-key ledger are separate from the Stream chain. When process recovery is claimed, their durability, access controls and loss/reconstruction rules must be specified and tested. Do not expose private request material through a public receipt. A retry policy must say whether it returns an existing result, polls, or asks the caller to reconcile; it must never assume a remote effect is idempotent simply because the Stream act is.

## Candidate operations

### Logger.capture

Inputs: request context; selected supported activity form; explicit source or claimant when known; content as canonical text or an external artifact digest with retention/access; citations and the observable time basis. Output: service receipt and actual Writer result if submitted. It does not infer that a participant has consented or that an external observation is true. It cannot submit until the chosen form has a complete bridge and all required values.

### Logger.history / inspect

Inputs: authenticated caller, scope, filters and bounded cursor or record reference. Output: records and projected facts with source, stratum, phase, profile/fold position, unsupported time or gaps; plus pagination. If a scope is inaccessible, report denied or partial visibility rather than an empty global history. Record-only stream admission does not grant read permission.

### Questions.capture

Inputs: request context; source and exact original content; optional context or subject where the selected form allows it. Output: accepted record reference and exact-original artifact reference if applicable; or the actual service/Writer outcome. No assignment, review or dispatch is implied. An omitted optional title remains optional; the original is never normalized silently when exact bytes are promised.

### Questions.inspect / list

Inputs: authenticated caller, reference or query scope, cursor and optional filters. Output: original source and exact content if available, history and linked developments, any scoped review and the method for a derived status. Distinguish unavailable artifact, unauthorized content and no result. Never interpret incomplete visibility as a negative answer.

### Questions.relate / develop / review

These are follow-on capabilities, not required for initial capture. Each needs a separately declared semantic relation, target version, authorization and bridge. An externally generated elaboration remains a proposal. Review applies to the exact question or version identified and cannot silently accept a bundle or execute an assignment.

## Discriminating scenarios for the first test corpus

These are proposed service expectations. Any kernel clause or code must be pre-derived from the complete act and the versioned spec, not guessed from the service label.

| Case | Setup and action | Required observable result |
|---|---|---|
| S01 | Supported question form, authenticated caller, valid scope and fully mapped legal act. | One accepted record citation, retained source or explicit artifact reference; no dispatch or review. |
| S02 | Same service request and key after durable receipt exists. | Return the prior receipt according to the service contract; do not create another question. |
| S03 | Same request key but changed text or target. | Service conflict, no new submission or effect. This is distinct from Stream 611. |
| S04 | Identical canonical act with correct retry flag and citation. | Kernel accepted-no-op; no new record, grant use or second effect. |
| S05 | Identical act without the required retry indication. | Return the actual kernel refusal; under the specified matching duplicate circumstances §1.6 names clause 2/code 611. |
| S06 | A sample and a reported end lacking its compatible live begin. | Sample has no posting; invalid end is refused at phase clause 7/code 603, assuming earlier checks pass. |
| S07 | Producer submits record-only data but has no application ingress permission. | Service rejects before kernel; do not claim a kernel authority refusal or record. |
| S08 | Question's artifact exists but reader cannot access it. | Show the access limitation and record reference; do not return empty text or imply missing question. |
| S09 | Two clients submit to the same board concurrently. | Exactly one serial order at the responsible writer boundary; actual verdicts reflect that order. Test process crash and multiple writers separately. |
| S10 | A target effect succeeds but response or later receipt recording is lost. | Unknown or partial result, retain stable target identity, look up at effect owner; no blind repeat. |
| S11 | Writer refuses a proposed act before an external effect. | Return first kernel refusal and do not perform an effect that the operation contract requires to follow acceptance. |
| S12 | Original question is changed by later development. | Original and earlier review remain identifiable; linked development does not rewrite original or auto-accept a preparation bundle. |
| S13 | User selects a projected act as if it were enacted authorization. | Do not treat the projection as authority; any new enacted act must independently satisfy its own checks. |
| S14 | c83 QUESTION supplied to create a new question with no prior matched antecedent. | No direct initiation or invented purpose bridge; actual refusal depends on fully formed request and earlier clauses. |

A passing interface test against a fake Writer establishes only the contract under the fake's behavior. Stream interoperability requires the real pinned implementation, reference vectors, exact corpus and declared mismatches. Cross-host serialization, artifact retention and external recovery need their own evidence.
