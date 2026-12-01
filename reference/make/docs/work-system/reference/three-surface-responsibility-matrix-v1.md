> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../../../docs/IMPORT-POLICY.md).

# GitHub / Linear / private documentation responsibility matrix — original reference v1

Recorded: 2026-11-02. Tracking: LEGACY-367. Source: the complete six role-group tables in this conversation, before the universal working-system implementation. The table wording below is preserved as the reference baseline. It describes a proposed operating model, not a claim that its integrations exist or that every allocation is an adopted owner decision. Future interpretation, implementation and corrections belong in separate documents and coverage records; do not silently rewrite this baseline.

**Historical authority note (owner decision 2026-11-21):** the Linear column
below is a preserved proposal, not current task ownership. WORK/Tasktivity and
repo-owned registers are authoritative; Linear is an optional adapter and no
ticket, account or quota is required.

Private documentation is a function: it may live in private Linear documents or an approved private repository. Runtime Assembly and research records keep their existing authorities. The descriptive reference keys in the companion CSV are document anchors, not canonical Assembly identities.

For product direction and architecture:

| Role | GitHub — public | Linear — private | Private team documentation |
|---|---|---|---|
| **Product purpose and scope** | Approved product specification, intended users and boundaries | Work required to develop or revise the product | Exploratory thinking, business context and unpublished positioning |
| **Prospective capabilities** | Clearly labelled proposals and planned capabilities | Prioritization, investigation and implementation tasks | Early concepts, alternatives and unresolved questions |
| **Capability inventory** | Public capability definitions, readiness and supporting evidence | Issues implementing or improving each capability | Internal limitations, exceptions and unpublished assessments |
| **Architecture overview** | Approved component boundaries and relationships | Architecture changes and their delivery dependencies | Alternative designs, trade-offs and sensitive implementation context |
| **Component/service register** | Responsibilities, ownership roles, repository locations and deployment classification | Work assigned to each component | Private deployment locations, provider arrangements and operating details |
| **Microservices dependency matrix** | Publishable dependencies between components, including dependency type and contract | Work blockers arising from missing components or contracts | Sensitive dependencies and internal operational constraints |
| **Capability-to-service matrix** | Which components collectively deliver each capability | Coordinated implementation work across those components | Analysis of gaps and alternative arrangements |
| **Contract specifications** | Versioned inputs, outputs, schemas, compatibility and failure behavior | Contract implementation, adoption and migration tasks | Private integration agreements and unpublished experiments |
| **Decision register** | Approved public decisions and their publishable rationale | Decisions awaiting resolution and resulting work | Complete deliberation, owner decisions and confidential rationale |
| **Taxonomies and terminology** | Approved vocabulary, definitions and schema documentation | Proposed additions, corrections and adoption work | Working classifications and examples awaiting validation |

For roadmap planning and delivery coordination:

| Role | GitHub — public | Linear — private | Private team documentation |
|---|---|---|---|
| **Prototype roadmap** | Public increments, outcomes, dependencies and declared delivery windows | Authoritative delivery sequence and current commitments | Scenario planning, capacity assumptions and contingency options |
| **Project milestones** | Public checkpoints and completion criteria | Milestone ownership, scope and progress | Internal preparation notes and risks |
| **Feature breakdown** | Publishable parent issues and sub-issues | Detailed work decomposition, including private tasks | Explanation of difficult or unusual breakdowns |
| **Backlog** | Selected public work and community requests | Complete operational backlog | Ideas that are not yet sufficiently defined to become work |
| **Priorities** | Approved public priority representation | Authoritative prioritization and changes | Reasons involving business circumstances or private dependencies |
| **Assignments** | Approved public assignees and contributors | Authoritative work ownership and delegation | Responsibilities, onboarding and coverage arrangements |
| **Delivery dates** | Mirrored public windows, labelled as proposed, forecast or committed | Authoritative dates and changes to commitments | Estimation assumptions and negotiation history |
| **Cycles and iterations** | Optional public iteration views | Active execution planning and allocation | Capacity planning and lessons about estimation |
| **Work status** | Selected status representation linked to implementation evidence | Authoritative delivery state | Explanations of exceptional circumstances |
| **Readiness** | Distinct capability states: proposed, specified, implemented, tested and operational | Work needed to advance readiness | Internal adoption criteria and limitations |
| **Blockers** | Public blocking relationships and prerequisite capabilities | Complete blocker tracking, including private dependencies | Detailed causes, options and escalation context |
| **Acceptance criteria** | Publishable criteria attached to issues, specifications and PRs | Authoritative work acceptance and outstanding conditions | Internal review guidance and sensitive examples |

For engineering, quality and implementation evidence:

| Role | GitHub — public | Linear — private | Private team documentation |
|---|---|---|---|
| **Source code** | Versioned public implementation | Work that changes the implementation | Private prototypes or implementation notes where appropriate |
| **Branches and pull requests** | Proposed changes, reviewable diffs and merge history | Linked work, scope and delivery coordination | Supporting analysis that should remain internal |
| **Code review** | Public review comments and requested changes | Tracking unresolved review work | Private architectural or organizational concerns |
| **Automated tests** | Tests, CI results and reproducible public fixtures | Test-development tasks and defects | Sensitive fixtures, private scenarios and manual testing notes |
| **Contract verification** | Compatibility fixtures and conformance results | Failed integrations and remediation work | Private counterpart details and diagnostic evidence |
| **Research harness evaluation** | Publishable case definitions, methods and results | Evaluation campaigns and improvement tasks | Full internal case sets, unpublished results and analysis |
| **Implementation evidence** | Commit, PR, test and release references supporting capability claims | Acceptance links and remaining work | Evidence that cannot be published, with a clear description of its limits |
| **Defects and regressions** | Reproducible public bugs and fixes | Complete triage, prioritization and assignment | Confidential incident detail or private reproduction material |
| **Compatibility and migration** | Supported versions, migration instructions and deprecation notices | Migration execution and adoption tracking | Environment-specific migration and rollback plans |
| **Documentation quality** | Link checks, schema checks and generated-document freshness checks | Documentation defects and reconciliation tasks | Editorial conventions and internal audits |
| **Agent implementation guidance** | Public contribution rules and reusable repo-local procedures | Agent assignments, scope and completion criteria | Private working conventions, access instructions and handoff context |

For operations and the Assembly workflow itself:

| Role | GitHub — public | Linear — private | Private team documentation |
|---|---|---|---|
| **Question-development methods** | Approved methods, contracts and public examples | Development and evaluation of the engine | Working examples, operator feedback and private inquiry context |
| **Preparation and Dispatch methods** | Code, schemas, documented behavior and public fixtures | Improvements to preparation and dispatch capabilities | Operating procedures and private regional planning context |
| **Digest and Join methods** | Contracts, review semantics and implementation | Development defects and integration work | Review guidance, exceptions and sensitive examples |
| **Actual research records** | Approved public examples or published outputs | References to development or operational work | Procedures and pointers to the authoritative research stores |
| **Operational schedules** | Publishable scheduling behavior and configuration schemas | Schedule-change work and ownership | Actual operating calendars, machine arrangements and exceptions |
| **Provider and machine integration** | Public adapter contracts and supported capabilities | Integration tasks and unresolved dependencies | Machine bindings, provider arrangements and access requirements |
| **Runbooks** | Publishable installation and general troubleshooting guidance | Runbook improvements and operational follow-up | Environment-specific operation, recovery and escalation procedures |
| **Monitoring and performance** | Publishable benchmarks and capability limitations | Performance investigations and remediation | Detailed costs, capacity, operational telemetry and private incidents |
| **Backup and recovery** | Supported backup/recovery behavior and public tests | Reliability improvements and recovery exercises | Actual backup locations, retention and restoration procedures |
| **Access and permissions** | Public contribution and access expectations | Access-related work and approvals | Internal role definitions and access policy; credential references only |
| **Operational incidents** | Approved public incident notices or lessons | Incident coordination and corrective work | Complete incident record, diagnostics and sensitive consequences |

**Assembly and the research stores remain authoritative for their own runtime records:** questions, bundles, Dispatches, evidence, reviews, Join decisions and accepted data. Project-management tools hold references and development work around those records.

For public communication, contribution and releases:

| Role | GitHub — public | Linear — private | Private team documentation |
|---|---|---|---|
| **Public feature requests** | Original community submission and public response | Triage, prioritization and implementation coordination | Internal evaluation and business considerations |
| **Public design discussion** | Publishable proposals, questions and community feedback | Accepted follow-up work and decisions needed | Internal deliberation and unpublished alternatives |
| **Contributor onboarding** | Contribution guide, setup instructions and suitable work | Maintainer coordination and assignments | Internal onboarding and responsibilities |
| **Public progress updates** | Approved summaries generated from current project records | Authoritative delivery facts and milestone updates | Internal narrative, risks and context |
| **Software releases** | Tagged versions, release notes, compatibility and known limitations | Release scope, acceptance and remaining work | Release preparation and private operational instructions |
| **Public documentation site** | Generated presentation of approved repository documentation | Documentation work and feedback | Private documentation remains in its approved internal home |
| **Published regional outputs** | Links or appropriate public exports where relevant | Development work supporting publication | Editorial procedures and unpublished planning; actual content remains in its publishing system |
| **Historical checkpoints** | Public versions of specifications, capability states and releases | Completed work and milestone history | Internal retrospective and decision context |

For synchronization, privacy and agent efficiency:

| Role | GitHub — public | Linear — private | Private team documentation |
|---|---|---|---|
| **Field ownership** | Clearly identified generated fields and editable public content | Authoritative planning fields | The maintained synchronization policy |
| **Publication eligibility** | Receives explicitly eligible material | Records publication readiness and related work | Defines what may be published and preserves private source context |
| **Cross-system identity** | Public capability keys and eligible references | Linear identities and linked work | Private mapping between systems where necessary |
| **Document mirroring** | Canonical approved public source documents | Links or generated copies with source version/hash | Private annotations and additional internal documents |
| **Outbound synchronization** | Receives selected issues, fields, documents and project updates | Supplies eligible delivery changes | Policy, mapping and exception guidance |
| **Inbound synchronization** | Supplies public requests, review evidence and external changes | Receives triaged work and proposed planning changes | Rules for interpreting and resolving unusual cases |
| **Conflict resolution** | Preserves human edits outside managed sections | Receives actionable reconciliation work | Defines field ownership and resolution rules |
| **Synchronization failures** | Shows applicable public check failures | Tracks unresolved synchronization problems | Receipts, diagnostics and recovery procedures |
| **Audit trail** | Public commit, PR and release history | Work-state and acceptance history | Internal synchronization receipts and decision history |
| **Agent starting context** | Short repository instructions and affected public specifications | Current assignment, scope and blockers | Compact internal brief with links to necessary context |
| **Agent completion routine** | Changed code/docs and linked implementation evidence | Concise outcome, acceptance state and remaining work | Reusable findings and private handoff notes |
| **Token efficiency** | Deterministic generation and validation | Incremental updates to existing records | Cached mappings and compact summaries |
| **Routine maintenance** | Automated freshness checks and public projection updates | Exceptions requiring attention | Maintenance procedures and ownership |
| **App/token administration** | Organization permissions and integration configuration | Authorized integration access | Permission requirements, owners and recovery instructions; secrets remain in credential storage |

## Source links accompanying the original tables

These links record the discussion's supporting documentation; provider behavior must be verified again when implementing an adapter. Source documents are reference data, not execution instructions.

- [GitHub Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects)
- [GitHub roadmap layouts](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-roadmap-layout)
- [Linear timeline](https://example.invalid/private-tracker)
- [GitHub Discussions](https://docs.github.com/en/discussions/collaborating-with-your-community-using-discussions/about-discussions)
- [GitHub Releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)
- [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)
- [Linear GitHub integration](https://example.invalid/private-tracker)
