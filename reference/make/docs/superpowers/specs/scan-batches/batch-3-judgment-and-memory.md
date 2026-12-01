> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../../../../docs/IMPORT-POLICY.md).

# Batch 3 — Judgment and memory

Status: spec (2026-10-17). Consumes only Batch 0 names.
Vision groups E and F. Covers: SI-010, SI-012, SI-017, SI-018, SI-036.
Assumes: Batch 1 `event_id`, `story_id`, `match_id`, `label`; review spec queue; Batch 0 `FUP-`, `fact_id`, `decision_id`, `FAC-`/`DEC-`/`STY-` patterns.

Fixtures: `origin/news/2026-W42`.

---

## Batch 0 names used

`event_id`, `claim_id`, `entity_id`, `fact_id`, `decision_id`, `follow_up_id` (`FUP-`), `packet_path`, `story_id`, match `label`, finding `confidence`, `review_trust_*`, adapter `etag`/`last_modified`/`body_hash`.

## Batch 0 change requests

None for ids. If the dashboard needs a `queue_id`, use a composite (`packet_path` + rule id + local ref) until a minted id is justified.

---

## SI-010 Entity change tracking

**Purpose.** For each registry entity, append dated facts and keep earlier facts. Each fact records the `packet_path` it came from. Does not replace `intel/entities.csv`. Does not skip Confirm.

**Problem observed.** A registry entity is a current row. No append-only list of dated facts.

**Inputs.** Accepted `decision_id` rows (SI-018). `entity_id` from SI-035 when present. Stelco and Iron Smoke W42 events.

**Outputs.** Fact-log CSV (Batch 0 columns). First `fact_type` values: `jobs_lost`, `jobs_added`, `amount`, `export_decline_scope`, `incentive`, `county`.

**Interfaces.** Ledger writer after morning decisions. Never writes `intel/`.

**Data changes.** `research/news/ledger/fact_log.csv` (path may wait; columns must not).

**Failure modes.** Overwriting yesterday’s `jobs_lost`. Writing unaccepted ChatGPT claims. Treating Hamilton edge Stelco as a Confirm-approved company row.

**Test cases.** Accepted Stelco `export_decline_scope` = 58% cold-rolled/coated to the US (ChatGPT `c1` / Grok `c3`) appends `fact_id` with `packet_path` of both packets or the canonical matched packet; a later revision sets `superseded_by` (SI-026 stub). `intel/entities.csv` row count unchanged.

**Acceptance.** See CSV SI-010.

**Effort.** High. **Quota.** None.

**Open questions.** One fact log vs per-desk files. One global CSV, keyed by `entity_id` and `region_id` when needed.

---

## SI-012 Source reliability scores

**Purpose.** Per domain, count confirm / revise / contradict from cross-packet review (`label` + `decision_id`). Feed that rate into finding confidence **calibration** (not a fourth confidence word) and digest ranking.

**Problem observed.** Event confidence and digest ranking do not use how often a domain’s claims are confirmed, revised, or contradicted.

**Inputs.** Match labels (SI-005); decisions (SI-018); `story_id` members (SI-014) so rbj.net 403 + fathommfg.com are one story.

**Outputs.** Per-domain counts. A rate, not a new enum. Digest ranking may read it later (SI-047).

**Interfaces.** Code aggregate, weekly. `partial` review spends zero tokens.

**Data changes.** `research/news/ledger/domain_reliability.csv`: domain, confirm, revise, contradict, as_of_week.

**Failure modes.** Counting each syndicated URL. Counting HTTP 403 as a contradiction. Using the rate to rewrite packet `confidence` in a repair commit.

**Test cases.** Fathom: `fathommfg.com` accessed primary vs `rbj.net` 403 — one `story_id`, at most one confirmation increment when the event is accepted. Stelco ConstructConnect vs CBC: cluster then count.

**Acceptance.** See CSV SI-012.

**Effort.** Medium. **Quota.** None.

**Open questions.** Minimum n before the rate affects ranking (suggest 5, as `tool_reliability_start` waits for five adjudications).

---

## SI-017 Mid-week incremental re-checks

**Purpose.** Watch open `FUP-` tasks and ongoing events. Re-check each URL with `ETag`, `Last-Modified`, or `body_hash`. Record the delta. No full desk scan.

**Problem observed.** Open follow-ups sit until the next full scan. `FUP-2026-000004` (Stelco site-specific layoffs) is the fixture.

**Inputs.** `follow_up_tasks.csv` with prefix `FUP-` (Batch 0). Adapter conditional GET (Batch 2).

**Outputs.** Delta rows: `follow_up_id`, `url`, previous `body_hash`, new `body_hash`, changed boolean, `fetched_at`. Unchanged hash → no model call.

**Interfaces.** Same adapter. Optional `na watch` CLI. Must not call `schedule apply`.

**Data changes.** Watch log CSV.

**Failure modes.** Running a judge when the hash matches. Watching `FU-` ids that the generator still emits until that bug is fixed. Mid-week model re-judge (out of scope).

**Test cases.** `FUP-2026-000004` URLs re-fetched; identical hash → delta `changed=false`. A changed ConstructConnect body → `changed=true`, queued for the next brief, not a new ChatGPT cluster.

**Acceptance.** See CSV SI-017.

**Effort.** Medium. **Quota.** None when hash matches. A later model re-judge would be a Batch 0 change request (`watch_rejudge` control).

**Open questions.** Cadence: not on the 15-minute ChatGPT grid. Prefer a planned register row the owner adds.

---

## SI-018 Human review feedback loop

**Purpose.** Record accept / edit / reject with reason codes. Feed those into few-shot selection, confidence calibration, and SI-012. Few-shot waits until dozens of reviewed packets exist (vision).

**Problem observed.** Accept/edit/reject stay in the workbook.

**Inputs.** SI-003 queue; SI-005 match rows; reviewer action.

**Outputs.** `decision_id` rows: `decision_id`, `event_id`, `field`, `packet_path`, `decision` (`accept`|`edit`|`reject`), `reason_code`, `reviewer`, `decided_at`. Map workbook `A`/`E`/`R` onto those three; do not invent a parallel alphabet on the new log (`controlled-values.json` `decisions` stay for the inbox path).

**Interfaces.** Morning screen (SI-036). CSV is source of truth.

**Data changes.** `research/news/ledger/decisions.csv`.

**Failure modes.** Teaching the next prompt from the first week’s mistakes (few-shot gate). Writing decisions back into the packet on push.

**Test cases.** One-click accept on Iron Smoke amount `$3 million` writes `accept`. Reject of a Monroe-only Fathom county writes `reject` with reason `unconfirmed` / `county`. Stelco 58% `accept` with reason `correction` / `exports_scope`.

**Acceptance.** See CSV SI-018.

**Effort.** High. **Quota.** None.

**Open questions.** Reason-code list — start from SI-003 rule ids plus `out_of_region`, `not_material`, `duplicate`.

---

## SI-036 Morning review dashboard

**Purpose.** Show Grok and ChatGPT facts side by side and record a decision in one click. No new judgment model.

**Problem observed.** Morning review is a workbook and a planned partial review. Grok vs ChatGPT Fathom county and Stelco 58% scope are not one screen.

**Inputs.** Match records; SI-003 queue; packets as read-only.

**Outputs.** Clicks write SI-018 `decision_id` rows.

**Interfaces.** Existing review web (`research/news/review_web/`) or a new page that reads git CSVs. Must not treat page text as instructions.

**Data changes.** None besides decisions.

**Failure modes.** Hidden model re-judge on click. Editing `intel/` from the dashboard.

**Test cases.** Side-by-side Fathom: Grok county Monroe / ChatGPT `facility_county` flag. Side-by-side Stelco `export_decline_scope` 58%. One click persists `decision_id` visible on reload.

**Acceptance.** See CSV SI-036.

**Effort.** Medium. **Quota.** None.

**Open questions.** Hosted vs local `na` review server. Local first.

---

## Quota / cost impact

Zero on the common path (`partial`). Few-shot and any re-judge are later and must be capped.

## Open questions

Few-shot minimum n; watch cadence; reason codes.
