> **Imported reference — working-file-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../docs/IMPORT-POLICY.md).

# Sitesical and Assemble next agent handoff

Prepared by Codex on 2026-11-29 for the next agent working with the owner.

Sitesical remains at the design and reconciliation stage for Assemble integration. G0 (source mapping) and G1 (owner contracts and privacy) are partial. The projection service, live Sitesical views, and authenticated cross-service actions have not been qualified. Resume with the existing design and WORK draft rather than creating a competing plan.

## Request and scope

The owner asked this thread to review the saved Claude conversation and report where work stands, then requested this handoff. This thread performed a read-only review before writing this document and its inventory entry. It did not authorize or perform implementation, pushes, deployment, pin changes, Operations transfer, or live-data changes. Earlier handoff guardrails remain relevant; consult the owner's latest instructions before beginning a new execution slice.

No active Goal or background continuation was created. No tests, remote fetches, or deployment checks were performed. Git observations below were refreshed locally on 2026-11-29; ahead counts compare with locally recorded remote-tracking refs.

## Read first

All design documents are in `/example/home/Downloads/assemble-system-index/`:

1. `sitesical-next-agent-handoff.md` — detailed 2026-11-22 handoff, including source paths, settled direction, ZAKO input, and constraints. Preserve it as prior context.
2. `sitesical-assemble-projection-crosswalk.md` — working design; sections 7.1–7.10 cover source bindings, feeds, interfaces and ZAKO; section 8 contains gates/checkpoint; section 10 contains 20 open owner decisions. Some revision summaries are stale.
3. `assemble-file-and-decision-index.md` and `.svg` — system architecture and owner/record index.
4. `work-map-reconciliation-proposal.md` — Claude's standalone proposed WORK map additions; not accepted map changes.
5. `sitesical-corpus-exposure-note.md` — source evidence for the privacy blocker, with an overstrong build-output claim requiring verification as described below.

Original conversation: `/example/home/machine-flows/inventory/storage/2026-11-26-131941-lets-pick-this-wokr-up.txt`. Its filename is an export date; the recorded Claude work and notes concern November 22.

Related design references: `github-issue-exchange-map.md` and `workwarrior-service-core-tool-index.md` in the same directory.

## Current local checkout state

| Component | Checkout | Observed state on November 29 |
|---|---|---|
| Canonical Sitesical | `/example/home/make/sitesical` | Clean `main`, HEAD `8c95dc441314dbdbfb408e4861044f02ce6075b9`, ahead of cached `origin/main` by 3 |
| WORK review/map checkout | `/example/home/main-disk-work/work` | Branch `codex/na-388-company-gaps`, HEAD `38de02bdc12c15556879c4d33ab1f0b02beef4c6`; modified `README.md`, `docs/repositories.md`; untracked `docs/repository-workspace-map.md`, `docs/assemble-system-copy/` |
| MAKE main-disk checkout | `/example/home/main-disk-work/make` | HEAD `3532f6afd257f58b9f10f5d9f6b166c8c1fdde2b`, `docs(make): clarify Operations service ownership`; dirty status not checked in this handoff refresh |

Sitesical's three local documentation commits are:

- `901af71` — clarify Assemble projection lineage.
- `47e742f` — define profile stage and type views.
- `8c95dc4` — define ZAKO projection boundary.

The Claude transcript's two-commit count is outdated. The later handoff already includes the third commit. The reviewed application-code base is `c97f2a6`; the three subsequent commits are documentation changes.

Canonical product source is `babbworks/sitesical`. `/example/home/make/zplus` (`peers8862/zplus`) is upstream lineage only; its state was not refreshed in this thread. Do not confuse `/example/home/main-disk-work/work`, `/example/home/github/example-organization/work`, and `/example/workspace/work`.

The prior review found no Sitesical/Zplus entries in WORK's map, `docs/repositories.md`, or `integration-lock.json`. The November 29 status refresh shows the same dirty/untracked file set, but does not establish that their contents are unchanged. Read the actual draft and diffs before editing. Earlier context says another agent owns this WIP; do not overwrite or commit it wholesale.

## Settled product direction

- Sitesical is primarily the company executive/admin workspace; the MAKE Operator site remains a focused operations console.
- Sitesical projects records and routes bounded interactions; native services retain record and action authority.
- Start read-first, with full active-item visibility and permitted drill-down, then authenticated live updates targeted within a few seconds once a real feed exists.
- Use stage-first navigation with a type-first toggle. Keep stage, type/subtype, status, actor, next actor, availability, and history distinct. Existing flat profiles should remain valid.
- Enforce audience policy before serialization. Navigation and client-side filters are not access controls.
- Keep ABC company intent/contracts, WORK/Tasktivity commitments, and MAKE execution Goals separate unless linked by explicit revision-bound owner records.
- ZAKO is a possible source for an adapter. Sitesical is not its ledger, signer, or Island; retain codebook/verification context and enforce RESTRICT_FORWARD before output.

## Completed work and remaining gates

Claude produced the standalone G0 reconciliation proposal and G1 exposure evidence note, and recorded both in the storage inventory. This thread reviewed those outputs, the later handoff/crosswalk, and local source/status. It made no changes to WORK, MAKE, or Sitesical.

| Gate | Status | Required next output |
|---|---|---|
| G0 source map | Partial | Reconciled owner/path/revision map, with source, integration pin, installed package, runtime/data/artifact roots and deployment represented separately |
| G1 ownership and privacy | Partial | Field inventory, verified identity/group authority, audience/redaction/retention policy, event coverage rules, and chosen serving boundary |
| G2 projection/feed | Not qualified for Sitesical | Authenticated adapters, per-source cursor and snapshot/recovery semantics, coverage/freshness metadata |
| G3 read-only views | Not qualified for Sitesical | Safe views with active counts reconciled to owner snapshots, visible gaps, and measured update latency |
| G4–G6 actions and broader views | Later work | Owner-executed, authenticated, revision-bound actions with previews and receipts |

Existing services have partial local APIs, journals and actions. This does not establish a cross-service feed or remote authentication boundary.

## Privacy finding and evidence limits

The source reviewed in this thread confirms:

- `src/zplus/commands/derived.py` serializes the resolved corpus to project-root `corpus.json` and `docs/corpus.json`; the latter is explicitly intended for serving. It also writes root `llms.txt`.
- `src/zplus/commands/site.py:serve()` regenerates outputs and invokes `zensical serve`, without a password or authentication step in that function.
- `build()` requires SITE_PASSWORD and invokes unpinned `npx --yes staticrypt`, then replaces the build directory with its output.

Claude's note goes further and asserts that built/deployed `site/corpus.json` remains reachable without the password. No actual build/output/hosting test was performed in the saved work or this thread. Treat the exact deployed artifact behavior as unresolved, not a demonstrated leak. Verify dependency behavior and the complete output tree with synthetic data before making that stronger claim.

The practical gate remains: private Assemble data must not enter generated corpora until filtering and access controls are proven for every output, including JSON, search/agent indexes and artifacts. An authenticated runtime projection and separately generated audience corpora are proposed options; the owner has not selected the final boundary.

## Recommended next slice

1. Read applicable AGENTS.md files and the shared skill index, then recheck WORK's draft, diffs and author ownership. Reconcile Claude's G0 proposal with the current map. A locator row does not itself require a new integration pin.
2. Refresh stale source observations separately from intentional lock pins. Resolve or explicitly mark ABC's recorded pin/install mismatch, Publish package/digest provenance, Operations transfer/source state, and live data/artifact roots. The older handoff lists starting evidence, not current verification.
3. Build the field-level privacy inventory against actual owner schemas/contracts: native ID/revision, read/action owner, classification, permitted audience, actor basis, redaction, retention, policy version, and artifact handling. Unknown classifications should fail closed.
4. Turn crosswalk section 10 into a concise decision packet. Prioritize identity/group authority, audience and serving model, policy ownership, map scope, and Operations ownership. Distinguish owner choices from factual questions an agent can resolve.
5. Refine the existing feed proposals rather than drafting a competing contract. Preserve per-source cursors, snapshots/replay, coverage windows, health, lag, truncation, filtering and parse failures. A task-list pagination cursor or time-window feed is not a global change cursor.
6. Once the design gates and authorization are settled, select a small safe read-only implementation slice with synthetic fixtures and meaningful output/security checks before private data or live actions.

## Working boundaries

Use WORK/Tasktivity and repo-owned records for project tracking; Linear is optional and never a prerequisite. Preserve other agents' changes. Follow the user's worktree convention for implementation; primary checkouts stay on main. Do not push the local Sitesical commits, change pins, transfer Operations, publish, deploy, or alter live stores based solely on this handoff.

Keep source provenance distinct from installation, activation, health, authentication and qualification. Record gaps explicitly rather than displaying an unsupported queue as live. Re-read current instructions and obtain only the decisions or approvals actually required by the next concrete action.

## Handoff maintenance

This dated handoff preserves the previous handoff and Claude notes unchanged. Its storage record is in `/example/home/machine-flows/inventory/storage/items.csv`. No generated workbook was rebuilt. Update the checkpoint after the next substantive slice with exact evidence, changes, remaining decisions and next action.
