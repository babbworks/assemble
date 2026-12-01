> **Imported reference — working-file-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../docs/IMPORT-POLICY.md).

# WORK repository-map reconciliation proposal (G0)

**Prepared:** 2026-11-22
**Audience:** The agent currently authoring `/example/home/main-disk-work/work/docs/repository-workspace-map.md` (branch `codex/na-388-company-gaps`, HEAD `38de02b`).
**Status:** Proposal only. This note does **not** edit the map, `repositories.md`, or `integration-lock.json`; those files remain the map author's to accept, adapt, or reject.
**Companion documents:**

- Handoff: `/example/home/Downloads/assemble-system-index/sitesical-next-agent-handoff.md`
- Design basis: `/example/home/Downloads/assemble-system-index/sitesical-assemble-projection-crosswalk.md` §§7.1, 8 (G0), 10.1
- Architecture index: `/example/home/Downloads/assemble-system-index/assemble-file-and-decision-index.md`

## Why this proposal exists

The crosswalk's G0 gate ("Source map reconciled") requires the WORK map to show an accountable owner — or an explicit `unmapped` marker — for every index owner, runtime root, record store, artifact root, and maintained revision. Two things prevent the current map from closing G0:

1. **Babbworks Sitesical and its upstream Zplus lineage are not represented** in the map, in `repositories.md`, or in `integration-lock.json`. The owner has confirmed Babbworks Sitesical as the canonical source for the Assemble/Sitesical integration work; Zplus (`peers8862/zplus`) is retained only as upstream lineage.
2. **Several existing rows have pin-vs-checkout discrepancies** that have widened since the map was last written. These are not necessarily errors — the map's design is to record observed state at a point in time — but they need either a refresh or an explicit "as-of" caveat before downstream work cites them.

Everything below is a suggestion for the map author to act on.

## Proposed additions

### 1. Add rows to `docs/repository-workspace-map.md`

Under a section titled **"Sitesical and upstream Zplus lineage"** (new, outside both the "Main-disk review copies" and the "Historical `/fast` aliases" sections, since these checkouts live under `/example/home/make/`, not `/example/home/main-disk-work/` or `/example/workspace/`):

| Component | Checkout | Local branch and HEAD observed | Git `origin` observed | Notes |
|---|---|---|---|---|
| Sitesical (canonical) | `/example/home/make/sitesical` | `main` · `47e742f0434d0ce12935e20a453ae0a50869ea41` | `https://github.com/babbworks/sitesical` | Owner-confirmed canonical source for the Sitesical–Assemble integration. HEAD is two documentation-only commits ahead of `origin/main` (`901af71` and `47e742f`); do **not** push without explicit authorization. Source code was reviewed at `c97f2a6549810362d301bed05863a015f56a1c25`. |
| Zplus (upstream lineage) | `/example/home/make/zplus` | `main` · `59a2a30a64d3916aa52f6e3d7872302aee913846` | `https://github.com/peers8862/zplus.git` | Historical upstream the Babbworks fork derives its CLI/toolkit from. Retained for lineage only; not a product source for this integration. Clean, tracking `origin/main` with no divergence. |

Sitesical's own README still cites `peers8862/zplus` install/update commands; treat that as documentation lag, not authority.

### 2. Add rows to `docs/repositories.md` (Component ownership table)

| Repository | Owns | Boundary |
|---|---|---|
| babbworks/sitesical | The Sitesical executive/admin workspace and the `zplus` CLI used to build it | Projection surface over owner services; no native record authority. Supplants `peers8862/zplus` for this integration. |
| peers8862/zplus | Upstream `zplus` CLI/toolkit baseline | Lineage reference only; no company source push. |

Place these after `babbworks/workwarrior` to keep Babbworks-owned entries grouped, mirroring the existing `example-organization/*` / `babbworks/*` ordering.

### 3. `integration-lock.json` — defer, with a documented reason

Do **not** add Sitesical or Zplus entries to `integration-lock.json` yet. Per crosswalk §10.1 and §8 G0, a lock entry is a commitment that the pinned snapshot will be built/qualified/deployed against that revision. Sitesical currently has:

- no bound installation (no `zplus` on `PATH`; no `pipx`/`uv` presence verified in the handoff);
- no bound site instance or runtime/deployment path;
- no verified `corpus.json` audience protection (crosswalk §6.3, handoff "Important source-grounded findings").

Until at least a site instance, install target, and audience/corpus protection are chosen, a map entry is sufficient to close G0 for scope; the lock entry can follow G1.

A one-line note in the lock file (either a top-level `notes` field or a sibling README) would record the deliberate exclusion so it is not read as an omission:

> Babbworks Sitesical (`babbworks/sitesical`) and upstream Zplus (`peers8862/zplus`) are in `docs/repository-workspace-map.md` as the canonical Sitesical product and its upstream lineage. They are intentionally not pinned here because no install target, site instance, or audience/corpus protection boundary has yet been bound. See `sitesical-next-agent-handoff.md` and crosswalk §10.1.

## Pin-vs-current discrepancies in existing rows (for the map author to reconcile)

Observed on 2026-11-22. These are informational; the map author decides whether to refresh the recorded SHAs, add an as-of caveat, or both.

| Component | `integration-lock.json` pin | WORK map recorded HEAD | Observed HEAD on 2026-11-22 | Notes |
|---|---|---|---|---|
| WORK (`/example/home/main-disk-work/work`) | n/a | `2b953dfa1b089769fb451dda615c9689c9e32c80` | `38de02b` | WORK map's own entry for WORK is behind the checkout the map lives in. |
| MAKE (`/example/home/main-disk-work/make`) | `8b0173c…` | `64432df23e0446bb0d9867dc26bedc7b6dd37066` | `3532f6afd257f58b9f10f5d9f6b166c8c1fdde2b` | Handoff cites `501e50b` (the fetch-recorder-relative monotonic-boundary commit); main-disk MAKE has advanced past that too. Reconcile the recorded SHA and whether `501e50b` or `3532f6a` should carry the new commit forward in the record. |
| Mach (`/example/home/main-disk-work/mach-source`) | `fb54e33…` | `54cd51230c4ca4296d5eed692e51989246c04467` | `ea804d66295c6382ddfb1e68fe7802949296f901` | Matches the handoff's current-checkout value (`ea804d6`). Map simply predates the current head. |
| Autos source (`/example/home/main-disk-work/autos/source`) | n/a (Autos pin is the repair worktree) | `4cd95f9af97111fbacb04df1d95ef885dae6b635` | `ff966ddcf9a428a61e5049f9ed6e43835fdd12c2` | Handoff names `ff966dd` as "current main"; matches. Map is behind. |
| Autos repair worktree (`/example/home/main-disk-work/worktrees/autos--na-388-repair-example-region-default`) | `b5204cc…` | `6fa24d6053f5ba0d0c38d2aadcde17c38f175bb5` | not re-observed in this pass | Reconcile whether the repair worktree should be snapped back to the lock pin or advanced to the newer local work. |
| Workwarrior/Operations source (`/example/home/main-disk-work/workwarrior`) | `63c2e8f…` (key `operations`) | `63c2e8f922cb3725bcefa658e0fd93bb81951fd7` | not re-observed in this pass | Handoff and crosswalk §7.1 record a later `b70e308` ("removes the service and forwards `ww operations`") and a separate fetch-timing source `b6cee77`. Decide whether current Operations source is the pinned `63c2e8f`, the forwarder `b70e308`, or the timing source `b6cee77`, and record all three with their roles. See open decision §10 item 20. |

None of the above requires remote fetch or GitHub API lookup; all reconciliation is local.

## What this proposal deliberately does not do

- Does not modify `/example/home/main-disk-work/work/*`.
- Does not advance or alter the two local Sitesical documentation commits (`901af71`, `47e742f`).
- Does not add a Sitesical/Zplus entry to `integration-lock.json`.
- Does not propose a site instance, deployment path, or audience/corpus policy for Sitesical. Those are G1 decisions (crosswalk §10 items 5, 6, 16).
- Does not resolve the Operations transfer state (crosswalk §10 item 20). It only asks the map to represent the three Workwarrior/Operations revisions distinctly.
- Does not assert any remote fetchability or GitHub graph relationship; the Sitesical–Zplus relationship stated above is the owner's declared product/lineage boundary, not a Git parent/child claim.

## Suggested next actions for the map author

1. Decide whether to accept the Sitesical/Zplus row additions, the `repositories.md` additions, and the lock `notes` entry. If accepted, paste them in and refresh the map's "Where to look first" section to point at the new rows.
2. Refresh the pin-vs-current SHAs or add an explicit "as-of 2026-11-22" caveat on the existing table.
3. Decide the scope question raised in crosswalk §10.1 and §7.1: does the map cover the selected Assemble integration set only, or every Babbworks/local repository? If the former, state `babb-admin`/`babb-state` and `company-site` as adjacent/out-of-scope; if the latter, give them rows too.

Once the map author has reacted, the handoff's next G0 reconciliation items (ABC pin/installed mismatch, Publish install digest check, live/artifact roots) can be queued without collision.
