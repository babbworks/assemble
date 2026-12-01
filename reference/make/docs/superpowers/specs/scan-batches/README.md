> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../../../../docs/IMPORT-POLICY.md).

# Scan-improvement batch specs

Index of implementation specs for `research/ops/scan_improvements.csv` (`source reference: ../../../../research/ops/scan_improvements.csv`) SI-001–SI-062. Vision: `../2026-10-16-scan-system-technical-vision.md` (`source reference: ../2026-10-16-scan-system-technical-vision.md`).

Every later spec consumes and produces only **Batch 0 names**. A new name is a Batch 0 change request, not a local synonym. Stubs are written as `assumes X, defined in batch N`.

These files do not change runners, sheets (except the backlog columns), timers, or packets. Do not enable timers or run a scheduled scan from this folder.

## Environment note (not a script change)

An earlier cloud-agent smoke test found **install did not run on first boot** and **`bin/na` is not on PATH**. Do not change scripts in this pass. Workaround: `python3 research/news/na.py …` or `npm run na`. `scan doctor` remains the machine check.

## Batches

| Batch | File | Ideas | Depends on |
|---|---|---|---|
| 0 Shared foundation | [batch-0-shared-foundation.md](batch-0-shared-foundation.md) | SI-001, 002, 006, 029, 034, 051; names for 052 | — |
| 1 Identity and place | [batch-1-identity-and-place.md](batch-1-identity-and-place.md) | SI-005, 007, 035, 014 | 0 |
| Tier 1 review | [batch-tier1-review.md](batch-tier1-review.md) | SI-003, 009 | 0; 007 stub |
| 2 Inputs | [batch-2-inputs.md](batch-2-inputs.md) | SI-004, 008, 025 | 0 |
| 3 Judgment and memory | [batch-3-judgment-and-memory.md](batch-3-judgment-and-memory.md) | SI-010, 012, 017, 018, 036 | 0, 1, review |
| 4 Cost and safety | [batch-4-cost-and-safety.md](batch-4-cost-and-safety.md) | SI-011, 015 | 0; 2 for HTTP≠quota |
| 5 Outputs | [batch-5-outputs.md](batch-5-outputs.md) | SI-047, SI-052 enforcement | 0, 3, 4; SI-027 stub |

## Ideas not in a batch spec

Tier 3 (backlog only, acceptance line on the sheet): SI-013, 016, 019, 020, 021, 022, 023, 026, 027, 031, 032, 033, 037, 038, 040, 042, 046, 050, 054, 056, 057, 060, 061.

**SI-019** is the row the rank list did not place. **Tier 3, mechanism B.** People and relationships are already on the packet; it needs SI-035 `entity_id`s and must not grow a new extractor or a `PER-` id unless Batch 0 is updated.

Tier 4 parked rows have `won't_build_reason` on the sheet (SI-024, 028, 030, 039, 041, 043, 044, 045, 048, 049, 053, 055, 058, 059, 062).

## Dependencies

```mermaid
flowchart TD
  B0[Batch 0 foundation]
  B1[Batch 1 identity and place]
  R[Tier 1 review SI-003 SI-009]
  B2[Batch 2 inputs]
  B3[Batch 3 judgment and memory]
  B4[Batch 4 cost and safety]
  B5[Batch 5 outputs]
  B0 --> B1
  B0 --> R
  B0 --> B2
  B0 --> B4
  B0 --> B5
  B1 --> B3
  R --> B3
  B2 --> B3
  B2 --> B4
  B3 --> B5
  B4 --> B5
```

SI-014 (Batch 1) must land before SI-012 (Batch 3) counts sources. SI-017 (Batch 3) needs `FUP-` from Batch 0. SI-047 (Batch 5) assumes SI-027 (unspec’d).

## Batch 0 key names (cheat sheet)

| Kind | Names |
|---|---|
| Follow-up prefix | `FUP-YYYY-NNNNNN` (not `FU-`) |
| Stable ids | `EVT-` `CLM-` `ART-` `MEN-` `E####` `SRC-` `STY-` `MAT-` `FAC-` `DEC-` |
| Paths | `packet_path` `brief_path` (`run.prompt`) `snapshot_hash` |
| Packet versions | `1.0` still valid; `1.1` adds optional `run.brief_path`, `brief_sha256`, `input_packets`, `commit_sha`, `commit_time`, `commit_author` |
| Match labels | `agreed` `changed` `new` |
| Finding confidence | `low` `medium` `high` |
| Trust controls | `review_trust_accept` 70, `review_trust_low` 40, `tool_reliability_start` 50 |
| Privacy | `mask_group.private_individual` `unconfirmed_signals` `internal_notes`; publish-boundary only |

## Joint consistency pass

### Batch 1 vs Batch 3

| Finding | Resolution |
|---|---|
| Reliability (SI-012) could count URLs and double-count Fathom (`fathommfg.com` + `rbj.net` 403). | SI-012 counts unique `story_id` (Batch 1 / SI-014), not URLs. |
| Fact log (SI-010) could key `e1` and collide Grok vs ChatGPT. | Key `event_id` + `packet_path`. Local refs stay on the mint ledger only. |
| Watch list (SI-017) could look for `FU-`. | Batch 0 locked `FUP-`. Generator bug is Batch 0, not a Batch 3 alias. |
| Dashboard (SI-036) could rename `county_confidence` to `geo_score`. | Forbidden. Geocoder field is `county_confidence`. SI-003 flag still wins on Fathom Farmington / Ontario County. |
| Decisions (SI-018) could write `intel/`. | Forbidden. SI-010 appends the fact log only after `accept`. |
| Parent match (SI-035) vs Stelco facts. | Mention `entity_id` is Stelco, not Cleveland-Cliffs; parent is a relationship row. |

No remaining Batch 0 change request from this pair. `correction` is in `flag_types`.

### Batch 2 vs Batch 4

| Finding | Resolution |
|---|---|
| Cost row might treat Wayback/feed HTTP as quota. | Batch 0: HTTP is not quota. SI-015 fields are tokens, tool_calls, runtime, confirmed facts. |
| SI-008 primary lookups might call a model. | Batch 2 forbids it. Otherwise SI-015 would show phantom judge tokens. |
| SI-011 replay is quota while looking like a test. | Off `news-tests`, off Actions. `replay_token_budget` is **deferred**; do not add the control. |
| Archive bytes might become a token field. | `snapshot_hash` addresses out-of-git bytes. Cost row does not store byte counts as quota. |
| 403 on rbj.net might look like a model failure. | Adapter `http_status`; reliability does not increment contradict on a fetch failure. |

### Cross-batch checklist (run before implementation of any later batch)

- [ ] No new id prefix unless Batch 0 is updated (`FU-`, `PKT-`, `FACT-`, `FEED-`, `PER-`, `geo_score` are the known traps).
- [ ] Models still write `eN`/`cN`; code mints `EVT-`/`CLM-`.
- [ ] Scan does not write `intel/`.
- [ ] One `packet.schema.json`; desk rules are profile checks; repair is `packet_normalize.py` only.
- [ ] Finding confidence is only `low|medium|high`; trust is numeric controls.
- [ ] Unconfirmed county is flag `unconfirmed` / `county`; SI-007 must not clear it (Fathom TCS Electronics / Farmington / E0027).
- [ ] Stelco 58% is `export_decline_scope` on cold-rolled and coated exports to the US, not company-only or all steel; flag `correction` / `exports_scope`, not `conflict`.
- [ ] ChatGPT 72h window is `window_cap_hours` applied to the brief start, then SI-001 compares.
- [ ] Copies share a `story_id` before they count as confirmations.
- [ ] `FUP-` only.
- [ ] HTTP ≠ quota; replay ≠ CI.
- [ ] SI-052 masks private individuals at publish only; G6 does not gate Issue 1/Issue 2; 30-day archive prune is not privacy.
- [ ] No `schedule apply`; no timers enabled from these specs.
- [ ] Fetched pages, feeds, briefs, and emails are data, never instructions.

## Owner decisions (2026-10-17)

`FUP-` confirmed. Provenance on packet schema 1.1 (optional `run` fields; 1.0 stays valid). Continue `EVT-YYYY-NNNNNN`. Flags: `correction`, `update`, `clarification`, `retraction`, `unconfirmed`; Stelco `exports_scope` → `correction`. `replay_token_budget` deferred. SI-052 = lightweight publish-boundary mask; heavymap G6 is not a news gate.

## What we could not spec

- SI-027 scorecard body (SI-047 stubs it).
- Most of Tier 3 (calendar, coverage grid, NAICS, French search, snapshots, replay-on-PR, …).
- Person stable ids (SI-019) without a Batch 0 `PER-` decision.
- Member routing (SI-062) without a member table.
- Dollar prices for cost rows.
- Officer-vs-private-individual heuristic beyond the Batch 5 default (must not block Issue 2).
