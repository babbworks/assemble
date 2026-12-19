# Assemble: implementation plan and decision record

Status: draft plan, 2026-12-18. Sequence represents dependencies, not an owner adoption or a commitment that the full Stream kernel, Reader or Writer is production-ready. Existing designs are evidence and optional reusable patterns. We may replace their assumptions, interfaces and architecture whenever first-principles reasoning and evidence support a simpler design.

## Outcomes to achieve

A person or agent can discover a service, submit a clearly scoped request, see a truthful outcome, and read its history. The smallest demonstration is Logger and Questions operating on a bounded synthetic Stream environment, with an understandable path to a real kernel and no invisible storage substitution. Questions capture does not dispatch work. A View is optional; the same operations are available to agents. All production claims name exact versions, tested behavior and missing pieces.

## Stage 0: decisions and dependencies

- Select compatible Stream spec and reference implementation revision, profile, bridge census and test corpus; record known reference waivers and any gaps. The adopted secondary amendment is in place, but its freeze record says implementation evidence remains owed. Verify actual implementation and vectors rather than assuming either of the reported prototype statuses.
- Reconcile Assemble's historical documentation-only instructions and decisions with the owner's later choice of this repository as the system/codebase home, retaining privacy and provenance restrictions. No imported implementation or native state is needed to draft contracts.
- Choose a project/service namespace, source ownership, license and distribution boundaries. Keep Stream independent; identify placement of Writer, Reader, Genero and Bonjour without presuming separate repos.
- Set a service contract baseline, request/output schema, version compatibility policy and error taxonomy. Define privacy, authentication and authorization for record-only ingress independently of the kernel's clause-7 exit.

Exit: a short owner-readable decision matrix, explicit unresolved fields and a source-pinned compatibility table. These decisions can proceed independently; no full architecture adoption is assumed from a draft.

## Stage 1: executable contract fixtures

1. Author operation examples and schemas for service discovery, Logger capture/history and Questions capture/inspect. Mark sample application vocabulary as proposed, not kernel verbs.
2. Develop bridge records for each proposed Stream-backed act, specifying complete compilation to coordinate, phase, roles and grant; include loss, preserved annotation, canonical shape and refusal vectors. Where no mapping works, keep the capability blocked or specify an alternative. Secondary verbs are generic-only and cannot be introduced as a new purpose-kind shortcut under the current amendment.
3. Define synthetic board openings, profile identity, actor/grants and anchors, access boundaries and source artifact fixtures. Cover exact originals, typed absence, projected versus reported material, sample purity and interval pairing.
4. Pre-derive expected verdict, first clause and code from the adopted spec; run against a named candidate Reader/kernel. Mark unknown and unsupported cases as such. Test a flagged retry against an unflagged duplicate.

Exit: a small frozen corpus whose legal and illegal cases are explainable without inferring truth from the implementation. The existence of fixtures is not proof of conformance until independently run and results recorded.

## Stage 2: shared boundary prototype

Define Reader query access and provenance, Writer request/receipt semantics and single-board serialization, and an optional Genero routing boundary. Start in one process where appropriate: modular contracts do not force distributed deployment. Specify how a board writer is selected and recovered after interruption; a mutex in one process is not a multi-process or multi-host guarantee. Distinguish local operation identity, canonical act identity and an external effect owner's idempotency key. Provide structured partial outcomes.

Exit: a deterministic synthetic demonstration of same-board ordering, refusal propagation, duplicate behavior and read-after-accepted-write under explicitly stated assumptions. Record any unsupported concurrent or multi-host scenario.

## Stage 3: Logger and Questions

Implement the smallest useful operations: discovery, scoped Logger capture and history; Questions capture, inspect and list. Validate exact original handling, source versus recorder attribution, unavailable artifacts, explicit read permissions and the no-dispatch rule. Add relate, review and development only after their semantics and bridges are defined. Exercise both direct structured invocation and an optional simple View.

Exit: the same test corpus can be exercised by a human-facing interface and an agent client, with no divergent authority model. The service must show the actual Writer verdict and cannot report an unimplemented bridge as working.

## Stage 4: composition and actual integrations

Use one authored Assembly definition to compose Questions and Logger. Extend toward Preparation, Dispatch, Returns, Digests and Review only after their contracts and effect boundaries are clear. Design cross-service handoffs with versioned input references, review scope, source sensitivity and recovery. Exercise a real provider with safe synthetic materials only when the provider's own contract is understood. Map Bonjour's identity, Git, gh and Stream operations to capabilities and per-step results; a Babb configuration is not part of the generic product's identity.

Exit: a reproducible end-to-end interaction with exact source versions, Reader-derived output, honest receipts and a documented unresolved-effect recovery path. An external provider may remain optional.

## Stage 5: hardening and adoption

Compare implementation results against the pinned Stream corpus for verdict, clause/code and specified digests and losses. Confirm snapshot/replay behavior where supported. Verify scale, access control, artifact availability, distribution, upgrade, host failures and repeated observations under stated bounds. Perform privacy and provenance review before publishing code or artifacts. Make any declared deviations visible; do not infer broader equivalence from a partial corpus. A real pilot and performance claims require their own evidence.

## Ownership and implementation choices to resolve

| Choice | Proposed default for exploration | Consequence / alternative |
|---|---|---|
| First board | One explicitly opened synthetic board for initial demonstrations. | Expand to child boards only for a concrete purpose, horizon, authority or lifecycle. |
| First deployment | Local process with modules and structured calls. | Split process only when isolation or scale warrants it. |
| Original question | Preserve exact bytes as an artifact if canonical text cannot safely carry them. | Inline canonical text may suffice for a defined subset; digest alone is insufficient. |
| Invocation | Direct local call allowed; use Genero for declared routing/effects. | Route uniformly if a verified policy requires it; do not make discovery equal authority. |
| Incomplete mapping | Refuse or mark not implemented. | A labelled mock is useful for interface work, never Stream conformance. |
| Record/effect ordering | Declare per operation. | No universal order makes remote effects and log commits atomic. |
| View strictness | Ordinary presentations plus optional verified binding at a trusted boundary. | Exact enforcement, caller proof and digest policy require design. |

## Source and verification basis

This plan draws on the adopted amended Stream text and freeze record linked from [architecture](ASSEMBLE-SERVICE-ARCHITECTURE.md), the [service contract](SERVICE-CONTRACT-DRAFT.md), and [Logger / Questions analysis](LOGGER-QUESTIONS-DRAFT.md). Existing ABC, MAKE, Publish and Workwarrior materials were selectively studied for concepts; no source test run, code transfer or production qualification is claimed.
