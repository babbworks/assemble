> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# ABC contracts and Contract Modification Requests

**Status:** owner-directed design for future work; no ABC service or Operator
site implementation is authorized by this proposal.

## ABC's role

ABC is the company-level conception and contract authority. It is where a line
of work is expressed and formalized: goals, intended outputs, scope,
constraints, acceptance criteria, and references to resources the work may use.
Creating or changing a product or project in ABC establishes or revises its
mandate; it does not make ABC the place where all execution occurs.

After conception, humans and agents work through the relevant services:

- ABC maintains company intentions and contracts.
- WORK/Tasktivity coordinates commitments and tracks activity against them.
- MAKE develops job-specific questions, prepares Dispatches, executes work,
  and returns results against the applicable contract revision.
- Ownership records which company, team, or product owns a resource and the
  permissions granted to its users.

## Question banks and resource ownership

ABC may own company question bank(s) for reusable company questions. A team or
product may own its own bank when it maintains those questions. A contract
provides the intent and constraints for work; it can reference the applicable
question resources and their revisions without becoming the question bank.
MAKE develops job-specific questions from the contract and permitted bank
snapshots. It may propose reusable refinements to the resource owner, but it
does not accept question changes.

Ownership is a lightweight responsibility and permission concept, not
necessarily a standalone service. A resource owner can grant another team or
product permission to use a resource and separately define whether it may
propose or apply changes.

## Contract modification

ABC owns the canonical Contract Modification Request (CMR). Both agent/MAKE
and human-submitted routes create the same kind of reviewable ABC record:

1. An agent or MAKE work package can analyze whether a contract needs revision.
   Its return supplies evidence and a proposed change; it does not alter the
   contract directly.
2. A human can fill in a template derived from the relevant contract sections
   and submit it as a CMR.

The template is an intake method; the CMR is the canonical review record. It
identifies the exact contract revision and sections, proposed changes,
rationale, evidence, and expected impact. ABC review decides the request.
Approval creates a new contract revision and preserves the prior revision.
Until approval, ongoing work remains linked to the contract revision it began
against, unless separately redirected by an authorized decision.

A MAKE digest or completed template is evidence for a CMR, not a contract
change by itself. WORK/Tasktivity can track the review and follow-up without
owning contract truth.

## Interfaces and future presentation

Contract and CMR records should be available through ABC service interfaces
before an Operator site is built. A future ABC Operator site can present
contracts, CMR review, and system activity; it is a user interface over those
records, not their sole storage or authority.

The ABC-to-MAKE handoff should carry the applicable contract revision and
permitted resource references into WORK coordination and MAKE preparation.
It stops at MAKE preparation. Dispatch authorization and execution remain
separate decisions.
