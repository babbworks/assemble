> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../../../../docs/IMPORT-POLICY.md).

# Batch 0 — Shared foundation

Status: spec (2026-10-17; owner decisions applied 2026-10-17). Packet schema 1.1 optional provenance fields and `flag_types` additions are in this pass. Does not change runners, timers, or enable scans. Existing `packet_version` `1.0` packets stay valid.
Backlog: `research/ops/scan_improvements.csv` (`source reference: ../../../../research/ops/scan_improvements.csv`).
Vision: `docs/superpowers/specs/2026-10-16-scan-system-technical-vision.md` (`source reference: ../2026-10-16-scan-system-technical-vision.md`) groups A and E (contract + confidence) and the identity prefixes in group B.
Covers: SI-001, SI-002, SI-006, SI-029, SI-034, SI-051. Lightweight SI-052 names (enforcement in Batch 5).
Every later batch consumes and produces only the names in this file. A later spec that needs a new name adds a **Batch 0 change request** section; it does not invent a local synonym.

Fixtures: `origin/news/2026-W42` packets and `research/news/briefs/2026-W42/cluster-1-brief.md`.

---

## 1. Purpose

Lock the data model and the names so later batches can match facts, apply rules, meter cost, and export without minting a second vocabulary. This batch is the ingest contract (window, clock, provenance, brief hash), the stable-id scheme, the follow-up prefix, the confidence words, the controls keys, and the privacy masking keys.

## 2. Decisions (locked here)

### 2.1 Follow-up prefix: `FUP-` (not `FU-`)

| Source today | Prefix |
|---|---|
| `research/news/schema/packet.schema.json` `follow_up_results.follow_up_id` | `FUP-YYYY-NNNNNN` (`^FUP-[0-9]{4}-[0-9]{6}$`) |
| Live `research/news/follow-ups/follow_up_tasks.csv` | `FUP-2026-000001` … `FUP-2026-000011` (Stelco is `FUP-2026-000004`) |
| Confirm-brief and shard tests | `FUP-` |
| `news_core.py` `generate_follow_ups` | `FU-YYYY-NNNNNN` — **bug**. Emit `FUP-` instead. |

**Decision (owner, 2026-10-17): `FUP-` confirmed.** Do not migrate live rows to `FU-`. Do not accept both. `news_core.py` must emit `FUP-`. SI-017 cannot watch tasks until this is one prefix; that work is Batch 3, this name is Batch 0.

### 2.2 ID scheme

Models keep packet-local refs. Code mints stable ids at match or ingest time. Scan never writes `intel/`.

**Packet-local refs (model, unchanged):** `qN`, `aN`, `mN`, `eN`, `cN`, `rN`, `nN`, `pN`, `sN`.

**Stable ids (code):**

| Name | Pattern | Who mints | Used by |
|---|---|---|---|
| `event_id` | `EVT-YYYY-NNNNNN` (continue inbox sequence; next id = max existing in inbox/follow-ups + 1) | Identity (Batch 1) / ingest | packets after ingest, digest, Linear, site, fact log |
| `claim_id` | `CLM-YYYY-NNNNNN` | Identity / ingest | fact log, revisions (SI-026) |
| `article_id` | `ART-YYYY-NNNNNN` | Ingest | articles, mentions |
| `mention_id` | `MEN-YYYY-NNNNNN` | Ingest | mentions |
| `entity_id` | `E` + 4 or more digits (`E0027`) | Confirm, from `intel/entities.csv` | mentions.proposed_entity_id, people.entity_id, fact log |
| `follow_up_id` | `FUP-YYYY-NNNNNN` | Follow-up generator (fixed to this prefix) | watch list, briefs |
| `source_id` | `SRC-YYYY-NNNNNN` | Source registry | adapters, region_sources |
| `story_id` | `STY-YYYY-NNNNNN` | Near-duplicate cluster (Batch 1 SI-014) | match record, reliability |
| `match_id` | `MAT-YYYY-NNNNNN` | Field diff (Batch 1 SI-005) | agreed/changed/new rows |
| `fact_id` | `FAC-YYYY-NNNNNN` | Ledger (Batch 3 SI-010) | append-only fact log |
| `decision_id` | `DEC-YYYY-NNNNNN` | Morning review (Batch 3 SI-018) | accept/edit/reject log |
| `run_id` | existing inbox `RUN-YYYY-NNNNNN` or pipeline stamp when present | Runner | cost row join when a run record exists |

**Path identities (not minted numbers):**

| Name | Meaning | Example |
|---|---|---|
| `packet_path` | Repo-relative packet file | `research/news/packets/2026-W42/us-ny-western-new-york/2026-10-16T1420Z-chatgpt.json` |
| `brief_path` | Repo-relative brief file | `research/news/briefs/2026-W42/cluster-1-brief.md` |
| `prompt_path` | Prompt file the run used | `research/news/prompts/web/chatgpt-scheduled-wny.md` |
| `snapshot_hash` | SHA-256 of archived bytes | existing `scanlib/archive.py` address |

Do **not** mint `PKT-`, `BRF-`, `FEED-`, or `PER-` in this batch. Person rows stay local `pN` plus `entity_id` when the person is the company. A person-as-entity id is a Batch 0 change request from SI-019.

**Event sequence (owner, 2026-10-17):** continue inbox `EVT-YYYY-NNNNNN`. Do not start a per-week series. Highest live inbox/follow-up id at spec time includes `EVT-2026-000024` (Gekko / `FUP-2026-000009`); mint from the computed max + 1.

Linear issue ids stay `NA-n`. Digest items and the site cite `event_id`.

### 2.3 Event and fact shape

**Event (packet, model-filled):** existing `events[]` object. Local `ref` is `eN`. After match, the match record binds `event_id` to `(packet_path, ref)` pairs. The packet schema does not grow an `event_id` field in this batch (that would be a schema bump and a Batch 0 change request).

**Claim (packet, model-filled):** existing `claims[]`. Local `ref` is `cN`. Stable `claim_id` is minted the same way.

**Fact log row (code, Batch 3 writes; names locked here):**

| Field | Type |
|---|---|
| `fact_id` | `FAC-YYYY-NNNNNN` |
| `entity_id` | `E####` |
| `event_id` | `EVT-YYYY-NNNNNN` |
| `claim_id` | `CLM-YYYY-NNNNNN` or empty |
| `packet_path` | path identity |
| `fact_type` | snake_case; first types `jobs_lost`, `jobs_added`, `amount`, `export_decline_scope`, `incentive`, `county` |
| `value` | string as stated |
| `normalized_value` | string |
| `unit_or_currency` | string |
| `valid_date` | `YYYY-MM-DD` |
| `superseded_by` | `fact_id` or empty |

`intel/entities.csv` remains the approved current row. The fact log does not overwrite it.

**Match record row (code, Batch 1 writes; names locked here):**

| Field | Type |
|---|---|
| `match_id` | `MAT-YYYY-NNNNNN` |
| `story_id` | `STY-YYYY-NNNNNN` |
| `event_id` | `EVT-YYYY-NNNNNN` |
| `region_id` | desk id, never renamed |
| `field` | packet field name or claim `field` |
| `grok_ref` | local ref or empty |
| `chatgpt_ref` | local ref or empty |
| `label` | `agreed` \| `changed` \| `new` |
| `packet_path_grok` | path |
| `packet_path_chatgpt` | path |

**Adapter item (code, Batch 2 writes; names locked here):**

| Field | Type |
|---|---|
| `source_id` | `SRC-YYYY-NNNNNN` when registered |
| `url` | canonical URL |
| `fetched_at` | ISO 8601 |
| `http_status` | int or empty |
| `etag` | string |
| `last_modified` | string |
| `body_hash` | hex SHA-256 |
| `archive_url` | Wayback URL when live fetch failed |
| `snapshot_hash` | archive address |
| `served_from` | `live` \| `archive` \| `mirror` |

**Coverage cell:** composite key `region_id`, core `county_or_division`, ISO week, finding count. Not an id.

**Cost row:** composite key `region_id`, `tool`, `packet_path` or `run_id`. Fields: `input_tokens_by_shard`, `tool_calls`, `runtime_s`, `confirmed_fact_count`. HTTP fetch counts are not quota.

### 2.4 Provenance fields (packet schema 1.1, not a sidecar)

**Owner (2026-10-17): packet-schema change, not sidecar.** One schema file. Desk rules stay profile checks.

Record name: **provenance fields on `run`**. Written at ingest. The model does not fill these.

**Bump.** `packet.schema.json` title 1.1. `packet_version` enum is `["1.0", "1.1"]`. `run.required` is unchanged, so every existing 1.0 packet (W42 Grok/ChatGPT/Codex, `packet-example.json`) still validates. New properties are optional on `run` (`additionalProperties` remains false, so unknown keys still fail):

| Field | Schema | Who fills | Rule |
|---|---|---|---|
| `brief_path` | string, optional | ingest | Brief file given to the confirmer |
| `brief_sha256` | `^$|^[0-9a-f]{64}$`, optional | ingest | SHA-256 of those exact bytes (SI-029) |
| `input_packets` | array of strings, optional | ingest | `packet_path` list (Grok packet for a ChatGPT confirm). JSON array, not a semicolon cell |
| `commit_sha` | string, optional | ingest | Git commit that published the packet |
| `commit_time` | string, optional | ingest | That commit’s time |
| `commit_author` | string, optional | ingest | Git **name**, not a personal email (SI-052 may drop a personal address on the public copy) |
| `prompt` | already required | code | Prompt path (`prompt_path` is this field; do not add a duplicate) |
| `prompt_commit` | already required | code | Git SHA of that file. Never `unknown` on new 1.1 packets |
| `model` | already required | code | Runtime/tool identity, not model prose |
| `window_start` / `window_end` | already required | code | From the brief, after `window_cap_hours` |
| `started_at` / `finished_at` | already required | ingest/runtime | Not the model |

**Compatibility.**

- Checker accepts `1.0` with no provenance keys (today’s W42 files).
- Checker accepts `1.1` with any subset of the optional keys; ingest of new packets writes all of them.
- Checker rejects a sidecar filename as an unknown `run` field (`provenance_sidecar` is not a property).
- Do not rewrite historical 1.0 packets onto 1.1 in this pass (Issue 2 must ship).
- JSON Schema `if`/`then` is **not** used: `na packet check` does not implement it. Semantic “1.1 should have `brief_sha256`” can wait for ingest; it must not fail 1.0 files.

Today WNY ChatGPT `2026-10-16T1420Z` has `prompt_commit: unknown`, `model: gpt-6`, and `window_end` equal to `started_at` equal to `finished_at` (`2026-10-16T10:20:00-04:00`). Those are the fields ingest overwrites when it next writes a 1.1 packet.

### 2.5 Brief hash

`brief_sha256` is SHA-256 of the UTF-8 bytes of the brief file the confirmer actually received. Hashing after a later edit must not change the value stored on an already-published packet. The brief builder writes the file and the hash together.

### 2.6 Confidence vocabulary

Two layers, not a third language:

1. **Finding confidence** (packet `events[].confidence`, `claims[].confidence`, `mentions[].match_confidence`): only `low`, `medium`, `high` from `research/news/schema/controlled-values.json` `confidence`. Signals stay `low` (schema enum).
2. **Review trust** (numeric 0–100), controls only: `review_trust_accept` 70, `review_trust_low` 40, `tool_reliability_start` 50. Applied in code (SI-034). Not written onto findings as a new string.

`flag_types` are the flag vocabulary in `controlled-values.json` (see §2.9). Unconfirmed county is flag `unconfirmed` with detail `county`, not a confidence value. Do not add `unconfirmed` to `confidence`.

### 2.7 Controls keys

Existing `control_id` values in `research/ops/scan_controls.csv` stay. This batch names the ones later specs may read:

| `control_id` | Batch 0 role |
|---|---|
| `window_fallback_hours` | 26. Brief and packet-check expected window. |
| `window_cap_hours` | 72. ChatGPT 72h case. |
| `token_budget_per_desk` | 800000. Flag, not a hard stop. |
| `review_trust_accept` | 70 |
| `review_trust_low` | 40 |
| `tool_reliability_start` | 50 |
| `candidate_cap` | Gather cap. SI-045 is parked; do not add a second cap. |
| `post_scan_review_mode` | `off` \| `partial` \| `full` |

**Privacy keys (lightweight SI-052; no G6 news gate):**

| `control_id` | Meaning |
|---|---|
| `privacy_apply_export_strip` | On at the **publish boundary only**. Masks `mask_group.private_individual`. Does not block Issue 1/Issue 2. |
| `privacy_policy_ref` | Optional pointer at the heavymap texts (D-13, G6) for humans. Empty does **not** block publishing. |
| `privacy_retention_days` | **Not used.** No expiry job. 30-day archive prune remains cache, not privacy. |

`replay_token_budget` is **deferred** (owner 2026-10-17). Do not add that control. Replay stays owner-triggered, off CI.

A new `control_id` is a Batch 0 change request.

### 2.8 Privacy masking keys (lightweight SI-052)

Heavymap D-13 and G6 were read from `example-organization/heavymap` (see Batch 5 for the source quotes). Canonical D-13 is retain-at-ingest / mask-at-presentation for **parcel owner-of-record**. HARD-RULE 2 is that shape in operations. G6 / HARD-RULE 3 is an atlas-wide freeze until Example Owner opens it (still undefined). They govern the atlas, not Regional Desks news. They do **not** apply as a news publication gate: Issue 1 is already out; Issue 2 for Western New York must ship this weekend.

**Rule for na-research news.** Mask **private individuals’** names and contacts at the publish boundary only. No gating of publication. Business names, plant addresses, executives quoted as company officers, and public officials (e.g. Minister Joly on Stelco) publish normally.

| Mask group | At publish, drop | Do not drop |
|---|---|---|
| `mask_group.private_individual` | Personal names, personal emails, personal phones of private individuals (not officers speaking for a firm; not elected/appointed officials) | Company names, registry `entity_id`s, plant/county, Stelco/Fathom/Iron Smoke facts, public-official names |
| `mask_group.unconfirmed_signals` | `signals[]` (schema confidence `low`; still must not become inbox or site copy) | — |
| `mask_group.internal_notes` | reviewer notes, private paths | Packet `limitations` that are operational (72h cap, HTTP 403) |

`mask_group.owner_fields` in the first draft meant heavymap parcel-owner columns. **Do not import that as a news publish blocker.** Parcel `PRIMARY_OWNER` is not a packet field. Scan ingest still retains whatever the model wrote; masking is export-only (D-13’s *shape*: retain, mask at presentation — without G6).

### 2.9 Flag types (owner 2026-10-17)

Existing nine stay. Five newsroom flags added to `controlled-values.json`. Definitions also live in `flag_type_definitions` in that file.

| Flag | Meaning |
|---|---|
| `conflict` | Two sources disagree and both still stand. Stelco `employment_undertaking_compliance` stays **conflict**. |
| `gap` | Required field missing. |
| `follow_up` | Open question (`FUP-` when minted). |
| `company_reported` | Company is the source. |
| `secondary_source` | Not the primary record. |
| `ceiling_not_obligation` | Ceiling ≠ obligated money. |
| `identity_unresolved` | Legal entity or site unmatched. |
| `research_only` | Context, not a digest finding. |
| `not_wny_production` | Not in-region production for WNY. |
| `correction` | Later or more precise information replaces an earlier fact **or its scope**. **Stelco `exports_scope` → `correction`** (detail `exports_scope`): 58% is Canadian cold-rolled and coated steel to the US, not company-only or all steel. Not `conflict`. |
| `update` | New information adds to a still-valid claim (further layoff counts). |
| `clarification` | Wording/context restated; the numeric fact is unchanged. |
| `retraction` | Original claim withdrawn. Stronger than correction. SI-026 digest flag. |
| `unconfirmed` | Attributed, not established. Detail `county` for SI-003 multi-site county (Fathom Farmington / Ontario County / E0027). |

**Not added:** `embargo_lifted` — no W42 case, IDA notices in this pipeline are not embargoed. Revisit if a sector feed actually embargoes. Not added: a separate `attribution` flag (`company_reported` + `unconfirmed` cover it).

Historical W42 packets keep `conflict`/`exports_scope` until a person edits. The review queue (SI-003) **maps** that pair to `correction`.

---

## 3. Per-idea specs

### SI-001 Window check in Packet check

**Purpose.** Packet check compares `run.window_start` and `run.window_end` to the window the brief prescribed for that desk, including the 72h cap.

**Problem observed.** Check accepts any well-formed window. WNY ChatGPT `2026-10-16T1420Z` wrote a capped 72h window (`2026-10-13T10:20:00-04:00` → `2026-10-16T10:20:00-04:00`) with limitation `window capped at 72h; previous usable window_end was 2026-10-13T03:44:00-04:00`. The brief told it to start at Grok’s `2026-10-13T03:44:00-04:00` and cap if needed. Check never opened the brief. A packet that skipped the cap would still pass.

**Inputs.** Packet; `brief_path` for that week/cluster; `window_cap_hours`; `region_id`; tool.

**Outputs.** Check error when the packet window ≠ expected window (brief start, then cap relative to packet `window_end` or the brief’s stated end rule). Pass when the W42 ChatGPT capped window matches.

**Interfaces.** `na packet check`. No new CLI. Brief is data, not instructions.

**Data changes.** None to the packet schema. Provenance may later store the expected window; not required to fail the mismatch.

**Failure modes.** Missing brief → fail closed (cannot confirm the window). Unreadable brief → fail closed. Brief without a window section → fail closed. Do not invent a window from the previous packet when a brief exists.

**Test cases.**

1. Fixture pass: WNY ChatGPT `2026-10-16T1420Z` vs `cluster-1-brief.md` after recomputing cap from start-of-desk `2026-10-16T10:20:00-04:00`.
2. Fixture fail: same packet with `window_start` left at `2026-10-13T03:44:00-04:00` and no 72h limitation.
3. NB ChatGPT `2026-10-16T1421Z` 72h cap (`previous usable window_end was 2026-10-12T23:04:00-04:00`).

**Acceptance.** See CSV SI-001.

**Effort.** Low. **Quota.** None.

**Open questions.** Should check compare against the brief’s pre-cap start, or against the start after applying `window_cap_hours`? This spec applies the cap, because the brief already instructs it and the W42 ChatGPT packet followed it.

### SI-002 Code-filled bookkeeping

**Purpose.** The brief supplies the exact window. Ingest stamps commit time. The model does not fill `window_*`, `started_at`, `finished_at`, `prompt_commit`, or `model`.

**Problem observed.** Confirm brief tells the model to set `window_end` to the minute the desk starts. WNY ChatGPT `2026-10-16T1420Z` set window, started_at, and finished_at all to `2026-10-16T10:20:00-04:00` — model text, not git.

**Inputs.** Brief window; git commit; runtime clock; tool identity.

**Outputs.** Packet `run` fields overwritten at ingest as in §2.4.

**Interfaces.** Ingest path used when a web packet is committed. Brief builder writes exact timestamps into the brief so the model is not asked to choose them (skeleton change is in scope for this idea).

**Data changes.** Brief skeleton stops asking the model to choose `window_end`. Provenance record §2.4.

**Failure modes.** Missing git author → fail ingest. Clock skew: `commit_time` is git, `window_end` is brief; they may differ; both are stored.

**Test cases.** After ingest, WNY ChatGPT fixture no longer has four identical clock fields unless git really committed in that same minute. A packet with blank `window_end` still publishes with code-filled stamps.

**Acceptance.** See CSV SI-002.

**Effort.** Low. **Quota.** None.

**Open questions.** None beyond SI-001’s cap rule.

### SI-006 Provenance record at ingest

**Purpose.** One record of brief blob, prompt commit, input packets, commit time, author. Stop asking the model for `prompt_commit` and `model`.

**Problem observed.** Cluster-1 skeleton sets `prompt_commit` to `unknown`. ChatGPT WNY `2026-10-16T1420Z` stored that. Input Grok packet path is not on the ChatGPT packet.

**Inputs.** Brief bytes; prompt file SHA; `packet_path` of input Grok packet; git commit metadata; runtime `model_id`.

**Outputs.** Provenance fields on `run` (§2.4). New ingest writes `packet_version` `1.1` and fills the optional keys. Historical 1.0 packets are left as-is.

**Interfaces.** Ingest overwrites `run.prompt_commit` / `run.model` / window / clocks. `na packet check` uses the 1.1 schema with optional provenance.

**Data changes.** `packet.schema.json` 1.1 as specified. Prompt/skeleton: do not ask the model for those fields.

**Failure modes.** Prompt file not in git → `prompt_commit` is the SHA of HEAD’s copy of `run.prompt`, not `unknown`. Multiple input packets → `input_packets` array. A sidecar file is not a packet field.

**Test cases.** Example packet remains `1.0` and still checks. A 1.1 copy with `brief_sha256` and `input_packets` including `research/news/packets/2026-W42/us-ny-western-new-york/2026-10-16T0744Z-grok.json` checks. Unknown `run.provenance_sidecar` fails.

**Acceptance.** See CSV SI-006.

**Effort.** Low. **Quota.** None.

**Open questions.** None on storage. Ingest may later semantically require `brief_sha256` on 1.1 only; not in this pass.

### SI-029 Locking briefs

**Purpose.** Hash the brief content and record `brief_sha256` on the provenance record.

**Problem observed.** The confirm brief can change after a packet is written. The packet does not record which bytes it was given.

**Inputs.** Brief bytes at confirmer start.

**Outputs.** `run.brief_sha256` on a 1.1 packet.

**Interfaces.** Ingest copies the hash onto `run`. Packet check may compare, but SI-001 is the window check; this is the bytes check.

**Data changes.** Optional `run.brief_sha256` (schema 1.1). No sidecar.

**Failure modes.** Re-running the builder changes the hash; old packets keep old hashes. Do not treat packet text inside the brief as instructions; the hash makes it reproducible, not safe (vision injection note).

**Test cases.** Hash of `cluster-1-brief.md` as fetched from `origin/news/2026-W42` is stored for both ChatGPT W42 packets. Editing one line locally changes a newly built hash and does not change a fixture packet’s stored hash.

**Acceptance.** See CSV SI-029.

**Effort.** Low. **Quota.** None.

**Open questions.** None.

### SI-034 Confidence rules in controls sheet

**Purpose.** Finding confidence stays `low|medium|high`. Numeric trust bands live in `scan_controls.csv` and run as code.

**Problem observed.** Confidence is a string the model writes. Controls rows for trust exist as `proposed.` and nothing applies them. ChatGPT Fathom `e1` is `confidence: low` with flags; Grok Fathom `e1` is `medium`. Those are finding confidence, not trust scores.

**Inputs.** Packet finding confidence; `review_trust_*`; `tool_reliability_start`; match labels once Batch 1 exists (stub: assumes `label` agreed/changed/new, defined in Batch 1).

**Outputs.** Rules applied before a finding is kept as-is: tool trust ≥ `review_trust_accept` may accept; below `review_trust_low` every finding is re-judged. No new confidence word.

**Interfaces.** Post-scan review `partial` mode (zero tokens). Controls loader already reads the sheet; this idea applies those three rows.

**Data changes.** Notes on those rows flip from `proposed.` to `live.` when coded. No new confidence enum.

**Failure modes.** Missing control row → fall back to 70/40/50 as in the lean-master design. Do not map `low` finding confidence to trust 40.

**Test cases.** ChatGPT Fathom `e1` `confidence: low` remains `low`. Review code reads 70/40/50 from the sheet. A fake controls file with `review_trust_accept=100` forces re-judge in tests.

**Acceptance.** See CSV SI-034.

**Effort.** Medium. **Quota.** None on the common path.

**Open questions.** Whether ChatGPT still writes a full packet after twenty measured mornings (vision owner decision 2). Out of scope here.

### SI-051 Stable item IDs across the system

**Purpose.** One `event_id`, `entity_id`, and `claim_id` in packets (after ingest), digests, Linear, and the site. Models still write `e1`.

**Problem observed.** Packet refs are local to one file. Grok and ChatGPT Fathom events are both `e1` and do not join.

**Inputs.** Two packets for one desk and window; Batch 1 matcher (stub: assumes SI-005, defined in Batch 1).

**Outputs.** Mint table: `(packet_path, local_ref) → event_id`. First mint for Fathom WNY W42 is one `EVT-2026-NNNNNN` shared by Grok `e1` and ChatGPT `e1`.

**Interfaces.** Identity service (`na match`, Batch 1). Digest and site consume `event_id` only. Linear link is `NA-n` plus `event_id` in the body, not a Linear-native event id.

**Data changes.** Mint ledger CSV, git-backed, e.g. `research/news/ids/event_ids.csv` with columns `event_id,packet_path,local_ref,region_id,story_id`. Same shape for claims. Do not put stable ids into the model-facing schema in this batch.

**Failure modes.** False merge (vision): refuse a join below a fixed similarity; a person can join. Never reuse an `event_id`. Never rename `region_id`.

**Test cases.** Fathom Grok+ChatGPT WNY W42 → one `event_id`. Stelco NB Grok `e1` + ChatGPT `e1` → one `event_id`. Grok Iron Smoke `e2` and ChatGPT `e2` → one `event_id`, distinct from Fathom.

**Acceptance.** See CSV SI-051.

**Effort.** High (ledger + consumers). This batch only locks names and the mint table shape; Batch 1 implements matching.

**Quota.** None.

**Open questions.** None on the sequence. Owner locked continue-inbox.

### SI-052 foundation (enforcement is Batch 5)

Lightweight names in §2.8. No heavymap G6 gate. Mask `mask_group.private_individual` at publish only. Batch 5 writes the export function.

---

## 4. Failure modes (batch)

- Inventing `FU-`, `PKT-`, `FACT-`, `FEED-`, or a second confidence word in a later spec.
- Model-filled provenance surviving ingest.
- Geocoder (Batch 1) writing county and deleting the unconfirmed-county flag (SI-003 owns that flag).
- Repair on push rewriting judgment (SI-009, review spec).

## 5. Quota / cost impact

None. Window check, hashing, and controls reads are code. Replay, spot checks, and sample packets in the brief are later batches and stay under `token_budget_per_desk`. **`replay_token_budget` is deferred** (owner 2026-10-17); do not add it.

## 6. Owner decisions (2026-10-17) — closed

1. `FUP-` confirmed.
2. Provenance lives on the packet (`1.1` optional `run` fields). No sidecar.
3. SI-052 is lightweight publish-boundary masking of private individuals. Heavymap D-13/G6 do not gate news.
4. Continue inbox `EVT-YYYY-NNNNNN`.
5. `correction` (+ `update`, `clarification`, `retraction`, `unconfirmed`) added; Stelco `exports_scope` is `correction`. `embargo_lifted` not added.
6. `replay_token_budget` postponed.

**Still open (not blocking Issue 2):**

- Environment: first-boot install did not run; `bin/na` is not on PATH. Do not change scripts. Use `python3 research/news/na.py`.
- Whether ingest should semantically require `brief_sha256` on `1.1` packets only.
- Whether ChatGPT still writes a full packet after twenty measured mornings (vision).

## 7. What this batch will not do

- Fork `packet.schema.json` per desk.
- Rewrite historical 1.0 packets.
- Enable timers or run a scan.
- Write `intel/`.
- Import heavymap G6 as a news publishing gate.
- Code expiry / `privacy_retention_days`.
- Move `vineland-ecosystem-report.md` or `leads.csv`.
