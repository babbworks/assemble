> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../../../../docs/IMPORT-POLICY.md).

# Batch 1 — Identity and place

Status: spec (2026-10-17). Consumes only Batch 0 names.
Vision groups B and C. Covers: SI-005, SI-007, SI-035, and Tier 2 SI-014.
Assumes: `event_id`, `claim_id`, `story_id`, `match_id`, `entity_id`, `packet_path`, match-record columns, `county_confidence` as a stored geocoder output (not a finding-confidence word). Defined in Batch 0.

Fixtures: `origin/news/2026-W42`.

---

## Batch 0 names used

`event_id`, `claim_id`, `article_id`, `mention_id`, `entity_id`, `story_id`, `match_id`, `packet_path`, `region_id`, match `label` (`agreed`|`changed`|`new`), `fact_type` names `county` / `export_decline_scope`, finding `confidence` `low|medium|high`.

## Batch 0 change requests

None. `county_confidence` is a geocoder field on the pre-pass record (`low|medium|high` plus a 0–1 score optional). It is **not** a new finding-confidence word and **not** review trust.

If SI-019 later needs a person stable id, that is a Batch 0 change request (`PER-` is not defined).

---

## SI-005 Cross-packet fact matching

**Purpose.** Normalize event facts and assign `event_id`. Diff each field between the Grok packet and the ChatGPT packet and label it `agreed`, `changed`, or `new`. Record agreement rates.

**Problem observed.** Grok and ChatGPT each write a packet for the same desk and window. Both WNY `e1` events are Fathom acquisitions and are not matched.

**Inputs.** Two packets for one `region_id` and overlapping window. Story clusters from SI-014 (`story_id`). Gazetteer from SI-007 (county strings already resolved when present).

**Outputs.** Match-record rows (Batch 0 shape). One `event_id` per matched pair. Agreement rate = agreed fields / (agreed+changed+new) per `event_id`.

**Interfaces.** `na match` (library + CLI). Zero tokens. Cheaper first cut already named in the post-scan review design: same URL and same window, in code. Field-level diff after that, still in code, on normalized claims.

**Data changes.** Mint ledger `research/news/ids/event_ids.csv` (Batch 0). Match CSV e.g. `research/news/ids/match_records.csv`.

**Failure modes.** False merge: key on URL plus normalized headline first; refuse a merge below a fixed similarity; a person can join; code is slow to join. Syndicated copies must already be collapsed (SI-014) or agreement rates lie.

**Test cases.**

1. WNY Grok `2026-10-16T0744Z` `e1` + ChatGPT `2026-10-16T1420Z` `e1` (Fathom) → one `event_id`. Headline/type `agreed`; ChatGPT flags `identity_unresolved/facility_county` vs Grok county `Monroe County` → `changed` on county/flag, not a `new` event.
2. Iron Smoke Grok `e2` + ChatGPT `e2` → one `event_id`, distinct from Fathom.
3. NB Grok `e1` + ChatGPT `e1` (Stelco). Claim Grok `c3` / ChatGPT `c1` `export_decline_scope` 58% cold-rolled and coated steel to the US → `agreed` on the figure; ChatGPT uncertainty "not company-only exports or all steel" → `changed` on `uncertainty_reason`, not a second event.
4. Do not match Fathom to Iron Smoke.

**Acceptance.** See CSV SI-005.

**Effort.** High. **Quota.** None.

**Open questions.** After twenty measured mornings, does ChatGPT still write a full packet? Keep full packets until those mornings exist (vision).

---

## SI-014 Near-duplicate story clustering

**Purpose.** MinHash or SimHash article text. Group near-duplicate copies into one `story_id` that lists each source. Copies are not separate confirmations.

**Problem observed.** Syndicated copies can each raise confidence. WNY ChatGPT `2026-10-16T1420Z` has Fathom on `fathommfg.com` (accessed) and `rbj.net` (HTTP 403). Those two URLs are one story.

**Inputs.** Article URL, title, and available text/dossier. Canonical URL helper already in `news_core`.

**Outputs.** `story_id`; member URLs; `source_id` when known. Match record and SI-012 (Batch 3) count unique `story_id`s.

**Interfaces.** Called before SI-005 field diff. No model.

**Data changes.** `research/news/ids/story_ids.csv`: `story_id,url,packet_path,article_ref,source_id`.

**Failure modes.** Joining two plant stories (vision). First version: same normalized headline + URL host family; refuse below a fixed Jaccard/SimHash distance. No merge across different `event_date` days without a person.

**Test cases.** Fathom company release URL + RBJ 403 URL → one `story_id`. Iron Smoke `rochesterbiz.com` + `rochesterbeacon.com` (ChatGPT `a2`/`a3`) → one `story_id` if similarity clears the bar, else two stories and SI-005 still matches the **event**. Stelco ConstructConnect + CBC → cluster test; do not treat as two confirmations of `export_decline_scope`.

**Acceptance.** See CSV SI-014.

**Effort.** Medium. **Quota.** None.

**Open questions.** Threshold value — start conservative; tune on W42 only after false-merge review.

---

## SI-007 Location resolution pre-pass

**Purpose.** Before judging, geocode place names with US Census TIGER and Statistics Canada geocoding to a county in `intel/region_counties.csv`, and store `county_confidence`. The model receives that county. The geocoder does not delete SI-003’s unconfirmed-county flag.

**Problem observed.** County on an event is a free string. Fathom ChatGPT `e1` is `county: Monroe County` with flag `identity_unresolved/facility_county` because TCS Electronics (registry `E0027`) is Farmington NY, Ontario County (edge), address 1124 Corporate Drive East. Grok assigned the whole deal to Monroe County / Rochester.

**Inputs.** Place strings (`location`, mention `reported_location`). Gazetteer `intel/region_counties.csv` (core/edge/excluded, FIPS/SGC). TIGER and StatCan HTTP.

**Outputs.** Pre-pass record: `packet_path` (or candidate URL), input string, `county_or_division`, `fips_or_sgc`, `region_id` status (`core`|`edge`|`excluded`), `county_confidence`. Multi-site: one row per site; do not collapse to one county.

**Interfaces.** Brief builder and/or gather attach the pre-pass. Judge sees it as data. Packet check / SI-003 still flags unconfirmed multi-site counties.

**Data changes.** Sidecar or CSV `research/news/geo/prepass.csv`. No `intel/` writes.

**Failure modes.** County force-fit (vision): two-site announcement must not become one county. HTTP failure → empty county, `county_confidence` empty, SI-003 flag wins. Excluded counties (Tompkins, Halton) are labelled excluded, not dropped silently.

**Test cases.**

1. "Rochester" / TCS Industries → Monroe County, core, FIPS 36055.
2. "Farmington NY" / TCS Electronics E0027 → Ontario County, edge, FIPS 36069. Not Monroe.
3. Stelco "Hamilton Works, Hamilton" + "Nanticoke" / "Lake Erie Works" → two rows (Hamilton core-or-edge per gazetteer: Hamilton is Example Region-Brant **edge**; Nanticoke is not a core county). Multi-site remains unconfirmed as a single county.
4. Fairport / Iron Smoke → Monroe County, core.

**Acceptance.** See CSV SI-007.

**Effort.** Medium. **Quota.** None (Census/StatCan HTTP, not model tokens).

**Open questions.** Cache policy for geocoder responses — use existing `NA_ARCHIVE_DIR`, no second store.

---

## SI-035 Entity name matching

**Purpose.** Match names to registry `entity_id` with a fuzzy name check, an address check, and a parent check.

**Problem observed.** Mention matching proposes an `entity_id` as a model string. ChatGPT Fathom limitation: "TCS Electronics Farmington registry match E0027 is unresolved; do not infer a Monroe County facility from metropolitan branding." Mentions on that packet have empty `proposed_entity_id` and `match_status: unresolved`.

**Inputs.** `intel/entities.csv`, aliases, mention `reported_name` / `reported_location` / `reported_website`, SI-007 county. Parent: Cleveland-Cliffs vs Stelco (NB mentions `Stelco Inc.` / `Stelco Holdings Inc.`).

**Outputs.** `proposed_entity_id`, `match_status` from controlled values (`proposed`, `unresolved`, `no_match`, `new_entity`, `facility`, `alias`, `incidental`), `match_confidence` `low|medium|high`. Code proposes; Confirm still approves before `intel/` changes.

**Interfaces.** Called during ingest or match, not inside the daily master judge (`entities_in_judge` proposed off).

**Data changes.** None to `intel/entities.csv`. Proposals stay on the packet / match sidecar.

**Failure modes.** Metropolitan branding: "Rochester-area" must not map TCS Electronics to a Monroe facility. Parent collapse: Stelco must not become Cleveland-Cliffs `entity_id` without a parent check. Scan does not write the registry.

**Test cases.**

1. TCS Electronics + Farmington + E0027 address → `proposed_entity_id=E0027`, `match_status=facility` or `proposed`, not a new Monroe entity.
2. Fathom Digital Manufacturing — likely `new_entity` (not in the day-one EMS slice); do not steal E0027.
3. Stelco Inc. / Stelco Holdings Inc. on NB ChatGPT `m1` — same registry candidate; parent Cleveland-Cliffs is a relationship, not the mention’s `entity_id`.
4. Iron Smoke Distillery — `new_entity` unless a registry row exists.

**Acceptance.** See CSV SI-035.

**Effort.** High. **Quota.** None.

**Open questions.** Fuzzy threshold. Prefer conservative `unresolved` over a wrong `E`.

---

## Failure modes (batch)

Joint with Batch 3: reliability and the fact log must key `event_id` / `story_id`, never packet-local `e1`. Joint with the review spec: SI-007 must not clear SI-003 flags.

## Quota / cost impact

None. Geocoding is HTTP. Diff is code.

## Open questions

Similarity thresholds for SI-014 and SI-005. Owner can set them as future controls (`match_min_similarity`) — that control_id would be a Batch 0 change request when implementation starts.
