> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Assemble and STREAM generative design synthesis

**Date:** 29 November 2026

**Status:** dated synthesis of current design work; proposal for owner review,
not an implementation contract.

## Purpose

This document gathers the recent WORK-side design activity on how Assemble
could emerge from STREAM as its recording and interpretation substrate. It
connects the question-first formation idea, the candidate generative model, the
worked lifecycle example, and the research sources. The purpose is to give the
next design or implementation pass one place to understand what has been
proposed, what remains uncertain, and what should be demonstrated next.

## Direction so far

The aim is to define Assemble in a compact source model whose meaning does not
depend on STREAM's current exact record or pack representation. A versioned
adapter would translate that source model into the declarations and activation
records supported by a selected STREAM version. STREAM changes may require
adapter or resource updates while the Assemble source vocabulary remains
stable where its meaning is unchanged.

Assemble itself is both a system architecture and a way to model a company's
own work. Its services provide capabilities and authority boundaries. ABC
expresses company intentions and contracts, including contracts for products,
projects, reporting, operations, and outputs that are not limited to
Assemble's built-in services. Accepted contracts may extend the active company
model with scoped terms, rules, questions, views, and constraints.

The leading generative hypothesis is that a small typed relationship model,
combined with rules, constraints, authority, evidence, and recorded
transitions, can express both Assemble and the companies that use it. This is
not yet a final codebook or a proof of a unique minimum. The goal is a compact,
inspectable basis that avoids hard-coding each service or organization type as
a separate foundational primitive.

## Candidate model

The candidate model distinguishes:

- **Identity and scope:** which company, team, product, service, project,
  actor, resource, or boundary a declaration concerns.
- **Typed relations and claims:** affirmed links or attributed values between
  identified things.
- **Rules:** deterministic derivations from affirmed facts.
- **Constraints:** requirements or checks whose result may be satisfied,
  violated, unknown/incomplete, or not applicable.
- **Authority:** which actors may propose, affirm, activate, revoke, or retire
  a declaration within a stated scope.
- **Commitments:** intended outputs, scope, constraints, acceptance criteria,
  cadence, and permitted resource references.
- **Evidence and transitions:** provenance and the recorded decisions or
  changes that alter the active model.

These are semantic roles, not necessarily seven distinct wire primitives.
Contracts, questions, services, and many company structures can be composed
from the same small forms. A question can be generated when an explicit
constraint leaves a required value unresolved. The resulting answer proposes
a declaration; an authorized decision affirms it. Missing data alone does not
prove a negative fact, and a generated prompt does not decide its answer.

For bounded positive rules, the candidate derived model is the least closure
of affirmed facts under activated rules. Constraints assess that derived model
against their declared scope and evidence. Proposed changes are checked against
authority and constraints, recorded as proposal/refusal/acceptance, and only
then affect the next active model prefix. External actions remain explicit
commands with separately recorded outcomes.

## Authority and extension boundary

ABC contracts may add company or domain meaning under explicit ownership and
scope. A product contract, for example, could add a release evidence condition
or a reporting relationship. This lets the model grow with the company.

Changing generic record semantics, authority evaluation, activation, or the
rule engine is a foundation-level change. It requires a separately versioned
and governed extension or kernel change. A company contract cannot silently
change how unrelated contracts or records are interpreted. A STREAM adapter
must flag source concepts it cannot safely translate.

Service boundaries remain meaningful even if services share one or more
STREAM Logs. Each service owns its capability, commands, validation, record
meanings, and authority; its rebuildable projections can be materialized as
scoped caches. The Log topology—unified, distributed, or hybrid—is a separate
choice from semantic ownership.

## Worked production path

The worked example models a monthly product release note:

1. The company affirms a product and its ownership relationship.
2. ABC records a versioned commitment with output, scope, acceptance criteria,
   cadence, and allowed resource references.
3. A constraint identifies a missing accountable owner only if the relevant
   scope is complete; the model raises a question, not an assignment.
4. An authorized decision affirms the owner and contract revision.
5. MAKE prepares a Dispatch against that exact revision and records its
   outcome and artifacts.
6. Join receives an exact change proposal and records the native review
   decision.
7. Publish derives build readiness from eligible reviewed inputs; release
   remains a separate decision.

This exercises Assemble's own capabilities without making each service a
kernel primitive. The same model basis should also express a small independent
company with a product, team, reporting duty, contract, review condition, and
internal destination.

## Competing primitive approaches

Four sets have been compared:

1. **Graph, rules, constraints, authority:** the current leading hypothesis;
   contracts and questions are compositions.
2. **Entity, relation, contract, event, view:** recognizable to operators, but
   risks listing familiar nouns without a generative semantics.
3. **Actor, resource, action, permission, obligation:** strong for delegation
   and responsibility, but weaker for claims, evidence, and non-agent
   relationships unless expanded.
4. **Question, response, rule, decision:** strong for Autos setup and model
   evolution, but not all facts originate from questions; observations,
   imports, events, and corrections also need representation.

The first set currently appears most reusable, with contracts and questions as
compositions and actor/permission concepts informing authority. It has not yet
passed the second company-formation path or the unresolved lifecycle and
completeness cases.

## Source seed and evolved model export

Keep these artifacts distinct:

1. **Assemble source model:** compact STREAM-independent authored semantics and
   seed declarations.
2. **Adapter output:** generated STREAM resources for a named target version.
3. **Instance Log:** full history of questions, answers, proposals, decisions,
   attempts, and corrections.
4. **Evolved source seed:** a normalized export of the affirmed active company
   model, with selected dependencies, stable IDs, provenance, and version/hash
   information.

Export should project the affirmed model; it should not reverse-serialize the
entire Log. Options can select local extensions, pending proposals, private
declarations, and external references. Import/export acceptance means
re-instantiating an equivalent affirmed structure while retaining distinctions
between defaults, inherited declarations, and local choices.

The authoring syntax remains open. Compact line declarations, constrained
YAML/TOML, or a graph-oriented notation can be compared after the semantics are
tested. JSON may be generated for tool interchange without becoming the
canonical source.

## Research and design references

The [source register](assemble-stream-source-register.csv) records standards,
research, and project sources. The current design draws on:

- ISO/IEC/IEEE 42010 for separating an entity's architecture from its
  description and for viewpoints and views.
- RDF as a standardized example of a syntax-independent typed graph model.
- SHACL as an example of expressing constraints separately from data and
  returning validation findings without mutating the validated graphs.
- Datalog research for least-fixed-point derivation and the additional costs
  of recursion, negation, aggregation, and incremental maintenance.
- ArchiMate as a comparison for a typed enterprise metamodel with constrained
  legal relationships, not as a vocabulary to adopt wholesale.
- STREAM's local foundation, seed, and generative-world-model notes, treated
  as evolving proposals rather than settled requirements.

These sources inform techniques; they do not prove that the Assemble basis is
complete, minimal, or executable in current STREAM.

## Open design questions

- Which record identity, actor, time, scope, revision, and evidence fields are
  universal and which are relation-specific?
- How does a model declare a scope complete enough for absence to matter,
  especially across partial service projections or distributed Logs?
- What bounded rule subset gives useful derivation while keeping termination,
  resource use, and explanation tractable?
- How are derived views recomputed when a fact, rule, contract, or authority is
  retired or superseded?
- How are extension vocabularies owned and composed across company, product,
  team, and service scopes?
- What compatibility behavior does the adapter guarantee as STREAM evolves?
- What is the compact but human-reviewable canonical source notation?
- Which parts of an evolved model export by default, and how are private or
  pending items excluded?

## Next design work

The next useful exercise starts from a company need or capability and derives
a product or project, its ownership, question set, operating contract, and
reporting destination. Compare that path against all four primitive sets.
Then hand-work rule activation and retirement, incomplete scopes, CMR review,
and evolved-model export. Only after those cases are clear should we choose a
canonical source syntax or prototype the STREAM adapter.

## Detailed companion documents

- [Question-first company formation](assemble-stream-question-first-foundation.md)
- [Generative model design pass](assemble-generative-model-design-pass.md)
- [Worked example and primitive alternatives](assemble-generative-model-worked-example.md)
- [Standards and research source register](assemble-stream-source-register.csv)
