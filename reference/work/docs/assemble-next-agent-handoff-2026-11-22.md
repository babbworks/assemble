> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Assemble system work — next-agent handoff

Updated: 2026-11-22. This is the short operational starting point for the next
agent continuing Assemble and MAKE system preparation. The WORK gap map and
linked contracts remain the detailed authority; this handoff records the
current branch checkpoints and recommends the next bounded slice.

## Start here

Read these in order:

1. `AGENTS.md` (`source reference: ../AGENTS.md`), [`README.md`](../README.md), and
   [`docs/agent-pickup.md`](agent-pickup.md) for repository ownership,
   approvals, local branches and operating rules.
2. [`tasktivity-operations-gap-map.md`](tasktivity-operations-gap-map.md) for
   implementation status, acceptance criteria, open gates and dated evidence.
3. [`registers/company-layer-gaps/index.csv`](../registers/company-layer-gaps/index.csv)
   and [`company-layer-gaps.csv`](../registers/company-layer-gaps/company-layer-gaps.csv)
   for the company-layer work the owner asked to address after core preparation.
4. [`tasktivity-operations-contract.md`](tasktivity-operations-contract.md),
   [`operations-v1.md`](operations-v1.md), and
   [`operations-service-adoption.md`](operations-service-adoption.md) for the
   Tasktivity/Operations boundary and current adoption path.
5. [`operations-transfer-receipt.md`](operations-transfer-receipt.md),
   [`operations-history-map.csv`](operations-history-map.csv), and
   [`operations-source-transfer-plan.md`](operations-source-transfer-plan.md)
   for proof and scope of the local Operations ownership transfer.
6. [`autos-setup-flow-proposal.md`](autos-setup-flow-proposal.md) for the
   agreed direction for Autos as the one setup and integration front door.
7. [`public-source-export.md`](public-source-export.md) and
   [`public-history-scan.md`](public-history-scan.md) before any public-copy
   preparation.

The [long current handoff](current-handoff.md) and many dated sections in the
gap map are useful evidence but contain older checkpoints. Prefer the latest
dated checkpoint and the exact commits below over historical status statements.

## Current local source copies

All paths below are main-disk copies. Do not switch to the symlinked `/fast`
trees for this work.

| Component | Working path | Branch / commit | State |
|---|---|---|---|
| WORK | `/example/home/main-disk-work/worktrees/work--na-388-operations-transfer` | `codex/na-388-operations-transfer` at `18a643bc63dc6dc2c840a1dba668c6d1a61bafcd` | Clean; contains transfer and checkpoint commits. Operations package itself is `f1b0c46816a130b10f40069cffa8d1c28fea3f26`. |
| MAKE | `/example/home/main-disk-work/make` | `codex/main-disk-review` at `3532f6a` | Clean; the latest doc clarifies MAKE's Operations adapter boundary. The core adapter changes are on this branch; read MAKE's own instructions first. |
| Autos | `/example/home/main-disk-work/worktrees/autos--na-388-operations-source` | `codex/na-388-operations-source` at `9c8818778ccb5d5cbe56fd20b3b57e845afe8fcc` | Clean; contains WORK-based Operations package deployment. Static syntax and Example Region manifest validation passed; Autos suite and installation were not run. |
| Workwarrior | `/example/home/main-disk-work/workwarrior` | `codex/na-367-abc-operations` at `b70e308c1e98553fad5d3ddcc98b0dca0a7bf141` | Clean; maintained Operations backend removed; `ww operations` forwards to the installed service. |
| Mach | `/example/home/main-disk-work/mach-source` | `codex/assemble-agent-activity-capture` at `ea804d6` | Clean; read Mach's local `AGENTS.md` before changing it. |

WORK package and support checks recorded in the transfer receipt passed in
disposable scratch exports: 23 Operations service tests, 27 intake/timing/lens
and source-projection tests, three direct executable/help BATS checks, and two
Workwarrior forwarder BATS checks. These are focused checks, not a claim that
all system suites or installation paths are qualified. No live provider, real
store, production record, installation, schedule, repository creation, push or
publication was used for the transfer.

The Operations source pins are local and not stranger-fetchable. WORK commit
`afc6cb1` records the transfer receipt; `18a643b` updates the gap-map
checkpoint. MAKE commit `3532f6a` aligns its service map. No merge to a base
branch or remote was done.

## Recommended next bounded slice

Qualify MAKE's existing Operations bridge against the transferred WORK
package using invented dispatch/run data and a separate temporary store. Start
with MAKE's `AGENTS.md` (`source reference: /example/home/main-disk-work/make/AGENTS.md`),
`services/README.md` (`source reference: /example/home/main-disk-work/make/services/README.md`),
and `tests/test_operations_bridge.py`; use the exact WORK package at `f1b0c46`
and make the scratch location explicit. Cover preview, idempotent apply/replay,
live attempt enrollment rules, completion/return and the optional independent
Workwarrior path only as the fixture permits. Do not invoke a provider or use
real Dispatches/stores. Keep this a targeted qualification; a prior full MAKE
suite run was interrupted under high memory/swap pressure, so avoid starting
multiple heavy agent/test processes concurrently.

If a defect requires code changes, follow that repository's tests-first rule,
use scratch fixtures, inspect the exact diff, update the owning WORK gap map and
handoff, and commit only intended files. Do not fold in an unrelated refactor.
If qualification is blocked by a missing contract or owner choice, write the
exact blocker and continue with an independent item from the gap map.

## Decisions and gates

Resolved: WORK owns Operations; Workwarrior is optional; Operations is
independent of Workwarrior; Tasktivity and Operations have separate stores and
authorities; Linear is optional and is not a planning or coding prerequisite;
Autos is the setup front door; Operator-site UI is parked until system work is
complete; Workwarrior personal-productivity telemetry and Ollama mapping are
deferred. BASICS is selectable by work type and must not be applied to news
scans by default.

The open questions are already registered; consult the gap map for full
wording. The nearest relevant groups are:

- **Company and question resources:** Q-AB-01/02/03/12 (bank scopes, high-volume
  review, refinement-guidance controls, and hygiene refresh); Q-CL-01/03
  (administrative Join adapter and ABC-to-MAKE contract).
- **MAKE and Operations:** Q-AB-04/05/06/13/14 (provider/session scope,
  query-text retention, opt-in/retention, correlation, Claude turn timing);
  Q-OP-02 (automatic retry/scheduling and escalation); Q-BAY-01 (Bay-local
  timing versus Operations attempt timing).
- **BASICS:** Q-BS-02/03 (when selection is required and which versioned
  software evidence rules to execute).
- **Publishing and setup:** Q-CL-02 (internal target/receipt/access/retention),
  Q-CL-04 (first-run defaults and local operator access), and Q-PUB-01 (generic
  public runtime resources).

Ask the owner when the next concrete design is ready, bundling related
questions. Do not block independent work while a decision is not yet needed.

## Non-negotiable boundaries

- WORK/Tasktivity and repository registers are the task and decision authority;
  Linear remains optional.
- Keep Tasktivity task status, Operations attempt outcomes, MAKE digest/Join
  decisions, factual review and Publish authorization distinct.
- Keep private service-data and real research/user records out of public
  copies and synthetic qualification. Do not mint synthetic IDs that look like
  native production records.
- Keep public-facing copy free of the former company identity. Screen paths,
  contents, fixtures, manifests and reachable history as directed by the
  private release process.
- Do not install, activate services, create schedules, migrate live stores,
  create public repositories, push, publish or release records without the
  separately required approval for that action. Local source work and commits
  do not imply those approvals.
- Do not start Operator UI work yet. Maintain the CLI/service contracts and
  review lifecycle first.

## Key related references

- WORK architecture and ownership: [`repositories.md`](repositories.md),
  [`assemble-architecture.proposed.json`](assemble-architecture.proposed.json),
  `integration-lock.json` (`source reference: ../integration-lock.json`), and
  `environments/assemble-source.json` (`source reference: ../environments/assemble-source.json`).
- Question refinement and BASICS: [`basics-work-selection.md`](basics-work-selection.md),
  [`question-refinement-guidance-proposal.md`](question-refinement-guidance-proposal.md),
  and MAKE's
  `basics-make-handoff.md` (`source reference: /example/home/main-disk-work/make/docs/agent-references/basics-make-handoff.md`).
- MAKE lifecycle and artifacts: `/example/home/main-disk-work/make/docs/dispatch-console.md`,
  `returns-console.md`, `preparation-bundles.md`,
  `bay-grouping-guidance.md`, and the MAKE `services/README.md`.
- Stream evidence and limits: `stream-provider-fixture-coverage.md` (`source reference: stream-provider-fixture-coverage.md`),
  `stream-mach-transcript-bound.md` (`source reference: stream-mach-transcript-bound.md`), and
  [`make-stream-event-map.md`](make-stream-event-map.md).
- Autos setup and service deployment: the proposal above and
  `/example/home/main-disk-work/worktrees/autos--na-388-operations-source`.

## Handoff completion condition

The next agent should leave the gap map and this handoff with exact evidence
and next actions, keep local changes reviewable, and return a concise progress
report naming changed files and commits, what was qualified, what remains
unverified, and any owner decision that is now concrete. Do not describe local
feature pins as published or stranger-installable.
