> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Autos guided setup flow proposal

Status: WORK design proposal, based on the current Autos CLI inspected
2026-11-20. No Autos code, live profile, company record, or site configuration
was changed. Autos remains the single setup and integration front door.

## Goal

Autos' main speciality is full setup of an Assemble system. It should turn an
operator's intended system shape into a working, integrated installation,
including the core services, selected company/product/project context,
operator entry point, data stores and configured agent/tool connections. It
should make setup as simple and automatic as possible, with a long-term goal
that an operator can review the complete plan and give one clear Yes to start
the setup sequence.

Here **Assemble** means the integrated master company system: the codebases,
services, tools, data stores, and operating contracts brought together for
company work. It is not a single application or repository. Autos uses
manifests to select, install, organize, and connect these components while each
component retains its own owner, runtime data, and authority.

Autos may also set up and integrate additional tools, data stores and services
that become part of a company's work processes. These are declared components
and integrations with their own owners and contracts; Autos orchestrates their
setup without absorbing their runtime authority or data ownership.

The one-Yes goal means one approval for a clearly disclosed, bounded setup
plan, followed by automatic, resumable steps within that plan. The plan must
show sources and versions, paths, data handling, integrations, and actions
before approval. Credentials remain local. Private-data restore, destructive
replacement, external publication, and other actions outside the approved
plan require their own explicit authorization. Native company/product records
remain subject to their owners' contracts. Keep the current exact-manifest,
preview/hash/apply contract as the execution foundation while making the
operator-facing setup substantially simpler.

## First screen: choose a workspace shape

Offer a small set of starting profiles, then allow component-level changes:

| Profile | Starting components and context |
|---|---|
| Core Assemble | Autos, WORK/Tasktivity, Mach and common contracts; no company data or research run configured. |
| Company workspace | Core plus ABC and the user's company context. Creating or linking the native company record is a separate ABC preview/apply step. |
| Product workspace | Core plus a selected product context and its Ownership rules; the product may own resources or use company/team/other-product resources under declared permissions. |
| Project workspace | Core plus an explicitly selected company/product context and project-specific components; project identity is created only through its native owner. |
| Research / regional news | Core plus MAKE, News Researcher and Join; BASICS defaults to a selectable `light` or `off` work selection for scans. No scan runs during setup. |
| Full Operator workspace | The selected full system manifest and operator surface. Private service-data is a separate, explicit restore choice. |
| Custom manifest | Advanced path for a reviewed user-provided manifest with exact source pins. |

Avoid implying that every profile is a new runtime service or database. A
profile is a reproducible component/context selection; each service retains its
own data and IDs.

## Guided choices

After choosing a profile, ask only for choices that change the saved plan:

1. **Workspace path and source transport:** destination, HTTPS or SSH, and how
   existing directories should be handled. Never overwrite an existing tree.
2. **Company/product/project context:** create a new context through its native
   owner, connect an existing native ID, or defer. Preview and apply any native
   creation separately; Autos must not mint company-owned IDs itself.
3. **Services and integrations:** show required and optional services with plain
   descriptions; allow Workwarrior resource tools, Linear, and external agent
   providers only when present and explicitly configured. Missing credentials
   remain local setup tasks and are never copied.
4. **BASICS:** choose `off`, `light`, or a named profile per work context. A
   regional scan must not inherit software-release checks by default. Persist
   this only through the WORK/Tasktivity contract once Q-BS-01 is resolved.
5. **Operator surface:** offer the currently functional advanced Operator site
   only when its source and run path are verified. A preserved alternate Blue
   branch is documented as a Preparation Bundles/planning workspace, but it is
   not confirmed to be the other empty site the owner recalled; keep it
   hidden/deferred and outside the default plan until the identity is confirmed.
   UI work remains parked during system preparation.
6. **Private data:** default to source-only setup. Explain the available private
   service-data snapshot and its destination, version, size and contents before
   an explicit restore choice. Never include it in public packages or push
   restored data into source repositories.
7. **Activity capture:** explain metadata capture, provider options and local
   retention before enabling collection. Default to explicit per-run capture
   until provider schemas and retention/opt-in choices are resolved. Ollama is
   not offered in the first provider set.

## Command and approval shape

Keep setup CLI-first. A guided command should produce the same versioned
`autos-plan/v1` used today:

```text
autos setup [--profile PROFILE] [--workspace PATH]
```

The interaction gathers choices and prints a compact plan summary plus exact
component/source pins, data choices, paths and health checks. It saves the plan
to a new owner-selected path and prints its hash. The user reviews that saved
plan, then invokes the existing `autos install --plan ... --plan-sha256 ...
--apply`. Do not silently apply native ABC creation, restore private data, start
services, run research, send publications or enable scheduled jobs as part of
the setup command.

After installation, `autos doctor` reports installed component pins, missing
optional tools, private-data status, provider configuration and available
read-only first-use commands. It should give one simple first workflow for the
selected profile and point to the native owner where a write requires approval.

## Sequence and dependencies

1. Complete the Assemble architecture and contributing service work before
   freezing the full Autos customization surface.
2. As the capstone, audit every point where an Autos user may provide a
   non-default specification. Record defaults, allowed choices, dependencies,
   validation, consequences, and whether a choice belongs in a reusable
   profile, a local secret/configuration, or a native owner workflow. Review
   the resulting setup end to end with a fine-tooth comb.
3. Define the complete Assemble setup outcome and required component contracts,
   including source/version resolution, storage, integrations, operator entry,
   health checks, resumability and rollback boundaries.
4. Finish public repository-copy/review and exact-pin preparation; keep the
   current local-only source branches private until separately approved.
5. Define stable profile IDs and confirm whether the owner's remembered empty
   Operator site is the preserved Blue / Preparation Bundles branch before
   advertising or reviving it.
6. Add a noninteractive profile-to-manifest planner that reuses existing
   manifest validation and exact plan hashes.
7. Add guided prompts and clear skip/defer choices around that planner; no
   duplicate installer engine. Work toward one approval starting all declared
   steps, with automatic progress, safe retry, and clear handling of exceptions.
8. Qualify source-only installs, existing-path refusal, private-data opt-in,
   optional dependency handling, and resumption after interruption.

Stranger-ready completion means a person can select a profile, understand every
source and data choice, install it, run `doctor`, and complete a harmless
read-only first workflow from the printed instructions.
