> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../../../../docs/IMPORT-POLICY.md).

# Batch 5 — Outputs

Status: spec (2026-10-17). Consumes only Batch 0 names.
Vision group H (surfaces + privacy). Covers: SI-047, and SI-052 enforcement.
Assumes: Batch 0 mask groups and privacy control_ids; Batch 3 fact log and decisions; SI-027 desk scorecard (stub).

Fixtures: 2026-W42 packets as the week a Sunday roll-up would summarize; no digest has been delivered yet (SI-024 parked).

---

## Batch 0 names used

`event_id`, `entity_id`, `fact_id`, `decision_id`, `packet_path`, `region_id`, `mask_group.private_individual`, `mask_group.unconfirmed_signals`, `mask_group.internal_notes`, `privacy_apply_export_strip`.

## Batch 0 change requests

None. Do not invent a member table (SI-062 parked). Do not import heavymap G6 as a news gate.

---

## SI-047 Weekly Desk roll-up

**Purpose.** On Sunday, write a desk roll-up markdown page that research and analysis layers read. They do not re-open raw packets.

**Problem observed.** Sunday has week-open and week-close. It does not write a desk summary.

**Inputs.** Fact log (SI-010); decisions (SI-018); match agreement rates (SI-005); cost rows (SI-015); coverage cells (SI-016 stub); **assumes SI-027 scorecard**, defined when that Tier 3 idea is spec’d. Until SI-027 exists, the roll-up lists the available inputs and leaves scorecard cells marked `assumes SI-027`.

**Outputs.** `research/news/rollups/<week>/<region_id>.md` (or `intel/` is forbidden — keep under `research/news/`). Sections: accepted `event_id`s, open `FUP-` tasks, agreement rate, cost vs `token_budget_per_desk`, coverage holes (stub).

**Interfaces.** `na week close` or a Sunday job already on the register. Must not call `schedule apply`. Must not enable timers.

**Data changes.** Generated markdown; git. Not a workbook.

**Failure modes.** Re-quoting packet signals into the roll-up (strip `mask_group.unconfirmed_signals`). Publishing private-individual contacts. Treating roll-up as a second packet schema. Holding Sunday close for G6.

**Test cases.** For `2026-W42` / `us-ny-western-new-york`, the page cites Fathom and Iron Smoke by `event_id` once matched, not as two Grok+ChatGPT copies. For `ca-on-example-region-brant`, Stelco `export_decline_scope` 58% appears as an accepted or queued fact with scope language, not as "Stelco lost 58% of all exports". Cost section readable without the Codex 4.69M run being mis-attributed to Grok.

**Acceptance.** See CSV SI-047.

**Effort.** Medium. **Quota.** None. Digest generation stays the planned 06:30 job; this is Sunday.

**Open questions.** SI-027 is not in a batch. Roll-up ships with a stub scorecard rather than blocking.

---

## SI-052 Retention and privacy policy in code (enforcement)

**Purpose.** At the **publish boundary only**, mask private individuals’ names and contacts. Do not gate Issue 1 or Issue 2. Business and public-official information publishes normally.

### What heavymap D-13 and G6 actually say

Read 2026-10-17 from `example-organization/heavymap` (`docs/for-humans/GLOSSARY.md`, `docs/for-agents/HARD-RULES.md`, `heavymap-planning/DATASET-ROUTINE.md`, `heavymap-planning/OPEN-DECISIONS.md`, canonical D-13 in `first-attempts/example-region-atlas/TECHNOLOGY-DECISIONS.md`).

**Canonical D-13** (`TECHNOLOGY-DECISIONS.md`, 2026-09-23). Parcel GIS owner-of-record columns (`PRIMARY_OWNER` on NYS Tax Parcels, Example Region County `OwnrName` / `own_street_address` / `own_city_state_zip`, Rochester `OWNERNME1`, …). A first catalog pass said “drop before any public-facing use.” **That was wrong.** Chosen: **full precision at ingest; masking is a presentation-layer decision made later.** `sensitivity_flag` means “needs a tiering decision,” never “delete this column.” Presentation tiers (anonymous / authenticated / paid) and the mask mechanism are deferred. A per-source legal check before shipping owner identity is still future work.

**Operational D-13** (glossary + HARD-RULE 2; stricter than the 2026-09-23 text, and the rule agents actually follow). Pull all fields, including owner names (`outFields=*`). Raw data stays local, never in git. Identifying or personal information is **screened at the publish/display boundary** (tiles, site, UI, exports), not at pull time. Until `access_tier` exists, identifying fields default to screened. Ontario roll numbers, tax/property class, and parcel civic addresses may be shown (HARD-RULE 4). In sheets/docs/PRs, record field **names only**, never values. OPEN-DECISIONS item 3 (still open): how a future private ingest would work; until then, publish none of those owner values. Glossary D-13: the proposed presentation tiers **do not authorize publishing owner values**.

**G6** (glossary; HARD-RULE 3; OPEN-DECISIONS item 6). HeavyMap **atlas publication gate**. Glossary: “Until Example Owner decides it is open, nothing may be surfaced or published.” HARD-RULE 3: treat G6 as closed; do not add publish or deploy tooling ahead of that decision. OPEN-DECISIONS item 6: **what opens G6 and who records that decision is still undefined.**

**Do they apply to na-research news?** D-13 / HARD-RULE 2’s *shape* (retain inside the system, mask at the edge) is the analogue. G6 / HARD-RULE 3 is an atlas-wide freeze and does **not** apply as a news Issue gate. Issue 1 is already out. Issue 2 for Western New York must ship this weekend. Importing G6 here would be a burdensome publishing blocker and is **out of scope**. Parcel `PRIMARY_OWNER` is not a packet field. Public officials and company officers in news copy are not heavymap owner-of-record columns.

**Problem observed.** The backlog treated “D-13” and “pre-G6” as labels this repo could encode. They are heavymap atlas rules, not Regional Desks issue gates.

**Inputs.** Packet / roll-up / site export at publish time. `mask_group.private_individual`. `privacy_apply_export_strip` on.

**Outputs.** Public copy with private-individual names/emails/phones removed. Company names, plant counties, Stelco/Fathom/Iron Smoke facts, Minister Joly, registry `entity_id`s remain. Signals still do not become site copy (`mask_group.unconfirmed_signals`).

**Interfaces.** Export/site builder only. Scan, confirm, and Issue 2 merge do **not** wait on this function. If the stripper is missing, **publish anyway** (fail open for shipping, then add the strip). That is the opposite of G6.

**Data changes.** No `privacy_retention_days` job. No expiry. 30-day archive prune is cache.

**Failure modes.** Holding Issue 2 for a privacy policy. Masking “Stelco” or “Fathom Digital Manufacturing” as PII. Masking a public official. Importing parcel-owner suppression into news. Treating empty `privacy_policy_ref` as a publish block.

**Test cases.** Public copy of NB ChatGPT `2026-10-16T1421Z` still contains Stelco, Hamilton, 58% cold-rolled/coated, and Joly. A planted personal email on a `people[]` row of a private individual (not a named officer) is absent from the public copy. WNY Issue 2 can ship with 1.0 packets that never ran this function.

**Acceptance.** See CSV SI-052.

**Effort.** Low (pure export function). **Quota.** None.

**Open questions.** Exact officer-vs-private-individual heuristic (role string contains CEO/minister/mayor vs a resident name). Default: if `people.role` is an official or company officer, publish; if empty and not a public figure, mask at export. Do not delay Issue 2 for that heuristic.

---

## Quota / cost impact

None. Surfaces read the ledger. Privacy strip is a function, not a gate.

## Could not spec

Scorecard body (SI-027). Member routing (SI-062). Officer-vs-private heuristic beyond the default above. Expiry — deliberately not spec’d.
