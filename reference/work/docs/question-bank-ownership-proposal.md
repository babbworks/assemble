> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Question-bank ownership proposal

**Status:** proposal for owner review; no bank migration or write adapter is
authorized by this document.

## Ownership boundary

- **Ownership** is the lightweight system concept for a company, team, or
  product to own and maintain resources. Another party may use a resource under
  an explicit grant that defines permitted uses and whether it may propose or
  apply changes. A grant does not transfer ownership; this does not require a
  standalone service.
- ABC owns the company question bank and its company-level review decisions.
- A product may own and maintain its question bank and review decisions through
  Ownership.
- A company, team, or product may instead use another owner's resources under
  that owner's declared permissions.
- A project bank exists only when its owner explicitly creates one. It does not
  automatically inherit or fork company or product questions.
- WORK records bank identities, ownership, access references, and follow-up
  tasks. It does not become a second canonical store for question wording.
- MAKE prepares and executes work against exact bank snapshots. It may suggest
  refinements, but it does not own or accept wording into a company, team, or
  product bank. Any future MAKE-owned questions must be limited to resources
  needed to define MAKE's generic production method; that scope is undecided.

## Reuse and revision model

Use an owner-controlled bank record as the canonical question. A bundle or
Dispatch refers to the exact question ID, revision, and content hash it used.
Cross-scope reuse is an explicit reference to that record; it does not create a
copy or transfer ownership.

When a consumer needs different wording, it submits a linked proposal against
the source question revision. A scoped variant is created only after the owner
chooses that route; the variant retains the source ID and revision. Moving a
question between owners requires an explicit transfer decision and a traceable
new owner record, not a change inferred from routing tags or repeated use.

The owner adapter performs these steps independently:

1. Read a declared bank snapshot and return bank ID, revision, owner, and content
   hashes.
2. Accept a refinement proposal addressed to one exact source revision.
3. Return a stable proposal receipt and review state; retries with the same
   request key recover that receipt.
4. Apply an accepted change only through the owning service, producing a new
   revision and preserving the previous one.

MAKE retains the request, dispatch, candidate wording, adjustment-context
reference, and receipt IDs needed to explain why it suggested the change. Full
candidate wording stays in the native candidate record; compact rationale and
constraints stay in the question-context stream. WORK/Tasktivity can track the
review task and provenance, but its task status does not accept the question.

## Refinement guidance

Keep shared refinement rules and bank-specific guidance as separately versioned
documents. Each proposal records the exact guidance revision and profile used.
Bank-specific guidance may narrow or extend the shared rules only within the
owner's declared scope. The agent records a short rationale and source revision;
it does not store private reasoning or repeat full prompt transcripts.

A concrete candidate envelope and agent procedure are in
[question-refinement-guidance-proposal.md](question-refinement-guidance-proposal.md).
Its inheritance and precedence rules intentionally remain open under Q-AB-03.

The high-volume queue should group by owning bank and proposal state, with
stable cursor pagination and idempotent review requests. Detailed batching,
bulk decisions, and Operator controls remain separate design work; the first
system path should offer exact proposal inspection and single-item owner
decisions through a CLI/API contract.

## Existing-state reconciliation

MAKE currently has native question IDs, immutable linked proposals, native
review decisions, compact question-adjustment context, and a read-only hygiene
report. Those are useful execution and evidence mechanisms, but they do not yet
implement the owner-controlled bank contract above. The migration must first
identify the canonical owner of each existing bank and define how its IDs and
review history are preserved. Do not infer bank ownership from `service_ref`,
`business_line_ref`, `system_ref`, or work-type routing fields.

## Decisions still needed

Before freezing a contract or adapter, the owner needs to choose:

1. Whether company and product banks merely reference common upstream questions,
   or may create reviewed scoped variants that inherit source revisions.
2. Whether project-level banks are in the first release or deferred.
3. Which refinement guidance fields can be tuned per bank and which remain
   company-wide defaults.
4. Which owner service is canonical for each current MAKE bank and how the
   existing IDs/review history move or remain referenced.

These map to Q-AB-01 and Q-AB-03 in the WORK gap map. Until answered, retain
current MAKE-native behavior and do not write proposals to another service.
