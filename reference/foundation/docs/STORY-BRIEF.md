> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Assemble: from intention to useful, lasting work

Website narrative draft · reviewed 9 November 2026. This is the reader's introduction to the maintained specification. Examples explain the architecture; capability statements are qualified in the final section. Definitions and contracts retain their component owners.

## 1. What Assemble makes possible

A company begins work in many ways: someone asks a question, notices a change, proposes a product, identifies a problem or makes a commitment to a customer. That beginning may be a sentence in a conversation. Completing it can involve people, software, documents, databases, several machines and several rounds of judgment.

Assemble gives that work a continuous identity and an intelligible path. The original intention remains available while it develops into an assignment. The assignment carries its purpose and supporting information to the person or tool doing the work. Results return with evidence and limitations. Reviewed contributions become durable information, software or other outputs that can support more than one product.

The practical benefit is continuity. An operator can see why a task exists, what has actually happened, which decisions remain open and where a result is now used. A teammate can pick up work with its context intact. A useful finding can contribute to a report today and remain discoverable for another purpose later.

Assemble also makes the organization explainable. Its services, terms, interfaces and reconstruction requirements are maintained as structured resources. Those resources describe both how the work system is arranged and how another organization could adopt it. An organization can explain its own purposes and choices alongside the common specification.

Example Organization currently uses this approach for industrial intelligence: regional news, company and sector information, and the development of spatial intelligence products. Those uses provide concrete examples. The underlying relationships among intentions, preparation, execution, review and integration are intended to support other kinds of work.

## 2. How the principal services work together

The system has several responsibilities that cooperate throughout a piece of work. **ABC** describes the organization, its entities, intentions and arrangements. **WORK** coordinates priorities, responsibilities, delivery and continuity. **MAKE** prepares and realizes contributions. These remain relevant as an organization changes its products or providers.

Within MAKE, preparation develops an intention into bounded work. **Dispatch** freezes an assignment so its scope, inputs and expected return are identifiable. Workers perform the assigned activities. **Mach** supplies machine execution and its permission gates; **Workwarrior** supplies scoped operational records and observations. Review interprets the returned material, and **Join** prepares exact, reviewable integration changes.

The diagram shows these responsibilities and their principal relationships. It is an architectural map; availability of a particular adapter is recorded separately.

```mermaid
flowchart TB
    A["ABC: intentions, entities and arrangements"] --> M["MAKE: preparation and Dispatch"]
    W["WORK: priorities, responsibilities and continuity"] -. coordinates .-> M
    IR["Issues and Repos: delivery and source review"] --- W
    M --> E["Execution: workers, Mach and Workwarrior"]
    E --> J["MAKE: returned evidence, review and Join"]
    J --> B["Bay: isolated proposed resulting state"]
    B -->|"separate production promotion"| S["Native service stores: durable assets and records"]
    B -. reviewed draft export .-> P
    S --> X["Explore: internal and public views"]
    S --> P["Publish: selected product and channel outputs"]
    A -. read projection .-> O["Operator: company and work interface"]
    M -. read projection .-> O
    T["Autos: identified code installation"] -. supports .-> M
    T -. supports .-> E
    T -. supports .-> P
```

**Operator** provides a private interface to company structure, work and supported native actions. Its **Operator Index** gathers work-oriented read projections. **Explore** is intended to offer a unified view across databases of assets and entities of interest to different parties, with distinct company-internal and public views. Each view retains the source services' identities, evidence and visibility rules.

**Publish** composes selected, reviewed information into products and presentation channels. **Autos** installs identified code independently of development checkouts. Issues and Repos provide delivery tracking and source review; Example Region currently uses Linear and GitHub for those responsibilities.

These are cooperating capabilities, not a requirement to open every tool for every task. An operator can work through the supported interface while the underlying services preserve identity, history and decision ownership. The [component reference](../build/REFERENCE.md) describes each responsibility in more detail.

## 3. One piece of work moving through the system

Consider an illustrative request: “Explain significant industrial changes in this region during the reporting period, and identify what deserves further investigation.” Regional news is the exercised domain behind this example. The description below does not assign new native IDs or assert that any particular edition has been released.

The operator first preserves the request and develops questions. What counts as an industrial change? Which places belong to the region? Which dates matter? Existing questions and supporting materials can be reused. A Preparation Bundle records the selected questions, framing, desired outcomes and reasons. Commentary stays attached to the version the operator actually saw.

Question review establishes the wording that should guide inquiry. Composition review establishes which questions and materials belong together. Finalization then freezes the relevant snapshots, recipe, reporting bounds, tasks, resources and output requirements into a Dispatch. The worker receives a bounded assignment with its original purpose still visible.

The worker searches, acquires available material, records what sources say and identifies gaps or contradictions. A missing original, unknown publication date or unsuccessful search remains part of the result. The return includes the required artifacts and accountable execution report. Native receipt checks that they belong to the assignment and that the required files and hashes are intact.

The operator can then review the digest as a package and inspect individual candidates. A report may have been executed correctly while some claims still require correction, identity matching or additional support. A reviewer can accept useful contributions, retain qualifications and defer unresolved material. Those decisions make the next proposed changes more precise.

Join turns the eligible contributions into an exact change proposal against a stated baseline. The reviewer can inspect the proposed information changes before authorizing an isolated Bay. That Bay contains a staged resulting state and its lineage. Production promotion remains a separate decision, so a preview can be examined without silently replacing the authoritative store. A reviewed Bay can also supply verified edition drafts before production promotion; preparing that preview grants no public-release authority.

Once deliberately integrated into the appropriate store, information can support several uses. An internal view may expose detailed evidence and outstanding questions. A public view may expose an eligible subset with reviewed qualifications. An edition may select some records for web, PDF or email drafts. Rendering creates an inspectable product; release and delivery retain their own authorization.

| Stage | What becomes available | Main operator decision |
| --- | --- | --- |
| Preparation | Questions, composition and supporting context | Is this the work we intend to commission? |
| Dispatch and execution | Frozen assignment and attributable return | May this execution proceed, and what actually happened? |
| Review | Package assessment and granular candidate decisions | Which contributions are supported and suitable for the next step? |
| Join and Bay | Exact proposed changes and an isolated resulting state | Are these exact changes acceptable against this baseline? |
| Durable storage and views | Traceable assets under their native owners | What is integrated, accessible and appropriate for each audience? |
| Publishing | Selected product drafts and channel outputs | What is ready for release, to whom, and through which channel? |

## 4. Contracts, decisions and lasting information assets

Contracts describe how participants cooperate: what they exchange, what they undertake to provide, how acceptance is assessed and what happens when circumstances change. A useful arrangement can begin in ordinary language and become more structured as the work requires. Its adoption and actual effects remain identifiable decisions.

Technical agreements make particular obligations observable. For this illustrative news assignment, an agreement might require every returned summary to identify its source and explicitly declare unavailable originals. An observation could establish whether that check was met for the exact return. The observation says what was checked and with what limitations.

A human-facing Promise concerns the value the organization hopes to provide. Helping an operator understand meaningful industrial change is a broader outcome than producing a correctly structured return. Technical evidence supports that judgment; relevance, usefulness and unresolved omissions still deserve human consideration. This gives administration and infrastructure a shared language without making them interchangeable.

Different decisions can occur in the same review session while remaining separately recorded. That separation helps the operator understand a result: executed successfully, partly supported, accepted for a particular use, or waiting for a later decision. A reviewer can retain useful, honestly qualified information without presenting every uncertainty as resolved.

Durable information also has a life beyond the job that produced it. A source can support several observations. An observation can contribute to a company profile, a product assessment or a spatial investigation. Later evidence can correct or supersede an interpretation while preserving what was known earlier. Join establishes an integration boundary; the owning store maintains the subsequent record history.

Storage follows those owners. ABC and MAKE retain their native records and writers; other domain services retain theirs. Service Data supplies selected exports, packaging and consistent checkpoints. Its repository is one possible home for those information products. It is not a common writer for every underlying database.

Explore is intended to make relevant assets and entities discoverable across these stores. Its internal and public views can expose different selections and levels of detail while retaining provenance. Operator provides the work-oriented context: why information was gathered, which activity produced it and which decisions are open. Publish assembles deliberate product outputs from eligible material.

## 5. How organizations adopt and extend Assemble

The general specification describes reusable service responsibilities, contracts, approvals, identities, information flows and extension methods. An organization's profile explains what it uses them for and records its choices against an exact baseline version.

Four kinds of local choice are useful to distinguish. **Bindings** choose providers, machines or locations for existing responsibilities. **Use cases** describe the organization's purposes, methods and products. **Extensions** add reusable capabilities or domain-specific adapters. **Deviations** explicitly change a rule or behavior in the general baseline and require a stated reason. A configuration choice can therefore remain an ordinary use of the specification.

Example Region's present profile binds Issues to Linear and Repos to GitHub, records its machine/storage arrangement, and describes regional intelligence and HeavyMap/Industrial Atlas as uses of the system. It also includes the proposed Spatial Work extension. The company profile (`source reference: ../build/EXAMPLE-ORGANIZATION.md`) preserves each choice and its reason; the general baseline remains available independently.

GIS development illustrates why extensions matter. A request to improve a parcel-context service may require software changes, dataset discovery, spatial processing and validation. Its outputs might include a source revision, a candidate layer, a dataset manifest and a validation report. Those contributions need their own schemas and acceptance checks while retaining the common assignment and review lineage.

The proposed Spatial Work approach keeps related paths explicit. Software review examines code changes. Domain review examines spatial artifacts and their evidence. A domain Join adapter would propose baseline-bound data changes and an isolated resulting state. A product depending on both can express that relationship while preserving the different approvals.

Assemble Extension v1 identifies the places an extension must account for: preparation, Dispatch, execution, output and validation contracts, review, Join, storage, operations, views, publishing, compatibility and reconstruction. A local website or publishing adapter declares which types it supports. Unknown required contracts remain visible until an appropriate adapter is supplied and qualified.

Every registered component carries a common specification bundle. The master collects committed versions, composes the architecture and generates reconstruction descriptions. Code installation, external configuration and native state remain distinct. This provides a path toward reproducible adoption while retaining the specific decisions needed to operate safely on a new machine.

## 6. What exists today and what remains architectural intention

The following is an editorial summary of captured evidence as reviewed on 9 November 2026, not a new live-runtime audit. The maintained [coverage account](COVERAGE.md), source provenance (`source reference: ../build/general-provenance.json`) and installed observations (`source reference: ../observations/deb.json`) provide the detailed basis. These states should remain visible when the material becomes a website.

| Capability | Current evidence and limit |
| --- | --- |
| General specification and company profile | Generated textual/JSON working drafts with exact baseline binding and explicit company choices. They are not published standards. |
| Regional news preparation through review and staged Join | Exercised workflow with native lineage and separate decisions. Comprehensive coverage, production promotion and publication must be assessed for each actual case. |
| Independent installed tools | Dated receipts identify deployed code separately from source checkouts. Installation does not establish every optional dependency or workflow. |
| Private Operator Index and exports | Existing projection contracts and captured exports; complete current website coverage and simultaneous-machine interaction require their own evidence. |
| Publish | Reviewed-input verification and draft rendering exist. Distribution and public release remain distinct effects. |
| Explore | Intended aggregated asset/entity discovery with internal and public views. Earlier Records views are predecessors; the complete application remains to be assessed and developed. |
| Assemble Extension v1 and Spatial Work | Specification and design example. Generic non-news return, spatial Join and domain view/publishing adapters remain implementation work. |
| Cloud reconstruction and live distributed operation | Architecture, source profiles and bounded local evidence exist; a full real cloud round trip and comprehensive live cross-host telemetry remain unqualified. |

For a website, these distinctions support a useful reading order: begin with the purpose and system map, follow a piece of work, examine the contract and information model, then explore adoption and extension. The detailed glossary, schemas, commands and responsibility catalogues remain available as reference layers. Public-facing pages can draw on this narrative through an explicitly selected projection that preserves the stated capability limits.
