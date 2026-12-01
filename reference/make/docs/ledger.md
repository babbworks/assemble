> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# The performance ledger (`assembly ledger`)

Records what each Dispatch cost and returned, from the executor's own harness journal (`arrival/execution/report.json`, `regional-harness/v1`), so budgets and recipes can later be tuned from evidence (plan 28 S4). This slice captures and reports only: nothing here changes a budget or a recipe, and review outcomes are not joined yet.

Location: `~/na/local-data/make-data/ledger/ledger.sqlite` (override with `$MAKE_LEDGER_ROOT` or `--root`), in the MAKE-owned data root beside the intel store. One writer, WAL, versioned migrations. It is derived data: it can be rebuilt by ingesting again.

| Command | Does |
|---|---|
| `ledger ingest [DG-ID ...]` | read digests' execution reports (all digests when none are named); preview, then `--apply`. Idempotent: an unchanged report is skipped; a changed report is refused, never silently rewritten |
| `ledger status` | what the ledger holds and its totals |
| `ledger check` | cross-checks: run usage equals the sum of its actions and of its tasks; no run exceeded its budget |
| `ledger propose [--min-runs N]` | budget proposals per task and resource from past usage (proposals only; changes nothing) |
| `ledger report --by dispatch\|task\|inquiry` | budget used, queries and pages per candidate event, failed actions; per-task distributions and stop reasons; inquiry outcomes |

Tables: `runs` (budget, usage, region, recipe and time-plan hashes, report hash), `tasks` (budget, usage, stop reason), `actions` (one per tool call: kind, first query, reserved and actual resources, status, journal times), `inquiry_outcomes` (status per task and inquiry), `inquiry_questions` (inquiry to question IDs from the frozen Dispatch), `yields` (the digest counts), `_history`.

## What the numbers mean

- **Basis.** Usage is `externally-reported`: queries, pages and effort minutes as the executor reported them, not metered provider cost. Every report says so, and so does this ledger.
- **Cost is exact per task, not per question.** A task serves several inquiries and a question can sit under several inquiries, so any per-question or per-inquiry cost would be an allocation. The ledger does not compute one; outcomes are kept per task and inquiry with the mapping to question IDs alongside.
- **`WALL MIN`** is elapsed time between a run's first and last journal event. It includes idle gaps (days, for some runs) and is not effort.
- **Quality is not here yet.** Candidate counts say what was found, not whether it was right. Review decisions (accepted or rejected, excluding bulk decisions) are the next join.
- All 14 current digests have a full journal, so the ledger is backfilled from original records, not reconstructed.

## Budget proposals (`ledger propose`)

The first slice of plan 28 S5. For each task and resource with at least 5 runs it proposes `ceil(80th percentile of used x 1.10)`, never moving a cap by more than 25% of its current median per cycle. If the cap was binding (used >= budget) in 30% or more of the runs it proposes no reduction, because those runs stopped at the cap and what more budget would have found is unknown. Fewer than 5 runs: "insufficient data". Nothing is adopted: a person adopts, edits or rejects a proposal, and nothing here changes a budget or a recipe.

Read it with these caveats (also printed with the output):
- A cap is not spend. Most runs finish below their cap, so lowering a cap mostly changes the limit, not the cost; savings appear only where runs reach the cap.
- It measures usage, not quality. Candidate counts are not accepted records, and nearly all review decisions so far were bulk.
- The runs are not matched. They span different recipes and regions (the RCP column counts distinct recipes), so this is a first look, not an experiment.
- Usage is executor-reported, not metered.

First look at the 14 current runs (2026-11-11): queries are the binding resource (the cap was reached in 6 of 10 broad-discovery runs, 7 of 10 company-watchlist, 8 of 10 policy-skills and 8 of 13 verification runs), so no reduction is proposed for them; minutes caps are rarely reached (0 to 2 of 10 to 13 runs) and the proposals trim them modestly; verification runs use more pages and minutes than their median cap (P80 above it), so the proposal raises those; internal-assessment never uses pages or queries.
