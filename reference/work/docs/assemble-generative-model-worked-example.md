> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Assemble generative model: worked example and primitive alternatives

**Status:** design exploration, 29 November 2026. Complements the [generative
model design pass](assemble-generative-model-design-pass.md). This is a semantic
exercise, not a proposed final syntax or a STREAM pack.

## Purpose

Test whether one compact organizational basis can express both Assemble's
service commitments and ordinary company work. Compare alternative primitive
sets before choosing a source format.

## A contract-to-publication example

Assume a company has affirmed a product and wants a monthly evidence-backed
release note for that product. The model needs to express:

1. the product and the company that owns it;
2. the release-note commitment, including scope, expected output, acceptance
   criteria, cadence, and permitted resources;
3. the person or role with authority to affirm the commitment;
4. a missing accountable owner, which should produce a question;
5. a MAKE Dispatch tied to the exact contract revision;
6. returned artifacts and their evidence links;
7. a Join proposal and review decision for any data-store change;
8. a Publish package that can include only eligible reviewed inputs;
9. the publication destination and a separate release decision.

At the model level, this can be represented as declarations and transitions:

```text
company C
product P
owns(C, P)
commitment R
applies_to(R, P)
requires(R, output=release-note, cadence=monthly)
acceptance(R, evidence-backed, reviewed-inputs-only)
resource_use(R, allowed_resource_set)
authority(role_product_owner, affirm, R)
```

If the contract requires an accountable owner and the product scope is declared
complete, the model derives an unresolved obligation. A question asks for the
owner. The answer proposes an assignment; the authorized person affirms it.
The question response itself does not create authority.

The accepted contract revision then supports a work request and MAKE
preparation. MAKE records a Dispatch referencing that revision. The returned
artifact records bind output hashes and evidence. If the work proposes changes
to a native store, Join receives the exact proposed change set and review
evidence. Publish can derive readiness from accepted review records and
required artifacts, but release remains an explicit decision by its owner.

This path uses shared concepts—identity, typed relation, commitment, authority,
constraint, evidence, and transition—while service packs declare their own
command contracts and projections. The model does not need a special primitive
for “MAKE Dispatch” if Dispatch is a MAKE-owned record kind with defined
relations and transition rules.

## What is derived and what requires a decision

| Result | Derivation or decision? | Why |
|---|---|---|
| Product belongs to company | Affirmed declaration | Ownership is a company fact with an authority source |
| Product has no declared owner | Constraint finding only when scope is complete | An incomplete projection cannot prove absence |
| Ask who owns product | Derived question prompt | A required value is unresolved |
| Assign named owner | Human/authorized agent response plus affirmation | The rule cannot invent responsibility |
| Dispatch is eligible to start | Validation against contract and authority | Eligibility is a check, execution is separate |
| Artifact satisfies declared evidence fields | Assessment result tied to exact artifact version | This is evidence, not factual truth or approval |
| Join proposal is accepted | Native Join review decision | No generic closure rule should approve a data change |
| Edition is ready to build | Derived readiness projection | It can summarize required accepted inputs |
| Edition is released | Explicit Publish authority decision | Readiness does not send, deploy, or publish |

## Candidate primitive sets

### Set A: graph, rules, constraints, authority

This is the candidate in the design pass. Facts are typed relations; rules
derive consequences; constraints identify conditions; authority gates changes.
Commitments, questions, services, and products are compositions of those
elements.

**Strength:** compact and generative; one basis can describe organization,
contracts, and service boundaries.

**Risk:** too much meaning may be pushed into relation names and generic rule
machinery. Provenance, revision, and lifecycle must remain visible.

### Set B: entity, relation, contract, event, view

This gives contracts and events first-class status. Contracts carry intent,
scope, criteria, and links; events change lifecycle; views project state.

**Strength:** closely matches Assemble's working language and makes records
easy for people to recognize.

**Risk:** the basis may become a list of familiar nouns rather than a derivable
system. It needs a separate account of authority and constraints, and contract
may become an over-broad container.

### Set C: actor, resource, action, permission, obligation

This emphasizes organization as allocation of agency and resources. Roles,
services, tasks, assets, rights, and commitments are modeled around actors and
their permitted actions.

**Strength:** strong fit for responsibility, delegation, service ownership,
and work authorization.

**Risk:** it is weaker for epistemic claims, evidence, descriptions, and
non-agent structural relationships unless more primitives are added.

### Set D: question, response, rule, decision

This treats the organization as a guided formation process: questions request
information, responses add candidate facts, rules derive implications, and
decisions affirm changes.

**Strength:** naturally supports Autos setup, company evolution, and the user's
question-first conception.

**Risk:** not every fact originates in a question. External observations,
imports, events, and corrections need first-class representation; otherwise
questions become an artificial wrapper around all records.

## Current assessment

Set A currently has the best chance of being the shared foundation, with
concepts from B and D represented as recognizable compositions and C informing
authority and ownership rules. This is a working hypothesis, not a selection.

The decisive comparison is whether each set can express the example above
without hidden rules, ambiguous absence, or automatic decisions. Set A passes
the expressiveness check on paper, but the following obligations remain:

- define how record identity, revision, time, actor, and provenance attach to
  every declaration;
- define completeness and visibility before deriving missing-value questions;
- define who can activate relation kinds and rules;
- show how rule retirement recomputes derived views;
- distinguish “eligible,” “assessed,” “approved,” “built,” and “released”;
- bound rule evaluation and make the derivation trace inspectable;
- demonstrate export of the affirmed model without exporting the full Log.

## Next design decision

Before choosing notation, build a second worked path that starts from a
company need or capability and produces a product/project, its ownership,
question set, operating contract, and reporting destination. Compare all four
candidate sets against both paths. If Set A cannot represent the second path
without many special cases, revise the basis before drafting a source seed.
