> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../../docs/IMPORT-POLICY.md).

# Company CLI and asynchronous workspace — working proposal

Recorded: 2026-11-02. Tracking: LEGACY-367. State: documentation preparation; implementation and external integration have not started under this proposal. This records owner direction and separates it from implementation suggestions.

**Tracking authority update (owner decision 2026-11-21):** WORK/Tasktivity and
repo-owned registers own tasks, priority and delivery decisions. Linear is an
optional adapter, never a prerequisite. References below to Linear as a first
binding, coordination surface or synchronization target are historical design
material superseded by this decision.

**Naming and architecture update, 2026-11-02:** the owner now calls the multi-tool/team-process system **Work** and the inquiry/production system **Assembly**. The earlier recommendation that coordination grows inside Assembly is superseded as an assumption: the owner has requested both an independently complementary model and a fully integrated model. See [Work and Assembly: architectural options](work-and-assembly-options.md). CLI routing and shared-layer ownership below remain proposals, subject to that choice; existing Assembly identities, research migration direction and provider authority remain intact.

**ABC reframing, 2026-11-03:** the owner now proposes ABC123 / ABC (Automated Business Contracts), with `ABC` service/system and `123` business-line/service entry modes into one tool. This supersedes `na` as the proposed future company-front-door name in this historical proposal. Existing `na` and Assembly commands remain unchanged compatibility interfaces. ABC is proposed as a contract language/action architecture shared by Work and Assembly; separate coding boundaries remain open. See [the ABC proposal](abc123-contract-architecture.md).

## Owner direction

- Preserve the complete GitHub / Linear / private-documentation role tables as a reference against future design and implementation.
- Generalize the working system across Example Organization projects. GitHub owns repository objects, WORK/Tasktivity owns task tracking, and private documentation holds operating context. Linear may be configured as an optional adapter; cloud storage and other conceptual services can join later.
- Expect dozens or hundreds of supporting files and CSVs for asynchronous human, browser and agent work, accessed through accountable CLI/scripts.
- The eventual web workspace is a product in its own right, drawing together reading, editing and actions across tools.
- Prefer at most two or three principal company CLIs, with command/subcommand/subcommand structure. `na` is the preferred candidate, subject to the migration design below.
- **Latest clarification:** the previous na-research command family is being subsumed into Assembly System. Resume the broader Assembly work after the current coordination/documentation diversion. Do not maintain research as a competing company front door.
- Style B is the default for future UI development. UI implementation is currently paused.
- Optional Linear platform configuration and synchronization can begin when the organizational App/token is supplied through credential setup. Native WORK/Tasktivity preparation and operation do not wait for it.

## Verified command baseline

Read-only checks on 2026-11-02:

| Command | What exists | Scope of verification |
| --- | --- | --- |
| `na` | `na-research/bin/na`, forwarding to `research/news/na.py` | Help ran successfully in the active LEGACY-366 worktree and the primary checkout. No `na` command resolved on this agent shell's PATH; neither usual launcher location contained it. This does not establish installation status on other machines. |
| `mach` | Existing machine-work CLI | Resolves on this machine; not executed or changed. |
| `assembly` | `assembly-system/bin/assembly` | Existing core front door; no globally installed command resolved in this shell. |
| `gh`, `git` | Existing provider/engineering tools | Both resolve on this machine. |
| `linear` | No executable found in this shell | Choose an API or a verified CLI adapter at integration time; do not assume a Linear CLI is installed. |

The active LEGACY-366 CLI advertises `week`, `health`, `overnight`, `calendar`, `regions`, `match`, `pipeline`, `time`, `inquiry`, `harness`, `treatment`, `cycle`, `campaign`, `edition`, `assess`, `packet`, `scan`, `runs` and `schedule`. The primary checkout advertises a smaller older set. Therefore a launcher must explicitly bind the correct versioned implementation; installing a symlink to the first checkout found would silently omit advanced capabilities.

Evidence: `na-research/bin/na`, `research/news/na.py`, `scripts/cloud-install.sh` and `package.json`; the active core CLI is `assembly/cli.py` and `bin/assembly`. Source paths here are repository-relative; operational machine paths and captures are kept outside public source.

## Recommended company command surface

Two principal commands:

1. **`na` — Example Organization work and company coordination.** Project profiles, capability/specification/decision work, service relationships, preparation, Dispatch/Scan/File/digest/Join/store/publishing workflows and cross-tool synchronization. The owner has specified that the existing research command family is subsumed here.
2. **`mach` — machine execution.** Agreed machine/provider bindings, execution, machine operations and run evidence. Final Assembly/Mach contract ownership remains pending; this proposal does not duplicate or replace that executor.

`git`, `gh`, a possible Linear CLI/API adapter and other provider tools remain implementation tools and maintainer escape hatches. Existing `bin/assembly` remains the core action/compatibility interface while the `na` company facade is designed. Avoid asking users or agents to learn a third new top-level company command.

Illustrative future command families, not implemented commands:

```text
na project ...
na capability ...
na service ...
na spec ...
na decision ...
na work ...
na sync ...
na artifact ...
na question ...
na preparation ...
na dispatch ...
na scan ...
na file ...
na digest ...
na join ...
na store ...
na publish ...
```

Exact singular/plural spelling, old-name aliases and mappings remain specification work. Prefer stable nouns with consistent verbs. Capture project/region/domain in explicit arguments or validated project context rather than making the entire shared workflow a regional-research namespace. Discoverability/help must identify context and provider capabilities before work starts.

A future top-level dispatcher belongs to the Assembly coordination layer. It can delegate to versioned external domain adapters without copying research code or data into Assembly System. Invoke explicit executable paths/argument arrays; do not recursively call an ambiguous `na` on PATH or concatenate user text into shell commands.

Migration requirements:

- Inventory existing entrypoints, callers, timers, scripts and CI before altering routes.
- Preserve old research commands/arguments and their preview/apply semantics through an explicit compatibility period.
- Map existing commands to shared Assembly capabilities and domain-specific adapters; do not assume simple renaming is sufficient.
- Do not hand-mint IDs, relocate authoritative research data or break existing return/review/Join contracts.
- Bind existing managed records and historical occurrences rather than creating replacements under new command names.
- Evaluate origin/trust, permissions, review, date windows, budgets and actual tool outcome at the original authority boundaries.
- Expose a machine-readable help/capability/schema surface and structured action results for agents.
- Verify parity before changing any machine launcher. Record later launcher/configuration/schedule changes through their owning inventory workflow.

No command migration, CLI installation, timer change, Mach edit or external synchronization is performed by this documentation task.

## File-backed work before the UI

Use one registered workspace authority per project and mutable resource. Runtime data remains outside source repositories. Managed profiles, identities and record changes still use Assembly's front door. File count is not the organizing principle: a versioned catalog tells clients what each file means, where it lives, who owns it, its audience, schema and current revision.

| Material | Suitable initial representation | Ownership and behavior |
| --- | --- | --- |
| Reusable specifications and operating contracts | Versioned Markdown/schema source | Public-eligible source is reviewed through Git; private material stays in its private home. |
| Component/capability/service/dependency inventories | CSV sheet sets with `index.csv` | One editable authority per field; derived grids, diagrams and views are generated. |
| Long questions, document drafts and section commentary | Dedicated revisioned artifacts | Preserve original source and author intent; autosave draft state independently of acceptance. |
| Structured actions and proposed multi-service changes | JSON requests/change-sets | Exact input revisions, target versions, intended audience and idempotency key; no raw credentials. |
| Edit/action history | Serialized append-only events or immutable event artifacts | Record meaningful transitions with actor/session and ordering; avoid unrelated resources sharing one noisy history. |
| Source snapshots and reviewed evidence | Content-addressed immutable artifacts | Hashes, provenance and version references survive later source changes. |
| Queued work, sync checkpoints and action receipts | External durable request/receipt records | Distinguish pending, succeeded, partial, conflicted, failed and uncertain outcomes. Resume/reconcile before retrying uncertain outward actions. |
| Search indexes, rendered tables and compact agent briefs | Rebuildable read models | Identify sources, revisions, freshness and permissions; they do not become new authorities. |

Illustrative external workspace shape (not created by this proposal):

```text
workspace/<project-context>/
  drafts/
  snapshots/
  events/
  changesets/
  queue/
  receipts/
  sync-state/
  indexes/
```

Keep managed profiles in their existing configured record root; do not introduce a second profile store under the workspace illustration. Project labels here are layout placeholders, not newly allocated Assembly identities.

Hundreds of files require schema validation, path containment, atomic writes, revision checks, serialization where needed, safe multi-file recovery, backup/restore and searchable indexes. Workers use published action contracts rather than arbitrary filesystem edits. Parallel editors keep separate drafts against the same known base and reconcile conflicts; they must not silently replace each other's work.

## Browser actions, autosave and Git

The owner's idea is to make interaction immediately meaningful and durable rather than waiting for a final Save. Suggested interpretation:

| Interaction | Candidate effect | Boundary |
| --- | --- | --- |
| Open or focus a field | Open edit context and capture its base record/document revision; optionally reference the source Git commit | Reading/focus is not evidence of an edit or approval. Cache base-version reads and record durable access events only when policy requires. |
| Type | Debounced autosave to a private draft with optimistic revision checks | Do not overwrite immutable original question text or accepted content; a proposal can be separately linked. |
| Pause, leave a section or reach a useful checkpoint | Retain a draft snapshot/diff that can resume across sessions | A browser close or network loss must not discard acknowledged saved work. |
| Propose a change | Build an inspectable change-set linked to source revisions | A draft/proposal does not confer acceptance or publication authority. |
| Apply/accept an authorized change | Invoke the same native action used by the CLI; preserve before/after versions and receipt | Project policy decides what can be automatic and what needs review. |
| Reach a coherent source/document checkpoint | Optionally create an appropriate Git commit after validation | A Git commit is a distinct operation; avoid a commit per focus or keystroke. Private drafts must not enter public Git history. |
| Synchronize or publish | Apply eligible outward changes through authorized adapters | A local draft save is not a public push, issue update or release. |

A focus event can therefore start a useful versioned editing session, and meaningful edits can autosave without a Save button. Git checkpoints may be automatic at defined boundaries for eligible files. Capture/edit/apply/commit/publish remain distinct recorded effects even when one user action initiates a permitted sequence.

The browser sends intent to authenticated/authorized backend actions. It never handles App credentials or directly runs `git`, `gh` or shell text. A durable worker/CLI path executes validated commands, supports retry/reconciliation and exposes receipts to the browser. Existing localhost actor labels are not authentication; future multi-user editing needs real identity and authorization.

## Nonlinear work and a product-level UI

The working system is a graph, not a compulsory wizard: an issue may lead to a specification; a PR may expose a contract gap; an experiment may reopen a decision; a service change may affect several capabilities. Keep work status, capability readiness, review/acceptance, publication eligibility and synchronization health independent.

Style B is the future UI base. Its eventual product role is a unified workbench across projects: search, documents, editable inventories, contextual relations, requests, reviews, previews, actions and receipts. Full-project workspaces and focused modular screens use the same service contracts as agents and CLIs. Provider-native tools remain available for specialized work; integrations progressively reduce tool switching where their capabilities and permissions permit.

Disconnected/unsupported provider capabilities are explicit. Separate drafts from provider-authoritative accepted state; show queued work and failed/conflicted/uncertain actions honestly. UI development remains paused under the current owner direction.

## Two prepared jobs and boundaries

1. Encode the reusable working system: project/service profiles, relationships, authority and visibility policy, file/action contracts, agent CLI conventions and provider adapters. GitHub/Linear/private-documentation coordination is the first concrete slice. Google Drive-style storage, search, identity, communication, calendars, execution and AI assistance begin as named extension points, not new implementations.
2. Expose those same contracts through the independent Style B workbench when UI work resumes, beginning with sourced views and progressing to proposals, previews and authorized actions.

The owner-approved service and field policy must precede automated private-to-public writes. The original reference matrix is not itself an authorization to publish private material or execute every proposed action. Final Mach integration still awaits its owning work. No new runtime store or platform synchronization is configured in this preparation.

## Acceptance targets for the implementation pass

- Replay and partial failure never duplicate canonical records or outward actions.
- Unsaved/draft sessions survive failure and retain their base versions; conflicts preserve both entries.
- Focus alone never means approval, public publication or a committed content change.
- The CLI and UI produce equivalent validated native actions and traceable receipts.
- Private canary material remains excluded from public outputs and public CI logs.
- Existing research commands, evidence semantics, historical IDs and schedules survive migration.
- Source/version discovery distinguishes the advanced worktree from the older primary checkout.
- Generated dependency and capability views are reproducible from authoritative records.
- A second Example Organization project can adopt the same contracts through configuration.
- Each of the original 66 reference roles has an explicit crosswalk to a specification, implementation/evidence or an acknowledged deferral.

## Process findings and reusable guidance

A command family can exist in source without being installed on PATH; help/version must be checked against the intended implementation rather than assuming the primary checkout is current. Treat browser durability, native record acceptance, Git commits and public synchronization as separate effects. Proposed shared-skill addition: company command discovery, compatibility mapping and original-role coverage checks in the Assembly coordination skill. Machine-flows remains read-only from this repository.
