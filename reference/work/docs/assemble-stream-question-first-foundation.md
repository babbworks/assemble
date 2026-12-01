> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Assemble and STREAM: question-first company formation

**Status:** working design hypothesis, 24 November 2026. This note preserves the owner's current direction for further architecture work. It does not authorize a kernel change or implementation.

## Core idea

A company can be modeled as an evolving set of answers to questions. Those answers establish typed declarations, relationships, authority, work contracts, Views and output destinations. Packs seed the questions and the rules that determine which question comes next and what a response may create or change. The Log records responses, decisions and resulting changes; Views project the current company model from that history.

Questions are therefore both a setup interface and a structural mechanism. They can help a creator start from market need, market goal, supply requirement, capability, product idea, service commitment or another recognized point of origin. Different entry paths should converge on reusable concepts rather than create separate company schemas.

## Bootstrap and formative manifest

The kernel must be readable before the Log or an adopted Pack can explain it. A possible design is a deliberately small bootstrap grammar for canonical entries, codebook declarations, typed references and authority. A formative manifest can then use that grammar to declare additional codebooks, question logic and Pack rules.

The formative manifest could describe the questions that define and inspect those same codebooks and rules. This is self-description over a small fixed meta-vocabulary, not an attempt to make the entire kernel depend on questions that cannot yet be read. Its declarations could be checked mechanically for type validity, reference resolution, conflicts and bounded question-flow behavior before adoption.

This boot model remains a hypothesis. The exact minimal fixed vocabulary, the point at which codebook definitions become self-describing, and what belongs in the kernel versus the first seed Pack remain open design questions.

## Question definitions and responses

Keep the reusable question definition distinct from each response:

- A **question definition** has a stable identity, owner, applicability, target kind, response shape, optional relationships to other questions, and declared effects or follow-up logic.
- A **question bank Pack** can contain concrete questions, criteria for generating questions, or both. It also declares who may contribute questions and how proposals are reviewed.
- A **response event** names the question revision, the company/product/project or other target, the actor, and the answer or evidence references.
- A response may produce a candidate declaration or change request. Owner-authorized acceptance records the resulting native declaration; agent suggestions never silently become authority.

Response shape is declared rather than assumed. It may be one answer, an unordered set, an ordered sequence, a ranking, or a nested structure. Relationships among questions—such as prerequisite, follow-up, group, rank, or parent—are optional typed links. A guided tree is one useful View of this graph; the underlying question model should permit multiple starting points, shared questions and reuse without duplicating definitions.

High-volume events should carry references to question and context only when they differ from context already declared by their Pack, task or run. Automated events cite their triggering rule. This preserves the principle that actions answer needs or questions while keeping repeated event context small.

## From answers to a company model

A question flow can progressively create a graph of declarations. For example:

```text
market need
  → audience and unmet need
  → product or service proposition
  → capabilities and dependencies
  → accountable owners and teams
  → operating contracts and lifecycle
  → questions, evidence and review points
  → internal Views and external destinations
  → measures, feedback and revisions
```

Another starting point can begin from a supply requirement or existing capability and reach some of the same nodes from a different direction. The model should let answers converge on shared products, services, responsibilities and contracts. A question tree is a guided route through the model, not necessarily its permanent or only shape.

Example reporting path:

```text
Which products or services exist?
  → What does each need to report?
  → Who is accountable for each report?
  → Who contributes or assists?
  → What information, objectives or evidence belong in it?
  → How often is it due?
  → Is its destination an internal View, generated Artifact, or both?
```

Answers to this path can declare reporting commitments and owners, response requirements, cadence, content contracts and destinations. The report View or generated file is then a projection or Artifact based on those declarations and subsequent events.

## Company and project replication

Replication should be a Pack-building operation with an explicit choice for each selected element: inherit or reuse, specialize, exclude, or recreate. The operation records its source Pack/version and the creator's choices. It should support selective changes to questions, contracts, roles, services, Views and destinations without changing the source company or project.

This extends Pitch's useful company-to-scope behavior: inherit the parent answer when appropriate, specialize only where needed, and make “same as parent” explicit. For Assemble, the underlying graph can support more than one nesting level and non-hierarchical links; the guided interface can still show a comprehensible tree.

## Setup and ongoing modeling

Autos should establish a minimal working seed with a short set of high-value answers, show the proposed declarations and permissions, validate the Pack stack, and let the creator adopt it. It should not require every detailed policy or reporting definition before first use.

After setup, ABC can serve as the ongoing company-modeling surface. People and agents can answer additional questions, propose new questions, refine contracts, and propose changes to the company graph. This makes setup a beginning rather than a one-time form and preserves a natural path from command-line initiation to detailed ongoing modeling.

Question and contract changes remain subject to their owners' permissions. Packs provide defaults and shared patterns; company and project answers provide local declarations; the Log records adoption and change history; Views show the current model and its unanswered or disputed areas.

## Design boundaries to preserve

- Questions may initiate and explain system formation, but the kernel still needs a tiny independent bootstrap grammar.
- Structural graphs can be presented as trees while permitting multiple roots, shared nodes, and cross-links.
- Question definitions, responses, candidate declarations, and accepted declarations are distinct records.
- Ordering, ranking and nesting are declared response semantics, not mandatory fields on every answer.
- Packs can seed questions and question-generation criteria; generated questions and amendments remain reviewable by their declared owner.
- Internal reporting Views and external deliverable Artifacts are distinct destinations, even when one commitment produces both.
- Standards-based Packs are optional overlays. Their source identity, version and applicability are tracked separately from the base company model.
- This direction is not yet a final structural codebook, Pack format, or implementation plan.
