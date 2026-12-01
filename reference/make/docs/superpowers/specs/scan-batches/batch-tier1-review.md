> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../../../../docs/IMPORT-POLICY.md).

# Tier 1 review spec — SI-003 and SI-009

Status: spec (2026-10-17). Consumes only Batch 0 names.
Vision groups E (judgment rules) and A (packet contract, repair limits).
Not Batch 0: these are review-time rules on top of the ingest contract.
Assumes: Batch 0 provenance, confidence vocabulary, one schema; Batch 1 `county_confidence` and `event_id` (stubs allowed).

Fixtures: `origin/news/2026-W42`.

---

## Batch 0 names used

Finding `confidence` `low|medium|high`; `flag_types`; `public_source_types`; `packet_path`; `region_id`; `review_trust_*`; mask groups (not applied here).

## Batch 0 change requests

None. `correction`, `update`, `clarification`, `retraction`, and `unconfirmed` are in `controlled-values.json` (owner 2026-10-17). Stelco `exports_scope` maps to `correction`. `embargo_lifted` was considered and not added.

---

## SI-003 Post-commit judgment review

**Purpose.** After a packet commits, morning review gets a queue of judgment findings: unconfirmed county on a multi-site event, conflict vs correction vs the other newsroom flags, and `source_type` checked against `public_source_types`.

**Problem observed.** Packet check leaves an unconfirmed county on a multi-site event, had no `correction` flag, and leaves `source_type` as free text.

W42:

- Fathom ChatGPT `e1`: `county=Monroe County`, flags `gap/publication_time` and `identity_unresolved/facility_county`. TCS Electronics E0027 is Ontario County (edge). Queue as `unconfirmed` / `county` (and keep identity_unresolved for the registry match).
- Stelco ChatGPT `e1`: `conflict/employment_undertaking_compliance` stays **conflict**. `conflict/exports_scope` (58% cold-rolled/coated to the US, not company-only or all steel) **maps to `correction` / `exports_scope`**.
- ChatGPT sources use `source_type` `company_release`, `news_report`, `government_release` — not the `public_source_types` enum (`company`, `news`, `government`, …).

**Inputs.** Committed packet; Batch 1 pre-pass if present (stub: assumes `county_confidence` and per-site county rows, defined in Batch 1); `controlled-values.json`.

**Outputs.** Queue rows (not packet edits): `packet_path`, local `ref`, `event_id` when minted, rule id (`unconfirmed` | `conflict` | `correction` | `source_type`), detail. Morning review (SI-036, Batch 3) reads this queue.

**Interfaces.** Packet-check workflow after commit, deterministic, zero tokens. Does not rewrite the packet.

**Data changes.** Queue CSV e.g. `research/news/review/judgment_queue.csv`. No schema fork.

**Failure modes.** Geocoder papers over multi-site (forbidden). Treating Stelco `exports_scope` as `conflict` after this mapping. Treating ICA employment-undertaking disagreement as `correction`. Auto-mapping `company_release` → `company` in a repair commit (SI-009). Rewriting W42 packets in this pass (Issue 2 ships; queue maps flags, packets stay).

**Test cases.**

1. Fathom ChatGPT `e1` queues as `unconfirmed` / `county` because Farmington/Ontario County is a second site. Grok Fathom `e1` with a single Monroe string and three acquired firms also queues unless pre-pass lists all sites as Monroe with high `county_confidence`.
2. Stelco `conflict/exports_scope` on ChatGPT `2026-10-16T1421Z` queues as `correction` / `exports_scope`. `conflict/employment_undertaking_compliance` queues as `conflict`.
3. `source_type=company_release` queues as `source_type` against `public_source_types`.
4. Iron Smoke ChatGPT `e2` with a single Fairport/Monroe site and `county_confidence` high does not queue `unconfirmed` / `county`.

**Acceptance.** See CSV SI-003.

**Effort.** High (queue + rules). **Quota.** None.

**Open questions.** Exact `source_type` map (`company_release` → `company`) is a data fix for a later normalizer **proposal** shown to a person, not an automatic rewrite.

---

## SI-009 Strict per-desk output schema and repair

**Purpose.** Enforce one packet schema plus desk profile checks (allowed tools, languages, core counties). On push, a repair job rewrites only what `packet_normalize.py` already does (trim, drop forbidden nulls, reorder keys). Repair is a separate commit. A model rewrite on push is refused.

**Problem observed.** Desks share one schema. Drift is repaired by hand or the check fails inside the same commit. Vision: do not fork `packet.schema.json`. Expanding repair past the normalizer will "fix" judgment errors into the packet.

**Inputs.** Packet; `region_profiles.csv` (tools, languages); `intel/region_counties.csv` (core list for profile checks).

**Outputs.** Check failures for profile drift. Mechanical repair commit from the existing formatter. No model call.

**Interfaces.** `.github/workflows/packet-check.yml` (already runs the formatter). Keep the pattern; do not add an AI repair job.

**Data changes.** Profile-check functions only. No per-desk schema file.

**Failure modes.** "Repair" that maps `company_release` to `company`, fills blank county from SI-007, or clears flags. Those fail the check and wait for a person.

**Test cases.**

1. ChatGPT `source_type=company_release` fails check (or SI-003 queues it); `packet_normalize.py` leaves the string unchanged.
2. A packet whose `run.tool` is not in the region profile’s tools list fails.
3. Example Region-Brant packet with `language=de` on an article fails the profile language check (`en`,`fr`).
4. Formatter still trims whitespace and reorders keys; that commit stays separate from the author’s packet commit when the workflow already does that.

**Acceptance.** See CSV SI-009.

**Effort.** Medium. **Quota.** None.

**Open questions.** Owner decision 1 in the vision: per-desk schema files vs one schema plus profile checks. This spec follows the vision (one schema).

---

## Quota / cost impact

None. Both ideas are deterministic review.

## Open questions

Exact `source_type` map (`company_release` → `company`) is a proposal to a person, not an automatic rewrite. Flag set is closed.
