> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../../../../docs/IMPORT-POLICY.md).

# Batch 4 — Cost and safety

Status: spec (2026-10-17). Consumes only Batch 0 names.
Vision groups G and H (meter + replay). Covers: SI-011, SI-015.
Assumes: Batch 0 `token_budget_per_desk`, cost-row shape, `packet_path`, `run_id`; Batch 2 HTTP is not quota.

Fixtures: WNY Codex 2026-10-15 partial run (~4.69M input tokens) in `docs/superpowers/reviews/2026-10-15-first-wny-codex-scan-assessment.md`; W42 briefs/packets for replay.

---

## Batch 0 names used

Cost row: `region_id`, `tool`, `packet_path` or `run_id`, `input_tokens_by_shard`, `tool_calls`, `runtime_s`, `confirmed_fact_count`. `token_budget_per_desk` 800000. Finding `confidence` unchanged.

## Batch 0 change requests

None. **`replay_token_budget` is deferred** (owner 2026-10-17). Do not add the control. Replay stays owner-triggered, off `news-tests`, off GitHub Actions, and counted only under `token_budget_per_desk` if it runs at all.

Do not add `fetch_count` as a quota field.

---

## SI-015 Per-Desk quota cost metering

**Purpose.** Record approximate tokens, tool calls, and runtime per packet. Compute cost per confirmed fact to tune `scan_controls` caps. `quota_estimate` on `routine_schedule.csv` stays a reservation (`grok:1 run`). The measured cost is a different column/row.

**Problem observed.** The runner sums usage and drops the per-shard split, so the 800,000 flag cannot be measured. First WNY Codex run spent ~4.69M input tokens; per-shard usage was dropped.

**Inputs.** Run record `usage.input_tokens` per shard (lean-master design). Confirmed-fact count from SI-018 `accept` rows when present, else 0.

**Outputs.** Cost row stored where post-scan review can read it (git CSV e.g. `research/news/ledger/cost_rows.csv`). Review flags `budget_exceeded` when desk total > `token_budget_per_desk`.

**Interfaces.** Runner keeps per-shard usage (stop dropping the split). Review `partial` reads it. No model.

**Data changes.** Run-record schema keeps shard usage. Cost CSV.

**Failure modes.** Counting Wayback/feed HTTP as tokens. Using `quota_estimate` as if it were tokens. Auto-moving caps without a person.

**Test cases.** Synthetic run record with two shards 100000 and 200000 tokens → cost row 300000, under 800000, no flag. Fixture narrative: 4.69M would flag `budget_exceeded`. Confirmed facts: two accepts (Fathom, Iron Smoke) → cost per fact = tokens/2 when wired to SI-018; if no decisions yet, `confirmed_fact_count=0` and cost per fact is empty, not infinity.

**Acceptance.** See CSV SI-015.

**Effort.** Medium. **Quota.** None (reading usage is free).

**Open questions.** Dollar conversion — not in v1; tokens and tool_calls only.

---

## SI-011 Replay tests

**Purpose.** Keep frozen briefs and golden packets. When a prompt changes, replay the brief and diff the new packet against the golden packet at field level.

**Problem observed.** A prompt change has no frozen brief and no golden packet. A field that moved is found by reading the new packet.

**Inputs.** Frozen `brief_path` + `brief_sha256` (W42 `cluster-1-brief.md`). Golden packet WNY ChatGPT `2026-10-16T1420Z` (and NB twin). Prompt under change.

**Outputs.** Field-level diff (same `label` vocabulary `agreed`|`changed`|`new` as SI-005, but against golden vs new, not Grok vs ChatGPT). Cost estimate from SI-015 on the replay run.

**Interfaces.** Owner-triggered command, not `news-tests`, not `NA_NO_FETCH` CI. Not on PR by default until SI-042 (Tier 3) gates merge.

**Data changes.** Fixture directory e.g. `research/news/replay/2026-W42/` holding copies of the brief and golden packets (or git pointers to `origin/news/2026-W42` paths).

**Failure modes.** Spending Codex. Unverified Cursor falling through to Codex (forbidden). Running inside packet-check. Pasting a whole past packet into the next brief (SI-060).

**Test cases.** Offline structural test (allowed in unittest): diff golden ChatGPT Fathom `e1` against a mutated copy with `window_start` uncapped → `changed` on `run.window_start`. Live replay is manual/owner.

**Acceptance.** See CSV SI-011.

**Effort.** Medium. **Quota.** Real model call when live replay runs. **No `replay_token_budget` control** (deferred). Weekly or on prompt change, never per push. Off CI.

**Open questions.** Which tool replays (ChatGPT vs Cursor). Default: the same tool as the golden packet. Cursor headless remains unverified — do not fall through.

---

## Quota / cost impact

SI-015 measures. SI-011 spends, rarely. Joint with Batch 2: HTTP ≠ quota.

## Open questions

Dollar prices (not in v1). PR gate belongs to SI-042, not this batch. `replay_token_budget` stays deferred.
