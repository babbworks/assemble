> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../../../docs/IMPORT-POLICY.md).

# ABC123: versioned organizational contracts

Concept and architecture proposal · 2026-11-03 · LEGACY-367 continuity

State: owner-originated direction and proposed technical interpretation. The owner supports the general integrated Work/Assembly vision; code boundaries remain open. ABC means **Automated Business Contracts**, also named **abc123**. This proposal reframes the previously proposed company CLI as an interface to a common organizational contract language. No CLI, contract registry, authorization service, migration or external integration is implemented by this document. All command examples are hypothetical; no new canonical identities are allocated.

## 1. Thesis

**ABC makes an organization's operating agreements addressable, versioned and actionable, and connects authorized intent to evidence of actual outcomes.**

Work organizes collective purpose, responsibility, decisions and commitments. Assembly develops inquiries, prepares production, qualifies returns and composes useful outcomes. ABC supplies a common language for their interactions with services, business lines, people, agents and providers.

The CLI is a client of that language. A browser, agent tool interface and provider adapter can use the same underlying operations. Compact commands become references to explicit operating agreements and the interactions permitted through them.

The opportunity is a coherent connection among purpose, authority, agreed behavior, production lineage, actual effects and evolutionary change. This is a broader undertaking than command routing. The earlier recommendation of an integrated product remains coherent, while implementation boundaries can follow domain ownership, provider authority and execution requirements.

## 2. Owner-originated conception and interpretation boundaries

The owner supplied this narrative, preserved verbatim:

> A business or collection of businesses can be boild down to the systems it users to operate all processes and the 'lines\' of business that represent its valuable outputs. THe systems overall and the unique lines are all composed of inter-reated microservices that maintain contacts among themselves, with the systems and the lines serving as officiants. Therefore, a new kind of approach to business development that makes space for autoamtion and human originality together, begins by taking systems, lines and services as the starting point for a new kind of operational architecture whose commands and controls are based on a common language that unites all company operators. THese systems, lines and services all evolve, not based on grand planning, but by routine methods for establishing contracts between any two processes that can send and or receive inputs.

Owner-proposed entry modes:

- `ABC 2 B ...`: company tool ABC, service 2, system B, followed by further navigation/interactions.
- `123 C 4 ...`: alternate entry, business line C, service 4, followed by further navigation/interactions.
- `ABC-1-B-3-G-2-D-5-3`: a compact recorded sequence illustrating the wider addressing idea.

Interpretation adopted for analysis: these are service/system-centric and line/service-centric views of one operating model. The first example begins with a service, despite the accompanying phrase "system cli"; this report follows the explicit examples rather than silently swapping their order. Deeper node types and exact lexical grammar remain proposed. The symbols are illustrative owner examples, not registered service numbers or system identities.

The owner proposes organizational versioning and traceability, token-efficient agent operation, applicability to physical actions and incremental evolution through local agreements. Those are design ambitions. Particular claims about compression, universality and reversibility require defined semantics and evidence.

## 3. The foundational concepts

| Concept | Proposed meaning |
| --- | --- |
| Organization/context | The authority and namespace within which definitions, adoption and activity have meaning |
| System | A maintained arrangement for recurring organizational functions, including rules, capabilities and responsibilities |
| Business line | A sustained valuable offering or output stream, with intended beneficiaries and outcome criteria |
| Service | A named capability with operations and responsibilities; its delivery may be human, automated or mixed |
| Contract | A versioned agreement governing participation, inputs, obligations, permitted effects, outputs, evidence and exceptions |
| Officiant | A scoped role responsible for adopting, qualifying or resolving specified aspects of an agreement |
| Provider binding | The selected implementation, credentials boundary and environment fulfilling an operation |
| Occurrence | One business instance, such as a weekly edition, which may involve several service interactions |
| Invocation | One attributable request to perform a particular operation under an adopted contract |
| Attempt | One provider/executor attempt to fulfill an invocation, with explicit duplicate-handling scope |
| Receipt/observation | Evidence of requested, authorized, attempted, completed, partial, refused or uncertain effects and later outcomes |

Work and Assembly are plausible initial systems. Regional intelligence publications and industrial information products are plausible business-line examples. These are conceptual mappings, not new registrations or final decisions about existing profiles.

A shared publishing service could contribute to several lines. A storage capability could support several systems. One capability can have several implementations and several contractual relationships. These relationships need explicit types rather than duplicated identities.

"Microservice" initially describes a bounded capability with a contract. Whether it needs a network process, independent deployment or team is a separate technical decision. Workflows involving people also participate through defined requests, acknowledgments, decisions and returned artifacts.

This is an operational model of the parts the organization chooses to formalize. It should preserve uncertainty, tacit context and accountable judgment rather than claim that company culture or all human value fits a schema.

## 4. A stronger role for systems and lines as officiants

A system can establish general operating requirements. A business line can establish purpose-specific requirements for an output. Both can participate in officiating an interaction.

For example, a publication interaction may combine a system-level rule about external disclosure with a regional line's editorial eligibility, audience and timing requirements. A delivery worker's success cannot settle factual eligibility; an editorial decision cannot prove actual delivery.

Officiating needs concrete scope:

- Who may establish or revise the agreement?
- Who performs the service, requests it and relies on it?
- Who can invoke it under standing delegation?
- Who may accept the result, and for which aspect?
- Who resolves incompatibility or disputed fulfillment?
- Which decisions are required, delegated or already satisfied?

A system name or short command is not permission. An authenticated principal must hold applicable authority, and the selected provider must support the proposed effects. Existing local actor labels do not yet provide company-wide authentication.

A reusable authority model should permit standing mandates, scoped delegation, expiration, revocation and qualified human judgment. It should not require a person to approve every routine operation. Conflicting requirements must be made visible; a narrower contract cannot silently expand rights granted by a governing policy.

The initial root authority can be an explicitly recorded owner-approved configuration. We do not need infinite contracts authorizing the creation of earlier contracts. Changes to this root still require an explicit current adoption process.

## 5. What the operational contract must contain

| Element | What it establishes |
| --- | --- |
| Purpose and applicable scope | Why this interaction exists, who benefits and where the agreement applies |
| Participants and roles | Provider, consumer, operator, adopting authority, reviewers and acceptance responsibility |
| Inputs and semantic assumptions | Schemas, references, units, time/geographic meaning, base revisions and eligibility |
| Allowed interactions/effects | Read, propose, transform, write, publish or other specifically scoped operations |
| Preconditions and obligations | Required state, permissions, deadlines, budgets and duties |
| Output and fulfillment | Returned material, quality/evidence requirements and legitimate incomplete outcomes |
| Acceptance and exception handling | Mechanical tests, judgment, refusal, dispute, escalation and review requirements |
| Execution behavior | Duplicate handling, retries, timeouts, uncertainty, cancellation and applicable compensation |
| Evolution | Compatibility, adoption, effective dates, supersession, retirement and in-flight treatment |

Natural-language purpose and supporting material remain first-class. Some clauses are mechanically testable; others designate an accountable review process. A schema-valid return may still be factually weak or irrelevant. A research contract must permit a documented zero-result outcome within its declared search scope.

An API description can supply an interface part of this contract. Organizational obligations and domain acceptance add meaning beyond request/response shape. [AsyncAPI](https://www.asyncapi.com/docs/concepts/asyncapi-document/structure) provides useful precedent for describing messages, operations, bindings and replies; it does not settle ABC's organizational semantics.

[W3C ODRL](https://www.w3.org/TR/odrl-model/) provides precedent for expressing permissions, prohibitions, duties and constraints around content/services. ABC can learn from these distinctions without adopting a whole policy language as its first dependency.

Do not require a bespoke bilateral document for every possible process pair. Reusable capability contracts, typed ports, scoped adoptions and composition rules should let many interactions share a tested agreement. Some arrangements need multiple participants or reviewers; a pairwise relationship is a useful starting point rather than an absolute limit.

## 6. Definition, adoption, binding and performance are distinct

A generic publication contract can be reusable. A business line adopts a particular revision for specified applicability and dates. Provider bindings select web/email implementations and environments. A particular issue invokes the adopted arrangement. Receipts record what happened; later observations assess whether the intended audience received value.

The conceptual sequence is:

**Definition → scoped adoption → provider binding → authorized invocation → effects/evidence → observed outcome.**

These need not become six compulsory forms or separate services. They are distinct meanings the implementation must preserve.

A revised definition does not silently update every adoption or running occurrence. A proposal can be accepted before required provider provisioning is complete. Its status should then distinguish accepted arrangement from incomplete activation. Existing work may finish under its old terms, be revalidated or be cancelled/replaced through an explicit decision.

Standing adoption can permit numerous bounded occurrences. The execution service records each occurrence and attempt while avoiding a new planning issue for each one.

## 7. Two navigations through one relationship graph

The service/system mode asks: which capability is this, and how is it governed or used in this system?

The business-line/service mode asks: which valuable output are we pursuing, and how does this capability contribute?

A company has shared services, feedback loops and cross-cutting rules. Its underlying model is a graph. A command tree is a chosen navigation through that graph. Both modes can be regular, cascading trees without imposing one organizational hierarchy on everything.

```mermaid
flowchart LR
  V1["ABC: service → system"] --> R["Versioned route resolver"]
  V2["123: line → service"] --> R
  R --> C["Contract identity, adoption and revision"]
  C --> I["Scoped interaction and invocation"]
  I --> E["Receipts, evidence and outcomes"]
```

Routes may converge on one contract where the catalog explicitly declares that relationship. They can also expose different scoped adoptions for the same service. Similar-looking paths do not establish equivalence, and different paths do not necessarily denote different resources.

The examples `ABC 2 B` and `123 C 4` are not asserted to be equivalent. The resolver must explain their actual registered meaning and applicable context. The route used can matter when it selects a business line's adoption or constraints.

## 8. Stable compact addressing under evolution

The condensed sequence is valuable when it is backed by stable meaning. Separate these concepts:

| Concept | Purpose |
| --- | --- |
| Address | A compact route used to find a resource in a navigation view |
| Resource identity | Persistent identity of the underlying service, system, line, contract or adoption |
| Revision | Exact immutable definition or configuration |
| Operation | The kind of permitted interaction |
| Occurrence/invocation/attempt identities | Distinct business-instance, operation-request and provider-attempt references, with declared idempotency scope |
| Receipt | Evidence of actual progress and effects |

Recommended stability rules:

1. Allocate short aliases deliberately; do not derive them from current display order.
2. Adding a sibling does not renumber existing entries.
3. Retired codes retain tombstones; do not recycle them for unrelated meanings.
4. A moved resource retains identity and historical route resolution; prior routes can remain lookup aliases or explanatory redirects where unambiguous. Execution under an old governing context continues only while its scoped adoption remains valid.
5. Route catalogs have revisions and organization namespaces.
6. Historical records retain submitted expression, resolved identity, relevant adoption, contract/catalog revisions, operation, principal and invocation references.
7. Consequential operations bind resolved revisions; ambiguous or stale resolution fails visibly.
8. Splits and mergers use explicit successor/migration relationships.
9. Human names, explanations and semantic aliases accompany compact forms.

The full reference is conceptually organization/context + route/catalog meaning + resource identity + applicable revision + operation. The visible shorthand can stay small when that context is already explicitly bound by a session or prepared plan. Records should preserve the resolved meaning even if the shorthand later moves.

Letters and numbers need not imply immutable types at every depth. The catalog can declare node types and allowed children. This preserves the proposed compact style without forcing every future capability into a single alternating hierarchy.

Short aliases and route catalogs can initially refer to existing canonical identities. They are not a reason to create a competing identity allocator. Existing managed record creation remains at Assembly's front door pending an explicit migration decision.

## 9. Agent-first command interaction

One implementation can expose the owner's two entry names, with `abc123` as the package/tool identity. Exact executable capitalization and installation are later interface decisions. The same parser and action protocol should serve both modes.

Illustrative grammar, not implemented commands:

```text
ABC <service-code> <system-code> [<child-code> ...] describe --json
ABC <service-code> <system-code> [<child-code> ...] plan --operation <operation-code> --input @request.json
ABC <service-code> <system-code> [<child-code> ...] invoke --plan <plan-reference>

123 <line-code> <service-code> [<child-code> ...] describe --json
123 <line-code> <service-code> [<child-code> ...] plan --operation <operation-code> --input @request.json
123 <line-code> <service-code> [<child-code> ...] invoke --plan <plan-reference>

abc123 resolve <compact-address> --json
abc123 discover --under <compact-address> --json
abc123 receipt <invocation-reference> --json
```

Operations can themselves have compact registered codes. The first prototype benefits from readable verbs for debugging and review; both forms can resolve to one typed operation. A condensed address or submitted trace is not automatically an executable shell command. A bare route should default to inspection.

A plan binds exact resources, intended effects, relevant revisions and applicable authority. It is a machine-verifiable proposal, not necessarily a request for human approval. A standing mandate can authorize invocation automatically. Where domain review is required, the plan must cite the applicable decision.

`describe`, `plan` and `invoke` are meta-interactions. The selected business operation is explicit in the plan request and resolution result. Invocation must match the immutable plan's resource, operation, adoption, provider/environment and intended effects. Current authority and relevant preconditions are revalidated before effects; a material change requires visible revalidation or a new plan. Earlier approval does not reserve rights that have since been revoked.

Agent discovery should return only the relevant permitted subtree: readable meaning, schemas, allowed operations, constraints, valid next steps and current revisions. Unknown operations and ambiguous paths must produce structured errors rather than guesses. Inputs should be structured values/file references, not shell-concatenated prose.

CLI, browser and agent-tool interfaces share these semantics. A UI can show human names while displaying the compact address as a reproducible reference.

## 10. Efficiency: compact execution with inspectable meaning

The short forms can reduce repeated wording in commands and logs. Actual token savings depend on model tokenization, separators, discovery, error rates and context reuse. No benchmark has established a savings percentage for this proposal.

The stronger optimization is **compact reference + scoped discovery + pinned reusable context**. A prepared assignment can refer to exact established rules and supports instead of restating them each time. A client can retain a verified relevant catalog slice, refresh changed definitions and fetch details on demand. Content access still follows permissions.

Benchmark total task cost: discovery plus planning plus calls plus validation and repair, as well as raw encoded command size. Compare readable semantic routes and compact routes on the same tasks and tokenizer. A short expression that causes repeated lookup or wrong-service invocation can cost more overall.

This aligns directly with Assembly's context compaction problem. Preparation should select the smallest adequate, attributable support set. Contract requirements, reference selection and feedback can evolve without bloating every Dispatch into the company's entire knowledge base.

## 11. Organizational versioning: four related layers

| Layer | Meaning |
| --- | --- |
| Operating configuration | Adopted definitions, contractual relationships, responsibility, policies and bindings |
| Activity history | Actual requests, decisions, attempts, effects, evidence and corrections |
| Reconstructed view | What was known or regarded as effective at a selected point |
| Proposed future | A candidate arrangement, simulation, experiment or planned adoption |

Configuration is branchable, comparable and adoptable. Activity is an accumulating history of observations and accountable corrections. A reconstructed view can combine both without initiating new external actions. Proposed futures retain their assumptions and have no adopted authority until accepted.

An organizational checkpoint could reference participating contract/service revisions, applicable adoptions, authorities, provider bindings, effective dates, migration expectations and decisions. It should point to project repositories and domain stores rather than absorb all their content.

Different lines and systems can evolve independently. A company checkpoint can compose their accepted configuration references. There is no need for a global company commit or cross-provider transaction for every change. Concurrent activity has causal relationships; a timestamp alone does not establish a reliable total order.

Distinguish when a rule was adopted or became effective from when the organization learned a fact or observed an external effect. A later correction can improve today's interpretation without rewriting what was known when an earlier decision was taken.

## 12. The Git analogy as an engineering target

Git's content-addressed objects and references provide a useful model for precise identity and history. The analogy should inform ABC's semantics as much as its compact command surface. [Git's object model](https://git-scm.com/book/en/v2/Git-Internals-Git-Objects) is the primary reference for that comparison.

| Proposed ABC operation | Meaning |
| --- | --- |
| Diff | Explain changes in terms, responsibilities, effects and applicability |
| Branch | Develop an alternative operating arrangement without adopting it |
| Validate | Check compatibility, authority, obligations and activation requirements |
| Adopt | Make a qualified configuration effective within an authorized scope |
| Trace | Explain how a purpose and authority led to outputs and observed effects |
| Reconstruct | Rebuild a historical view using retained configuration and evidence |
| Simulate | Test a proposed arrangement against declared inputs and assumptions |
| Recompute | Produce new derived output from pinned inputs |
| Repeat | Start a new authorized occurrence |
| Retry | Attempt the same occurrence again under duplicate-handling rules |
| Re-adopt | Establish an older arrangement for future activity under current validation |
| Compensate | Take a new authorized action intended to remedy a prior effect |

An organizational merge requires more than a text merge: qualified authority, compatible interfaces, available provider capabilities, treatment of running work, open obligations, effective time and activation all matter. Two individually valid changes can conflict when composed.

The most defensible versioning promise is: **reconstruct the organization's recorded operating arrangements and activity, and change future arrangements through traceable authorized revisions.**

A previous configuration cannot grant rights revoked today. Current invocation and disclosure authority still applies when replaying or re-adopting history.

## 13. Replay, correction and the external world

A sent email remains sent after a configuration reversion. A code revert can require a schema/data migration. A publication correction creates another editorial/delivery action. Some physical effects persist. Each operation therefore declares duplicate handling, applicable recovery and limits.

Historical reconstruction should use recorded results. Calling an LLM or retrieving a website again is a new computation or observation, potentially with different output. Exact computational replay needs retained inputs, compatible code/environment and captured nondeterministic results; ABC should state the available guarantee.

Temporal's replay model is a useful precedent: workflow reconstruction consumes recorded activity results instead of redoing external activity. This does not imply that ABC must implement or adopt Temporal. [Temporal's workflow/replay explanation](https://docs.temporal.io/workflows) supports the distinction.

A provider may complete an action while its response is lost. Record uncertainty and reconcile using stable request/provider references before retrying. A local event journal alone does not ensure exactly-once external effects. A multi-provider action can be partially complete, and compensation can itself fail. The business occurrence, authenticated operation request and provider attempts retain distinct identities. Duplicate suppression must name its scope so two attempts are not confused with two deliberately requested occurrences.

Suppose a published metric later proves misleading. Preserve original inputs, method, what was known at acceptance, later evidence, revised calculation, supersession decision and channel-specific correction outcomes. The ability to explain and correct is a core organizational versioning feature.

## 14. Work, Assembly, ABC and Mach

| Part | Continuing responsibility |
| --- | --- |
| ABC | Common contract language, resolution/version binding, accountable action protocol and interoperability semantics |
| Work | Purpose, commitments, responsibility, organizational decisions, coordination and authorized public/private representations |
| Assembly | Inquiry development, preparation, acquisition/creation, substantive qualification, integration and product composition |
| Mach | Agreed machine/agent execution capabilities and authoritative run evidence |
| Provider/domain adapters | Actual GitHub/Linear/storage/delivery operations and domain-specific data/code semantics |

ABC expresses the relationship between these parts. It need not become another all-purpose workflow product or new competing organizational record store. Existing exact-action/review/receipt practices can supply much of the initial infrastructure.

The public/private role model remains intact. The original 66 roles become traceable responsibilities to be implemented through specific contracts and views. Public GitHub projections, private Linear planning and private team documents retain their audiences and authorities. A shared contract protocol does not require public access to company policies, payloads or activity histories.

The dependency register becomes a richer contract-and-authority map: provider/consumer, capability, input/output contract, adoption/revision, officiant/acceptance responsibility, policy constraints, selected binding, evidence, failure behavior and compatibility. Generated matrix views can keep logical dependencies, provider availability and delivery blockers separate.

The earlier `na` company-front-door proposal is reframed by ABC. Existing research/core commands remain compatibility interfaces while mappings and migration are designed. Do not install launchers, change timers, rename canonical records or move data merely to adopt the new vocabulary. Final Mach integration remains pending its owning work.

## 15. How separately to implement the parts

Product identity, domain ownership, repository organization, storage authority and deployment topology are separate choices. ABC makes common interaction semantics possible without deciding them all now.

A plausible initial layout has a small shared contract/resolution library or module, a Work domain, existing Assembly domain controls, domain adapters and provider/execution bindings. Existing repositories and data stores retain authority. Shared code emerges from a working slice rather than a new framework written in isolation.

Separate workers or runtimes can be appropriate immediately for research/build inputs versus organizational writes. A service reading untrusted material must not inherit unrelated repository or planning credentials. Runtime capability and authenticated policy checks enforce accepted authority. Knowing a compact route does not establish it.

The current implementation's single-root writer lock and actor strings are a local prototype foundation, not verified distributed concurrency or multi-user identity. Early implementation can explicitly retain a single managed writer while recording the contract semantics. Broader guarantees require additional work and tests.

ABC's protocol can later support separate Work/Assembly packages if adoption or ownership justifies it. The common language should permit bounded local activity and asynchronous receipts; continuous central availability need not be required for every delegated action. Offline delegation must declare freshness/lease limits and deny effects outside them. Disconnected execution cannot simultaneously guarantee immediate central revocation; that limitation must be explicit.

## 16. Human originality and incremental organizational evolution

Humans originate purposes, interpret ambiguity, judge quality, propose distinctions and negotiate tradeoffs. Agents can help discover implications, draft terms, test compatibility and prepare changes. Both need usable routes into proposing an agreement before every detail is known.

The useful pattern is:

**Original intent → developed proposal → commentary and evidence → adopted scope → bounded activity → qualified results → proposed improvement.**

Assembly's question development and Preparation Bundles already exemplify this. One direction expands a simple inquiry; another decomposes a messy prompt. ABC can capture how a prepared assignment becomes an adopted agreement and how its results improve later practice.

A contract may explicitly authorize exploration within budgets and require human selection or interpretation. Novel output need not be predetermined. One-off comments remain scoped input until someone adopts them as a reusable rule. Repeated success can substantiate a proposed standard; recurring failures can motivate revision.

This supports growth through local agreements. A new service relationship can be introduced and tested without requiring a completed grand organizational model. Standards/templates reduce repeated work while preserving contextual terms.

## 17. The first complete demonstration

Use the regional intelligence/publication line as the initial case, preserving WNY/Syracuse/Onondaga scope and other current domain rules through existing configuration rather than hard-coding them into ABC.

1. Identify an existing production relationship and its actual owners/authority.
2. Draft its contract using current Assembly behavior and known limitations.
3. Give the two navigation modes declared routes to the appropriate service participation/adoption, using managed identity mechanisms.
4. Prepare one occurrence with exact question/support/time framing, expected returns and budget.
5. Invoke through existing execution/intake boundaries and retain independent review/Join decisions.
6. Compose an edition from eligible outputs; delivery remains simulated or explicitly pending until the real authorized adapter exists.
7. Introduce a contract revision and show its effect on the next occurrence and any running work.
8. Demonstrate an uncertain or partial provider outcome using a labeled test fixture and recovery behavior.
9. Trace a substantiated schema improvement into Work and a prospective software-production contract.

The prototype can begin locally without the organizational App/token. External configuration/sync still awaits credentials; actual publication and Mach changes remain separately governed. A test receipt must never be presented as a real delivery.

A later software slice can bind accepted requirements, source revision, patch/test evidence and target-specific deployment observations. Current Assembly `release` only authorizes staged-Bay work; code deployment and general product delivery are prospective.

Acceptance demonstrations:

- Both entry modes resolve the intended identities/adoptions without duplicate editable truth.
- Old expressions remain explainable after a navigation move or retirement.
- An invocation identifies exact terms, inputs, context and authority.
- Stale or ambiguous mappings do not silently act.
- Changed policy does not rewrite earlier occurrences or bypass current authority.
- History inspection/reconstruction initiates no external effects.
- Retry does not knowingly duplicate a completed effect; uncertainty is reconciled explicitly.
- Partial completion is visible and recoverable, with honest guarantees.
- A human can inspect meaning without memorizing codes.
- A second line reuses a capability without copying its entire implementation.
- One real production weakness motivates a better agreement and measurable improvement.

## 18. Global relevance and the innovation thesis

Established ingredients include interface contracts, policy models, workflow engines, provenance, configuration management and version control. This analysis is not an exhaustive prior-art or novelty assessment. Neither naming nor compact syntax establishes an unprecedented invention.

The substantial thesis is the coherent combination: discoverable operating agreements, organizational authority, agent/human interaction, domain-qualified production, versioned adoption and observed effects. Demonstrating that combination on real work would justify stronger claims than a new command tree alone.

A generally applicable core should carry no mandatory Example Region, regional, editorial or GitHub-specific semantics. Organizations supply their own systems, lines, domain profiles and provider bindings. Contract references are namespaced; the same short code can mean different things in different organizations without accidental collision.

A portable model could let organizations establish compatible boundary agreements while retaining different internal tools and operating models. Public contract specifications, examples and conformance tests could support that interoperability. Private definitions and activity would remain private according to each authority.

Physical execution is a further domain with its own evidence and effect constraints. The present research, publishing and software cases are already consequential enough to establish ABC's authority and recovery model without designing a robotics platform.

## 19. Recommended next specification work

Proceed with a small normative concept/interaction specification before building a large symbolic tree:

1. Define system, line, service, contract, adoption, officiant, binding, invocation and receipt precisely.
2. Specify compact routing, namespace/revision resolution, stable aliases and retirement behavior.
3. Specify operation discovery, plans, invocation authority and result/error semantics.
4. Define organizational configuration versions, adoption, history and distinct replay/recovery operations.
5. Map one real Work/Assembly interaction and the preserved role baseline to this model.
6. Implement and test the smallest end-to-end vertical slice with existing domain authorities.
7. Measure quality, operator comprehension, recovery and total agent cost before generalizing.

A future reusable ABC contract-design skill can encode this routine after the first slice establishes it: discover actual authority, draft terms, compare existing behavior, preview effects, validate/adopt, execute, reconcile and propose evidence-backed improvements. Creating that skill is a later implementation task through its owning workflow.

## 20. Sources, status and preservation

Owner source: the 2026-11-03 ABC/123 submission, including its narrative and examples. Earlier Work/Assembly analysis, original 66-role reference, Assembly design/local pipeline/preparation documents and current CLI/workspace proposal supply the internal baseline. Three parallel read-only analyses examined identity/navigation, organizational versioning and conceptual differentiation.

Primary external sources checked 2026-11-03:

- [Git object model](https://git-scm.com/book/en/v2/Git-Internals-Git-Objects): content identity and version-control analogy.
- [AsyncAPI document structure](https://www.asyncapi.com/docs/concepts/asyncapi-document/structure): message/operation/binding interface descriptions.
- [W3C ODRL](https://www.w3.org/TR/odrl-model/): permission, prohibition, duty and constraints.
- [Temporal workflows](https://docs.temporal.io/workflows): definition/execution distinction and replay using recorded results.
- [W3C PROV-DM](https://www.w3.org/TR/prov-dm/): entities, activities, agents and derivation as provenance concepts.

These inform individual distinctions; they do not endorse ABC or establish the originality of the proposed synthesis. Provenance references do not establish factual correctness by themselves.

This document creates no new managed identities, changes no code or runtime behavior, and authorizes no external action. The original 66-role Markdown/CSV/manifest remain frozen. Earlier architecture analyses remain historical proposals with a dated pointer to this reframing.

Process finding: stabilize the meaning behind compact expressions before optimizing their spelling. Preserve definition/adoption/binding/invocation/effect distinctions and current authority during history reconstruction. Product integration can coexist with explicit code, credential and domain boundaries.
