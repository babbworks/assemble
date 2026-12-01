> **Imported reference — working-file-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# 30: Levels of analysis permission

Status: v1 2026-11-12 (example-host-a). Written from the owner's notes on Desk cards C-0013 and C-0030 (tracker X-35). Not built. One owner decision is on the Desk.

## 1. The need, in the owner's words
Articles are rich: they name other organisations, programs, investments and policy, and a scan cannot always say what they definitively are. The owner wants to see such items presented as best-effort analysis, with potential correlations and connections, so a person can confirm or comment, and so review can be done by hand or answered in Operator ("is this a division name?"). Different levels of permitted or approved analysis.

## 2. Four levels
| Level | Meaning | Example | May feed |
|---|---|---|---|
| `stated` | the source says it, quotable | "Stelco confirmed 175 layoffs" | store, publication |
| `derived` | worked out from stated facts by a rule | total of two stated amounts | store, publication with the working shown |
| `inferred` | a best-effort reading no source states | "Rotary and Mission Systems is a division of Lockheed Martin Global" | the store as an open doubt; Desk confirm card; internal profiles only; never publication until confirmed |
| `question` | something worth finding out, no answer yet | "who are the other ten recipients?" | gap register and sweeps |

Confirmed `inferred` items become `stated` with the owner as the source of record. Rejected ones are kept as rejected, so they are not proposed again.

## 3. How it fits what exists
- The store already holds `inferred` entity matches: they are the `doubts` table (subject_kind `company`, three levels, open or settled by a person, high doubt held back from publication). The proposal is to generalise it, not add a second mechanism: `subject_kind` also takes `alias`, `lineage`, `facility`, `program`, `policy`, with `candidate_id` naming the related thing and `reasons` the evidence.
- `question` items are gaps (the gap register, types already include relocation, recall, incomplete list).
- The Desk is the confirm surface (cards with the evidence link, Confirm, Different, Unsure), and answers become store rows with the owner's verified identity.
- Extraction gives each item its level at the source: a new `analysis_level` column on claims and mentions, defaulting to `stated` for legacy rows so nothing existing changes.

## 4. Rules
1. The level is stored with the item and is never raised by a later step without a person (stated can only be set by a source quote or a confirmation).
2. Publication reads `stated` and `derived` only; the existing publish gate on open high doubts stays.
3. A confirm card shows the evidence link and the exact claim; one click records the answer; nothing else changes until an agent previews the resulting store change.
4. Every level change is a history row (who, when, from what evidence).

## 5. Build order
1. Vocabulary (`analysis_levels`) and `analysis_level` defaults, no behaviour change.
2. Generalise `doubts` subject kinds; `store doubts` and the Desk doubt cards handle non-company subjects.
3. A `desk from-inferences` generator for open `inferred` items; confirmed ones write the lineage, alias or facility row through the existing previewed `store add`.
4. Extraction recipes emit levels (X-34); until then inferred items come from matching (already) and from owner notes.

## 6. Decision for the owner
DEC-31: build this by generalising the existing doubts table (recommended), or add a separate inferences table, or wait until extraction exists. See the Desk card.
