> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../../../docs/IMPORT-POLICY.md).

# plan 27 tracker

One small, reliable record of all work for the MAKE scale-up (plans 27 and 28). It exists because Linear was unavailable on 2026-11-11. When Linear returns, issues should cite item IDs from `items.csv`; this tracker stays the pickup record.

## Files (a sheet set; the CSVs are the source of truth, never edit the xlsx)

| File | Holds | Rule |
|---|---|---|
| `items.csv` | one row per work item (plan 27 A, B, C, D items plus `X-nn` extras) | **Source of truth for status.** Update the row in place. Never delete a row. |
| `log.csv` | dated events tied to items | **Append only.** Never edit or delete a row. |
| `decisions.csv` | owner decisions, open and answered | Update `status`, `answer`, `answered` when the owner answers. |
| `artifacts.csv` | branches, installs, proposals, worksheets, backups, rollback notes | Update `revision` and `state` when they change. |

Plan 27's checkboxes are a narrative snapshot refreshed at milestones. If they disagree with `items.csv`, `items.csv` wins.

## Status words

`not-started` · `underway` · `waiting-owner` (needs an owner decision or action) · `blocked` (cannot start until a named dependency is met) · `done` (verified, with evidence in `log.csv`) · `dropped` (reason in `next_step`).
`owner` is `owner`, `agent`, `owner+agent` or `-`.

## Themes and priorities (2026-11-11 review)

Open items are grouped into 11 themes (column `theme`); `same_as` names an item that is the same work (one is kept, duplicates are `dropped`). Work the themes in this order: P1 themes 1, 2 and 3 (entity model, store integrity, review and trust); then P2 themes 4, 5 and 6 (shared state view, evidence and access, templates); P3 themes 7 to 11 (sweeps and monitoring to run, learning and budgets, product ideas, housekeeping) when there is data, appetite for scans, or a release. The owner asked on 2026-11-11 not to run more scans for now: build scan machinery, do not run it.

| Theme | Open items | By priority |
|---|---|---|
| 1 Entity model | 8 | P1 6, P2 1, P3 1 |
| 2 Store integrity and recovery | 8 | P1 6, P2 2 |
| 3 Review and trust | 14 | P1 8, P2 1, P3 5 |
| 4 Shared state view and Operator | 10 | P2 10 |
| 5 Evidence and access | 6 | P2 6 |
| 6 Templates and question bank | 3 | P2 2, P3 1 |
| 7 Sweeps and follow-ups | 6 | P3 6 |
| 8 Coverage and monitoring | 4 | P3 4 |
| 9 Learning and budgets | 9 | P3 9 |
| 10 Product ideas from notes | 7 | P3 7 |
| 11 Hardening and housekeeping | 13 | P2 4, P3 9 |

## Starting a session (any agent)

0. Run `assembly doctor --brief` (read-only). It reports anything inconsistent or failing on this machine before you trust the rest; it should show no failures; warnings are worth reading. After any deploy, update `~/.config/autos/deb-services.json` or the doctor will warn.
1. Read this file, then filter `items.csv`: first `underway`, then `waiting-owner` (tell the owner what is waiting), then the highest-priority theme's `not-started` items whose `depends_on` is met. Also check the Desk: `assembly desk list --status open`.
2. Read the row's `pickup` and `next_step`, then the plan section it names (plan 27 `s11` for phases, plan 28 for dispatch and scanning).
3. Check `artifacts.csv` for paths, revisions and rollback before touching anything.

## Finishing a session or a step (do both in the same step)

1. Update the item's row: `status`, `next_step`, `pickup`, `updated`, `updated_by`.
2. Append a row to `log.csv`: date, item ID, event (`started`, `done`, `finding`, `correction`, `decision`, `blocked`), one-sentence detail, evidence (command, path or commit), who.
3. New branch, install, proposal or file? Add or update its row in `artifacts.csv`.
4. Run `mach sheets lint plans/27-tracker` and, after edits, `mach sheets build plans/27-tracker`.

Mark `done` only after verifying (run the command, read the file). Facts carry a date and a source. No secrets. Preview before any `--apply`.

## Rules that apply to all work here

- Nothing is promoted into a store, pushed, merged or published without the owner.
- Joins are promoted only after the owner accepts them and approves the plan hash (`assembly store promote`); namespaced IDs (A2) removed the old draft-ID overlap hazard.
- Layer 1 sits on the unmerged base branch `codex/na-389-native-requests`; see item X-01 before any merge.
