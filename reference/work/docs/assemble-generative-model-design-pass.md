> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Assemble generative model: design pass

**Status:** design proposal for review, 26 November 2026. This pass tests a
primitive-based approach against Assemble's own architecture and a separate
company example. It does not define a final source syntax, STREAM pack, kernel
change, or implementation contract.

## 1. Design question

Can a compact, STREAM-independent Assemble source model generate both:

1. the organizational and service model needed to operate Assemble; and
2. company-specific ABC contracts that define products, projects, responsibilities,
   reporting, production, review, and destinations?

The model must allow an ABC contract to extend the active organization model
without allowing an ordinary contract to silently rewrite STREAM's foundational
recording or interpretation rules.

## 2. Conclusion

The promising construction is a typed relationship graph plus a small set of
active rules, constraints, authority declarations, and effect contracts. A
company is not a fixed hierarchy or a large object schema. It is an evolving,
scoped set of affirmed declarations. Rules derive views and expose unresolved
requirements. Questions are one reviewable way to ask for missing information;
they are not a separate source of truth.

The source seed can be generated as a compact presentation of that model. Its
meaning should be independent of STREAM's current wire or pack representation.
A versioned adapter can compile the source model into the declarations and
activation records a particular STREAM version supports.

This does not establish a unique mathematically minimal vocabulary. Different
vocabularies may generate equivalent models. The practical target is a small,
comprehensible, auditable basis that avoids duplicating derivable structure and
can be exported and re-instantiated with equivalent affirmed meaning.

## 3. Candidate semantic basis

The following are candidate semantic roles. Some may be encodable through one
generic record form; they are separated here because they carry different
validation and authority obligations.

| Candidate role | Meaning | Required distinction |
|---|---|---|
| Identity and scope | A referenced company, team, product, service, project, person/agent, resource, or boundary | Stable identity and the boundary within which a declaration applies |
| Relation assertion | A typed, directed relationship or attributed value between identified things | Relation type, endpoints, scope, effective status, provenance |
| Rule | A deterministic derivation from affirmed inputs | Rule version, inputs, outputs, activation state, bounded evaluation |
| Constraint | A condition that must hold, should be reviewed, or is not currently decidable | Required/recommended status; failure versus unknown/incomplete |
| Authority | Who can propose, affirm, activate, revoke, or retire a declaration | Actor, action, scope, delegation and evidence |
| Commitment | An intent with output, scope, constraints, acceptance criteria and resource references | Proposed intent versus accepted obligation; revision identity |
| Evidence | Provenance or support for a claim, assessment, or outcome | Authored, observed, measured, estimated, disputed, or absent evidence |
| Transition | A recorded decision or accepted change that alters active model state | Request versus acceptance; effective prefix; external effect versus intent |

An implementation may represent these as a small number of generic typed
records. A **contract** is likely a recognizable composition of identities,
relations, rules, constraints, authority, evidence references, and lifecycle
transitions, rather than a fundamental indivisible object.

Question definitions and question responses are also compositions: a question
definition identifies an unresolved value or decision, applicability, response
shape, owner, and allowed consequence; a response cites the definition revision
and target; an authorized review may then affirm the resulting declaration.

## 4. Formal model to investigate

Let `Σ` be the declared vocabulary of entity kinds, relation kinds, value kinds,
and legal signatures. Let `Fₙ` be the affirmed base facts visible at Log prefix
`n`; `Rₙ` the activated rules; `Cₙ` the active constraints; and `Aₙ` the
authority rules effective at that prefix.

The derived model is a closure:

```text
Mₙ = least { X | Fₙ ⊆ X and X is closed under Rₙ }
```

For a bounded, positive rule subset, least-fixed-point evaluation provides a
constructive account: apply rules to known facts until no new facts follow.
That is a useful candidate semantics for derived relationships and service
projections. Datalog literature also documents the additional complexity of
negation, aggregation, updates, and incremental view maintenance; those should
not be smuggled into a supposedly minimal first rule engine.

Constraints are evaluated against `Mₙ`, `Cₙ`, relevant evidence, and the
declared completeness of the scope. Outcomes should include at least:

- `satisfied`;
- `violated`;
- `unknown` or `incomplete`;
- `not_applicable`.

An absent relation is not automatically false. For example, an active-product
owner requirement can create a question only where the applicable contract
explicitly requires an owner and the scope is sufficiently complete to know the
owner has not been supplied. A question is a finding or request for input, not
an inferred answer.

The transition procedure remains outside pure closure:

1. derive the current model from affirmed facts and active rules;
2. validate a requested transition against constraints and authority;
3. record proposal, refusal, or acceptance in the Log;
4. if accepted, derive the next model at the next effective prefix;
5. if an external action is needed, emit an explicit intent to an executor and
   record its result separately.

This keeps a declaration that an action is permitted distinct from the action
being attempted or completed.

## 5. ABC contracts can extend the organization model

ABC contracts are not limited to specifications of Assemble's own services.
They can express the company's operating and production intentions, including
its products, projects, roles, reporting obligations, output types, review
points, and destinations.

An accepted contract may introduce new scoped relation kinds or rules. For
example, a product contract might add a domain relation such as
`reports_to_market_segment(product, segment)` or a requirement that each
release has an accessibility evidence bundle. These extensions should be
namespaced, versioned, owned, and activated through explicit authority.

The boundary is:

- **Allowed contract extension:** add company/domain terms, constraints,
  questions, views, and workflow rules within a declared namespace and scope.
- **Controlled system extension:** alter the generic semantics of records,
  authority, activation, or rule evaluation only through an explicit
  foundation/kernel upgrade with compatibility and migration rules.

This prevents a local contract from changing the rules by which unrelated
contracts are interpreted. The versioned STREAM adapter may compile supported
extensions; if a target runtime cannot represent one, compilation must identify
the gap rather than silently erase or reinterpret it.

## 6. Two model tests

### A. Assemble models itself

Represent services as scoped capabilities and ownership relationships, not as
special kernel primitives:

```text
Assemble contains ABC, WORK, MAKE, Join, Publish, and AUTOS capabilities.
ABC owns company contracts and contract decisions.
MAKE consumes a frozen contract revision and prepares Dispatches.
Join reviews exact proposed data changes under its review authority.
Publish prepares outputs from eligible reviewed material.
WORK coordinates commitments and records Operations outcomes under separate
contracts.
```

Rules can derive relevant handoffs and views from those declarations. For
example, an active production commitment can require a contract revision; a
Dispatch can be checked against that revision; a returned artifact can be
eligible for a Join proposal or a publication package only when its required
review evidence exists. None of those derivations approves a Join or releases
an edition.

This captures the architectural pattern without hard-coding every service into
the kernel. Service packs can declare their own commands, record families,
authority, and projections.

### B. A small independent company

```text
Company owns Product.
Product has an accountable owner.
Product has a release commitment with output, scope, acceptance criteria,
   and allowed resource references.
Release commitment requires a reviewed change proposal before publication.
Product reports a named summary on a declared cadence to an internal destination.
```

If the product lacks an owner or destination, explicit constraints produce
questions. If the contract is affirmed, the resulting declarations enter the
active model. A future product-specific rule can extend the model without
changing the core vocabulary. The same relationship basis thus expresses both
Assemble's own structure and an organization using Assemble.

## 7. Questions as residuals of the model

Question generation can be treated as the presentation of a declared
unresolved obligation:

```text
required(contract, accountable_owner)
and active(contract)
and complete_scope(contract, owner_assignment)
and missing(contract, accountable_owner)
→ unresolved(contract, accountable_owner)
→ question(owner_assignment_question, contract)
```

The `complete_scope` premise matters: without it, absence may mean the data is
not loaded, not that the organization has no owner. Questions may collect a
single value, unordered set, sequence, ranking, or nested response, as selected
by the question definition. Their response records remain distinct from
accepted organization changes.

This makes multiple initiation routes possible—market need, product idea,
supply requirement, existing capability—while allowing them to converge on
shared product, team, service, commitment, and destination concepts. The
question tree is a navigational view over the model, not the model's only
topology.

## 8. Source seed and export model

Keep four things separate:

1. **Assemble source model:** canonical, compact, STREAM-independent authored
   declarations, rules, constraints, and authority.
2. **STREAM adapter output:** generated declarations/pack(s) for a named STREAM
   version and adapter version.
3. **Instance Log:** full append-only history of proposals, answers, decisions,
   transitions, attempts, and corrections.
4. **Evolved source seed export:** a normalized snapshot of the affirmed active
   Assemble model, plus selected pack dependencies and version/hash metadata.

Export is projection and compilation, not inverse serialization of every Log
record. It should exclude runtime history by default and expose options for
pending proposals, local extensions, private declarations, and external
references. Stable IDs and provenance must survive. An export/import round trip
should reproduce equivalent affirmed structure while preserving the distinction
between defaults, inherited declarations, and local choices.

## 9. Notation candidates

Defer authoring-syntax selection until the semantic model is tested. Candidate
representations:

| Candidate | Useful for | Concern |
|---|---|---|
| Compact line declarations | Human review, stable IDs, diffs, minimal authored surface | Requires a small parser and tightly defined grammar |
| Constrained YAML/TOML records | Familiar syntax and existing parsers | Can expand into nested configuration; syntax can overshadow semantics |
| RDF-like triples/graphs | Neutral relationship graph and multiple serializations | Adds identifiers, conventions, and ecosystem weight; graph statements alone do not supply authority or lifecycle |
| Generated JSON interchange | Tool interoperability | Verbose as canonical authoring format; must not become the semantic source by accident |

The recommendation is not to adopt RDF, SHACL, or Datalog wholesale. Borrow
their separations: abstract model versus serialization; facts versus rules;
validation results versus mutations; and stable semantics versus views.

## 10. Candidate invariants

1. A derived fact cites the active rule revision and supporting affirmed inputs.
2. A proposal is never indistinguishable from an affirmed declaration.
3. A constraint's failure, unknown, incomplete, and not-applicable outcomes
   remain distinct.
4. Each declaration has an owning authority; other services submit changes
   through its contract.
5. An external action is not inferred as completed from a rule or command
   intent.
6. A rule activation is versioned and effective only at its declared Log
   position; prior records retain their former interpretation.
7. Every derivation has declared resource/evaluation limits and deterministic
   results for its defined input scope.
8. A source export states its selected scopes and exclusions; the full Log is
   not implicitly exported.

## 11. Design risks and decisions still open

- Which facts are primitive records, and which are ordinary typed relations?
- Does the initial rule subset allow only positive bounded closure, or also
  explicit negation/aggregates? What are the termination and resource limits?
- How does a model declare that a scope is complete enough for absence to have
  meaning, especially with multiple Logs or partial service projections?
- How are rule retirement and changed constraints recomputed without stale
  derived conclusions?
- How are authority, domain vocabulary, and effect contracts namespaced across
  company, product, team, and service ownership?
- What adapter compatibility promise is needed when STREAM changes its pack or
  relation representation?
- Which source seed declarations are globally reusable and which belong in
  optional packs?
- How much of the evolved model export is selected by default, and how are
  private or pending declarations excluded safely?

These are design questions, not reasons to introduce a large ontology now.
The first implementation-sized model should keep derivation bounded, make
unknown explicit, and leave external effects behind service commands.

## 12. Acceptance checks for the next design slice

Before a parser or seed pack is implemented, a hand-worked specification should
show:

1. Assemble's own service/authority model using only the candidate basis.
2. An independent company with a product, team, contract, reporting duty,
   review condition, and internal destination.
3. At least two initiation routes that converge on shared model concepts.
4. A missing required value producing a question without inventing an answer.
5. A contract extension adding a scoped domain rule without redefining kernel
   semantics.
6. A proposed CMR or model change that remains pending until ABC authority
   affirms it.
7. Derivation provenance and a bounded recomputation after a declaration is
   retired or superseded.
8. A compact source export that can reconstruct the affirmed model and names
   the versions of required packs/adapters.

The source notation is acceptable only if these cases are easy to inspect and
the model remains unambiguous after export/import. No software tests were run
for this design-only pass.

## 13. Research basis and limits

- [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html) informs
  the distinction between an organization/architecture and its description,
  and the use of viewpoints/views. It does not prescribe an organization model
  or a serialization format.
- [W3C RDF 1.1 Concepts](https://www.w3.org/TR/rdf-concepts/) provides a
  standardized graph data-model example. Assemble need not adopt RDF's full
  vocabulary or tool chain.
- [W3C SHACL](https://www.w3.org/TR/shacl/) demonstrates graph validation with
  separate shapes and validation results. It is a precedent for constraint
  checking, not an Assemble authority or approval mechanism.
- Green, Huang, Loo, and Zhou, [“Datalog and Recursive Query Processing”]
  (https://doi.org/10.1561/1900000017), Foundations and Trends in Databases,
  2012, informs rule closure, recursion, incremental maintenance, and the
  additional complexity introduced by negation and aggregation.
- [The Open Group's ArchiMate introduction](https://archimate-community.pages.opengroup.org/workgroups/archimate-101/)
  demonstrates a mature enterprise metamodel with typed elements and legal
  relationships. It is a comparison point, not a proposed mandatory schema.
- STREAM's local foundation, seed, and generative-world-model documents are
  listed in the Stream-related source register and were read as evolving
  proposals, not settled conformance requirements.

These sources support modeling techniques. They do not prove that the proposed
Assemble basis is complete, minimal, or directly executable in current STREAM.
