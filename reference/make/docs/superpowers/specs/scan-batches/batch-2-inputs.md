> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../../../../docs/IMPORT-POLICY.md).

# Batch 2 — Inputs

Status: spec (2026-10-17). Consumes only Batch 0 names.
Vision group D (acquisition). Covers: SI-004, SI-008, SI-025.
Assumes: adapter-item fields in Batch 0 (`source_id`, `url`, `fetched_at`, `http_status`, `etag`, `last_modified`, `body_hash`, `archive_url`, `snapshot_hash`, `served_from`). SI-013 calendar and SI-046 `served_from` are stubs where noted.

Fixtures: `origin/news/2026-W42`.

---

## Batch 0 names used

Adapter item; `source_id`; `packet_path`; `brief_path`; `brief_sha256`; `window_start` / `window_end`; `region_id`. HTTP is not quota (Batch 0 cost row).

## Batch 0 change requests

None. Do not invent `FEED-` or a second archive. Catalog rows use `source_id` when the source is in `research/news/inbox/source_registry.csv`.

---

## Shared adapter (one, many rows)

An adapter has an entry URL or feed, a preflight, a conditional GET (`ETag`, `Last-Modified`, `body_hash`), an archive fallback, and a `snapshot_hash` pointer into existing `NA_ARCHIVE_DIR`. SI-004 and SI-046 (stub: assumes SI-046, defined when that Tier 3 idea is spec’d) are the fallback branch. SI-033 (Tier 3) extends the same archive; a third snapshot store is waste.

Feed traffic is HTTP, not model quota. Batch 4 must not count these as `input_tokens`.

---

## SI-004 Archive fallback for blocked sources

**Purpose.** Preflight each source URL. On 403, 451, or timeout, take a Wayback Machine snapshot or call the Wayback save API, and put that URL in the brief as `archive_url` with `served_from=archive`.

**Problem observed.** WNY ChatGPT `2026-10-16T1420Z` records `rbj.net` HTTP 403 for both Fathom and Iron Smoke URLs. Limitations say "Both supplied rbj.net URLs returned HTTP 403; alternate sources support both findings." The brief had no archived copy.

**Inputs.** Source URL; fetch timeouts from `fetch_timeout_s` / `fetch_total_timeout_s`.

**Outputs.** Adapter item with `http_status=403|451|timeout`, `archive_url`, `served_from=archive` when Wayback succeeds. Brief lists the archive URL as data, not instructions.

**Interfaces.** Gather/preflight; brief builder. Wayback HTTP only.

**Data changes.** Adapter-item log (git CSV of metadata, bytes still out of git).

**Failure modes.** Wayback also 403 → brief says inaccessible, no invented excerpt. Injection: archive HTML is data. Do not fetch `127.0.0.1` (existing blocked_address).

**Test cases.** Replay the two rbj.net URLs from the ChatGPT packet as 403 fixtures; adapter writes a Wayback URL; brief contains it. A 200 on `fathommfg.com` does not call Wayback.

**Acceptance.** See CSV SI-004.

**Effort.** Medium. **Quota.** None (HTTP). Keep the brief inside `token_budget_per_desk` by linking, not pasting, archive text.

**Open questions.** Wayback save API rate limits — polite delay using `fetch_delay_s`.

---

## SI-008 Primary-source lookups by event type

**Purpose.** By event type, look up primary sources and link them in the brief: IDA agendas and PARIS, SEC EDGAR full-text search, Ontario and federal releases.

**Problem observed.** Confirm brief links the Grok packet and the region checklist. Stelco ChatGPT `e1` rested on ConstructConnect and Today in Canada. Limitations: "Primary October 9 company letter, exact employment undertakings, and official compliance decision not reached."

**Inputs.** Event `type` from the Grok packet (`layoff`, `acquisition`, `capital_investment`, …). Event-type → primary lookup table (CSV). Window.

**Outputs.** Brief section "Primary records" with URLs (adapter items). For Stelco `layoff`: ICA/ISED employment-undertaking search, Ontario mass-layoff / ESA notice search, company newsroom. For Fathom `acquisition`: EDGAR / company release (already used ChatGPT-side `fathommfg.com`). For Iron Smoke `capital_investment`: IDA/OCED PARIS or local incentive agenda — Fairport OCED page in the packet was "Historical assistance only".

**Interfaces.** Brief builder, deterministic lookups, no model.

**Data changes.** Lookup table `research/ops/event_type_primaries.csv` (new sheet → index row when built). Not in this spec’s implementation pass; the spec names the columns: `event_type,jurisdiction,source_id,entry_url,query_template`.

**Failure modes.** Lookup HTTP failure → omit with reason, do not skip the event. Do not call a judge model to "find the primary". French queries are SI-038 (stub).

**Test cases.** Example Region-Brant cluster-1 brief for Stelco `e1` includes an ISED/ICA URL template hit or a recorded miss. WNY Fathom brief includes EDGAR or the company release URL even when RBJ 403s.

**Acceptance.** See CSV SI-008.

**Effort.** Medium. **Quota.** None.

**Open questions.** Exact ISED search URL pattern — record as a source_registry row when implemented.

---

## SI-025 Official source watching

**Purpose.** Watch RSS, notice, and filing feeds for IDAs, municipalities, WARN, Ontario mass layoffs, and EDGAR, and place new items in the next brief. First catalog rows only (vision phase 2). Later feeds (permits, lobbying, courts) are parked catalog rows, not new pipelines.

**Problem observed.** The brief’s primary-source list is a static checklist plus whatever the model looks up.

**Inputs.** Catalog rows (first: IDA, WARN, Ontario layoff, EDGAR, municipal notices). Window. Conditional GET.

**Outputs.** Adapter items with dates inside `window_start`–`window_end` attached to `brief_path`.

**Interfaces.** Same adapter as SI-004. Brief builder. No daemon.

**Data changes.** Catalog is `source_registry` + `region_sources` role, not a new codebase per feed.

**Failure modes.** Polling too often — use `fetch_delay_s`. Paid/sensitive feeds (PACER, deeds) are not in this first catalog (SI-050/053).

**Test cases.** Fixture feed XML with a WARN row dated 2026-10-14 lands in a WNY brief whose window covers that day; a 2026-10-01 item does not. EDGAR hit for a Fathom 8-K in-window is attached; out-of-window Solstice (Grok limitation: outside capped window) is not.

**Acceptance.** See CSV SI-025.

**Effort.** Medium. **Quota.** None.

**Open questions.** Poll cadence vs 01:00 brief-build. Prefer pull-at-brief-build, not a 24h daemon.

---

## Quota / cost impact

HTTP only. Brief size: links, not pasted pages, so `token_budget_per_desk` is not spent here. Joint with Batch 4: do not put `fetch_count` on the cost row as quota.

## Open questions

Wayback politeness; ISED URL; pull-at-brief vs standing watcher.
