> **Imported reference — working-file-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# 29: Store promote design

Status: v1 2026-11-11 (example-host-a). Owner answered all decisions (DEC-20 to DEC-27) on 2026-11-11. Built and rehearsed the same day (section 13); installed as 62294bd. Not run on the real store: it is a seeded copy until the owner decides cutover. Section 11 is ADOPTED and supersedes P10; AT1 changes accordingly (see section 12). It designs `assembly store promote`, the one step that writes an accepted Join into the live intel store. It belongs to plan 27 Phase 1 (items A2, A3, A7, A10, A12, C7, X-15 to X-17) and builds on the store seeded the same day (`assembly store`, docs/store.md in branch `layer1-stage-commands`). Status of every item lives in the tracker `plans/27-tracker/`.

Promote is deliberately narrow. It does not approve records, a digest or a Join (those are earlier, separate decisions), does not publish, and does not decide when the store becomes authoritative (cutover, section 5). It takes an already accepted Join and appends its rows to the store safely: real IDs, no duplicate companies, nothing half-written, everything reversible and recorded.

**Next owner decisions:** section 10 (six questions). Recommended answers are given for each.

## 1. What the design rests on (verified 2026-11-11)

Each fact was checked against the real store and the five real Join proposals; the commands are named so they can be repeated.

1. **The store.** `~/na/local-data/make-data/intel`, seeded from `na-research` at `a7a0059`: 15 tables, 504 rows, `verify` 30/30 and `validate` 14/14 pass. Authority is `seeded-copy`. Nothing merges into it yet.
2. **A proposal carries whole tables.** `changes.json` `writes[]` holds, per table, the columns and the complete after-state rows. The seed rows are an exact prefix of those rows, so the Join's own rows are the suffix. The proposal also records the hash of the snapshot it was built from (`source_hashes`).
3. **The Join logic is sound for one Join.** Seed plus the JN-0001 suffix reproduces the owner-approved isolated view exactly: all 15 files equal (`service-data/exports/legacy-views/approved-isolated-join-intel`). This becomes acceptance test AT1.
4. **Draft IDs collide across Joins.** Each workspace is staged from the same snapshot, so each Join numbers new rows from the same starting point. Across JN-0001 to JN-0005 the 22 new entity rows use only 8 distinct IDs (`E0154` to `E0161`); 7 of those 8 IDs are used by more than one Join. Event IDs (`IEVT-2026-000011` onward) and stage-history IDs (`ISH-2026-000011` onward) collide the same way.
5. **Lineage IDs collide too and mean different things.** `event_candidate_id` (`EVT-2026-000025`...) and `article_id` / `source_article_ids` (`ART-2026-000033`...) restart in each workspace, so the same string names different candidates and articles in different Joins. They point into each workspace's own research files, not into the store. On Join rows, `integration_run_id` carries the Dispatch ID (`DP-0017`); on seed rows it carries `SAT-2026-10-10` style run labels.
6. **The same company arrives twice.** Three companies are new in two Joins each: Phoenix Tailings (JN-0001, JN-0003), Example Region Power Transformer (JN-0001, JN-0003) and Taylor Devices, Inc. (JN-0001, JN-0003). None already exists in the seed under the same normalised name, and no new entity shares a website with an existing one.
7. **Some proposals carry extra material.** JN-0001 and JN-0003 include an `evidence_artifact` (regional evidence JSON) and a `regional_evidence` block; their typed counts (assessments, conflicts, field evidence, observations, sources) are all zero. `deferred_pools` lists pools no store adapter exists for.
8. **Existing safeguards to reuse.** `assembly pipeline release` already refuses unless both the digest and the exact Join proposal are accepted and the reviewed hash still matches, and writes an authorization marked `destination: staged-bay-only` and `production_merge: Separate owner action`. Promote is that separate owner action.

**A simulation of the rules below** (a throwaway script, not product code) promoted all five Joins in two orders:

| Order | New entities | Merged into existing | Final entities | Final events | Possible duplicate events |
|---|---|---|---|---|---|
| JN-0001, 0002, 0003, 0004, 0005 | 19 (7, 2, 0, 2, 8) | 3 (all in JN-0003) | 172 | 33 | 1 |
| JN-0005, 0004, 0003, 0002, 0001 | 19 (8, 2, 3, 2, 4) | 3 (all in JN-0001) | 172 | 33 | 1 |

Without remapping and merging, the five Joins would have written 22 entity rows claiming 8 IDs. With them, the counts are the same in either order and only the ID values differ. That is the property the design must keep (acceptance test AT3).

## 2. Design decisions

**P1. Input is an accepted Join, not a bay.** Promote reads the Join record and its proposal, re-verifies the same chain `pipeline.release` checks (digest accepted, Join accepted, reviewed hash unchanged, request and proposal hashes match), and computes the Join's rows itself. A staged bay is optional: `--bay PATH` cross-checks that the bay's added rows equal the computed ones. Why: the bay is a copy of the same data, so requiring it adds a step without adding information, but the cross-check is cheap where a bay exists.

**P2. Proposals are not changed; their IDs are drafts.** Plan 27 A2 first said proposals should carry provisional IDs (`P-####`). Better: leave the hash-bound Join and proposal code alone, and treat every new ID in a proposal as a draft that promote re-assigns. The `P-####` labels stay a display aid in `stage show`. Why: proposals are write-once and hash-bound; changing their ID scheme would touch Join, digests and Operator for no gain. When the live store equals the proposal's base (the first promote), the mapping is the identity, which is why JN-0001 should reproduce the approved view exactly.

**P3. The Join's rows are the suffix, verified by prefix and hash.** For each table in `writes[]`, the proposal rows must begin with the base rows the proposal was built from (its `source_hashes` must equal the hashes of the snapshot it names, which must be a known earlier state of the store or the seed). The suffix is the delta. If the prefix does not match, refuse.

**P4. Three authority states.** `seeded-copy` (today): promote is refused. `rehearsal`: created by `store clone` from any store; promote allowed; the clone is never the real store. `live`: set only by `store cutover`; promote allowed. Why: the owner has not decided cutover, and the seeded copy must not drift from `na-research` before then. Rehearsal lets every test in section 7 run on copies with the real data.

**P5. Owner approval is bound to the exact plan.** Preview prints a plan and its SHA-256; apply requires that exact hash plus the reviewer, and re-computes the plan to confirm nothing changed. The plan includes the ID mapping, merges, duplicate resolutions, per-table delta hashes, the validation result and the base state of the store. A different store state, proposal or resolution gives a different hash and apply refuses.

**P6. One promotion per digest.** A digest can be promoted once. A corrected re-proposal of the same digest is a later, separate design (a corrective promotion); promote refuses it for now. A promotion that has been rolled back can be promoted again.

**P7. Lineage IDs are kept as written and qualified by origin, not remapped.** `event_candidate_id`, `article_id`, `source_article_ids`, `integration_run_id` and `integrated_at` stay exactly as the proposal has them. A new table `_origin` records, for every promoted row, which promotion, Join, digest and Dispatch it came from; rows with no `_origin` entry come from the seed. Consumers that follow an `ART-` or `EVT-` ID must read it together with its origin. Why not remap: those IDs index research files outside the store; rewriting them would break the link to the evidence without fixing the real problem. Open follow-up: a store-level article registry (section 9, R3).

**P8. Companies are matched before they are created.** For each new entity, compared against the live store's entities and aliases (and against earlier new entities in the same Join):
- **Exact** (same name after lowercasing, removing punctuation and the words inc, llc, ltd, corp, corporation, co, company, limited, the, or equal to an existing alias): **merge**. The draft maps to the existing ID, no new row is written, and the plan lists it so the approval covers it. Attributes of the new row that differ from the existing row are listed as "not carried"; promote never edits an existing row.
- **Possible** (same website domain, or normalised-name similarity of 0.90 or more, or one normalised name containing the other with at least two tokens): apply is **blocked** until the owner resolves it with `--resolve DRAFT=E####` (merge into that entity) or `--resolve DRAFT=NEW`.
- **Otherwise:** new.
The 0.90 threshold and the token rule are starting values to tune against the aliases that people confirm.

**P9. Events are checked for duplicates.** After the entity mapping, an event is a possible duplicate when the live store already has an event with the same entity, event type, date (event date, else published date) and source URL. Apply is blocked until `--resolve EVENT_DRAFT=skip` or `=keep`. `skip` drops the event and every dependent row that points at it (stage history, conflicts, people, issue links); the plan lists them. In the simulation both orders produced exactly one such event.

**P10. IDs are allocated at promotion.** Within a table order fixed by the store (`_files.position`) and row order within the delta, each new ID takes the next free number in its family in the live store at that moment, computed as the current maximum plus one: `E####` for entities (4 digits), and `PREFIX-YYYY-NNNNNN` for the others, where the prefix and year come from the draft (`IEVT`, `ISH`, `IPER`, `ICV`, `IIE`, `A-` for aliases; `A####` for actors). The allocation is a pure function of the plan inputs, so the plan hash covers it. References are then rewritten in the same pass using the map in section 3. Free-text columns are not rewritten; if a draft ID that changed appears inside any text column of the delta, the plan warns.

**P11. Writes are atomic; export and git follow and are recoverable.** Order of an apply: take a `VACUUM INTO` backup; take an exclusive file lock; `BEGIN IMMEDIATE`; re-check the base; insert the rows, history, origin and mapping rows and the promotion record (with `export_state = pending`); validate the post-state and abort if it has any finding the pre-state did not; `COMMIT`; write the CSV exports; commit them to the store's git repo; mark the promotion `export_state = done`. A crash before the commit leaves nothing; a crash after it leaves a promotion marked pending, which `status` shows as drift and `store sync` completes idempotently. The database is the truth throughout.

**P12. Rollback is limited to the latest promotion.** `store rollback` removes the rows that promotion added (recorded as per-table row ranges), writes history entries, marks the promotion `rolled_back`, and records a new export commit; it refuses if a later promotion exists. The automatic pre-promotion backup is the second line of defence.

**P13. Scope of tables and extras.** Any of the 15 tables may be written if the proposal supplies them. A write to a path that is not a store table is refused. Extension material (`evidence_artifact`, `regional_evidence`) is not ingested: its path and hash are recorded in the promotion record, and promote refuses if its typed counts are non-zero until a store adapter exists. `deferred_pools` are not written and are listed in the plan.

## 3. Data model additions (migration 2)

```sql
CREATE TABLE _promotions (
  promotion_id INTEGER PRIMARY KEY AUTOINCREMENT,
  join_id TEXT NOT NULL, digest_id TEXT NOT NULL, dispatch_id TEXT NOT NULL,
  proposal_path TEXT NOT NULL, proposal_sha256 TEXT NOT NULL, plan_sha256 TEXT NOT NULL,
  base_state_json TEXT NOT NULL,   -- per table: row count and content hash before the promotion
  approved_by TEXT NOT NULL, approved_verified INTEGER NOT NULL DEFAULT 0, approved_at TEXT NOT NULL,
  applied_at TEXT NOT NULL,
  rows_json TEXT NOT NULL,         -- per table: first and last _row inserted
  extras_json TEXT NOT NULL,       -- evidence artifact path/hash, deferred pools
  backup_path TEXT NOT NULL,
  export_state TEXT NOT NULL,      -- pending | done
  git_commit TEXT,
  status TEXT NOT NULL DEFAULT 'applied'   -- applied | rolled_back
);
CREATE UNIQUE INDEX _promotions_join   ON _promotions (join_id)   WHERE status = 'applied';
CREATE UNIQUE INDEX _promotions_digest ON _promotions (digest_id) WHERE status = 'applied';
CREATE TABLE _idmap (
  promotion_id INTEGER NOT NULL, family TEXT NOT NULL, draft_id TEXT NOT NULL, store_id TEXT NOT NULL,
  how TEXT NOT NULL,               -- new | merged | unchanged
  PRIMARY KEY (promotion_id, family, draft_id));
CREATE TABLE _origin (
  table_name TEXT NOT NULL, row_key TEXT NOT NULL, promotion_id INTEGER NOT NULL,
  join_id TEXT NOT NULL, digest_id TEXT NOT NULL, dispatch_id TEXT NOT NULL,
  PRIMARY KEY (table_name, row_key));
```

`_migrations` gets a row for version 2. `_history` already exists and receives one row per inserted row (action `promote`, with after-image) and per rollback.

**Reference map used by the remap** (column, family):
- Entity IDs `E####`: `entities.entity_id` (defines), `actors.entity_id`, `entity_aliases.entity_id`, `entity_events.entity_id`, `event_people.entity_id`, `relationships.from_id` and `to_id` (values beginning `E`; `A####` values are actors and are untouched).
- Event IDs `IEVT-...`: `entity_events.event_id` (defines), `event_conflicts.event_id`, `event_people.event_id`, `event_stage_history.event_id`, `issue_events.event_id`.
- Defining-only families: `event_stage_history.stage_history_id`, `event_people.event_person_id`, `event_conflicts.conflict_value_id`, `issue_events.issue_event_id`, `entity_aliases.alias_id`, `actors.actor_id`.
- Issue IDs (`WNY-YYYY-NNN`) are not allocated by Joins; a delta row whose issue ID already exists is an error.

## 4. Commands

All take `--root` and `--json`; every write previews first.

| Command | Does |
|---|---|
| `store clone --to PATH` | create a rehearsal copy (database via `VACUUM INTO`, exports, its own git repo, authority `rehearsal`); never overwrites |
| `store promote JN-#### [--resolve X=Y ...] [--bay PATH]` | preview: verify the chain, compute the delta, the ID map, merges and possible duplicates, run validation on the result, print the plan and its hash. Writes nothing |
| `store promote JN-#### --apply --plan-sha256 HASH --reviewer NAME` | apply as in P11. Refused on a `seeded-copy` store |
| `store rollback --promotion N` | P12; preview then `--apply` |
| `store sync` | complete the export and git steps of a promotion left pending; preview then `--apply` |
| `store history [--table T] [--promotion N]` | print the change history |
| `store cutover` | set authority `live` (section 5); preview then `--apply`; owner only |

**Illustrative plan output** (JN-0002 into a store at the seed state; real values would come from the run):

```
promote JN-0002 (digest DG-0013, dispatch DP-0017) into rehearsal store
  chain verified: digest accepted, Join accepted, proposal hash matches, base equals store at seed
  entities        +2   E0154 Worksport Ltd. (new, unchanged id)   E0155 MACNY (new, unchanged id)
  entity_events   +5   IEVT-2026-000011..15 (unchanged)
  event_stage_history +5   ISH-2026-000011..15 (unchanged)
  merges: none     possible duplicates: none     not carried: none
  validate: no new findings
  plan sha256: 4f1c...   apply with: --apply --plan-sha256 4f1c... --reviewer NAME
```

## 5. Authority and cutover

`store cutover` is the owner decision (tracker DEC-19 / X-15). Its preconditions: `store verify` and `store validate` pass; a rehearsal of JN-0001 reproduced the approved view (AT1); the owner states that `na-research` `intel/` is frozen. It records the `na-research` main commit at that moment and the store's git head in `_meta` and `PROVENANCE.json`, then sets `authority = live`. Until then `na-research` main remains the merge target and the seeded store is read-only for promote. After cutover, anything merged into `na-research` `intel/` is out of sync and must be reconciled by hand; that is why the freeze is a precondition.

## 6. Interaction with the rest of the plan

- **A3 (stage from the live store)** is independent and still worthwhile: staging from the store's export reduces overlap going forward. It does not remove the need to remap, because parallel workspaces still start from the same base.
- **A6 (reviewer identity)**: apply needs a verified reviewer. Until A6 exists, apply accepts a typed name and records `approved_verified = 0`, so the weaker approval is visible. Once A6 exists, apply requires an authenticated review session.
- **A10**: `store validate` is the gate before and after (P11). It is extended with delta-shape checks (format of every new ID, every reference resolves after the remap).
- **State API (D12)**: promote already fits preview-then-apply on a plan hash; it becomes `store` resources and actions there without change.
- **Mirror**: copying the exports to `service-data` after a promotion is a separate step (not part of promote).

## 7. Acceptance tests (run on rehearsal clones first)

| # | Test | Expected |
|---|---|---|
| AT1 | Promote JN-0001 into a clone of the seed | identity ID map; all 15 tables equal the approved isolated view; validate clean; 23 history rows (7 entities, 8 events, 8 stage-history rows) and 23 origin rows |
| AT2 | Promote JN-0001, 0002, 0003, 0004, 0005 in order | 19 new entities, 3 merges, 172 entities, 33 events, 1 possible duplicate event blocking until resolved; validate clean; no ID used twice |
| AT3 | Same five in the reverse order | same counts and the same set of company names and event content; only ID values differ |
| AT4 | Replay an applied promotion | returns the recorded result; changes nothing |
| AT5 | Unaccepted Join, changed proposal, changed reviewed hash, base not a prefix | each refused with the reason |
| AT6 | Apply with a stale or wrong plan hash; apply after another promotion changed the store | refused; preview must be re-run |
| AT7 | Two applies at once | one waits or fails on the lock; no partial result |
| AT8 | Kill the process after COMMIT and before export | `status` shows a pending promotion and drift; `store sync` completes it; the export commit exists |
| AT9 | Roll back the latest promotion; try to roll back an earlier one | the first restores the prior tables exactly; the second is refused |
| AT10 | Edit an export file or a database cell after a promotion | `verify` catches it |
| AT11 | Promote on the real `seeded-copy` store | refused |
| AT12 | A possible duplicate company or event | apply blocked; resolved with `--resolve`; the plan hash changes with the resolution |
| AT13 | A second Join for an already promoted digest | refused (P6) |

AT1 to AT3 use the five real proposals and need no new data. AT8 is done with a deliberate failure injected in a test build of the command, not by killing the real store.

## 8. Build order

1. **Migration 2 and `store clone`** (S): the three tables, `_migrations` row, the authority `rehearsal` state, `history`.
2. **Read-only plan** (M): chain verification, delta by prefix, ID allocation and remap, company and event matching, delta validation, plan hash. Testable immediately against the five real proposals; AT1 to AT3 can be demonstrated here without writing anything.
3. **Apply** (M): lock, transaction, history/origin/map rows, post-validation, export, git, pending/sync; AT4 to AT8, AT12, AT13.
4. **Rollback and sync** (S): AT9, AT10.
5. **Cutover** (S): after the owner decides.
6. **Operator and state API surface** (with Phase 3).

Tracker mapping: A2 = steps 1 to 3; A3 independent; A7 = P9; A10 = validation in step 2 and 3; A12 = tests for steps 2 to 4 (the only tests the owner agreed to keep); C7 = `_history` and rollback; X-15 = step 5; X-16 (`store restore`) and X-17 (foreign keys) follow.

## 9. Risks

- **R1. A wrong merge.** An exact-name merge attaches events to the wrong company if two firms share a name. Mitigation: merges are listed in the plan the owner approves; nothing existing is edited; rollback exists.
- **R2. Over-blocking.** Possible-duplicate rules may block too often. Mitigation: thresholds are starting values; the plan shows exactly what matched.
- **R3. Lineage ambiguity.** `ART-` and `EVT-` strings from different Joins look alike. Mitigation: `_origin` and `integration_run_id`; real fix is a store-level article registry, not in this design.
- **R4. Promote before cutover by mistake.** Mitigation: refused on `seeded-copy`.
- **R5. Concurrency with `na-research`.** After cutover, merges into `na-research` `intel/` would be lost. Mitigation: the freeze precondition.
- **R6. Drift between database and exports.** Mitigation: database is the truth; `status` and `verify` show drift; `sync` heals.
- **R7. IDs inside free text.** A remapped ID mentioned in prose stays stale. Mitigation: the plan warns. Checked 2026-11-11: none of the 68 delta rows in the five real proposals contains a draft-style ID (`E####`, `IEVT-`, `ISH-`) outside the ID columns, so there is nothing to warn about today.

## 10. Decisions needed from the owner (recommended answers first)

1. **Merge policy.** Auto-merge exact normalised-name matches (shown in the plan), and block on possible matches? *Recommended: yes.*
2. **Duplicate rule for events.** Block until resolved, and let `skip` drop an event with its dependent rows? *Recommended: yes.*
3. **One promotion per digest** until a corrective-promotion design exists? *Recommended: yes.*
4. **Evidence artifacts.** Record their path and hash only, and refuse non-zero typed counts, for now? *Recommended: yes.*
5. **Reviewer for apply.** Accept a typed name now (recorded as unverified) and require an authenticated session after A6? *Recommended: yes.*
6. **Cutover preconditions.** Is "AT1 reproduces the approved view, plus na-research `intel/` frozen" the right bar? *Recommended: yes.*

## 11. Amendments (2026-11-11, owner idea; ADOPTED by DEC-26 and DEC-27)

**A. Namespaced IDs instead of allocated IDs (replaces P10 if adopted).** New IDs are a deterministic function of the origin Dispatch and the draft ID, for example event `IEVT-DP0017-000011`, stage history `ISH-DP0017-000011`, and (recommended, for one uniform rule) entity `E-DP0017-0154`. Native Dispatch IDs are unique, so no allocation, no `max + 1`, no lock for IDs and no dependence of the plan on the store's current maximum. References are rewritten by the same pure function. Matching (P8, P9) is unchanged and is the only part that needs people. Effects: both promotion orders give identical IDs (AT3 becomes "identical in any order"); the plan goes stale only if matching results change; replaying a promotion gives the same IDs. Costs: the old and new formats coexist (seed rows stay `E0001` to `E0153`); `store validate`, Join minting (`news_core.apply_saturday`) and one regex (`WAREHOUSE_EVENT_ID`) and one sector-research validator assume the old format. Checked 2026-11-11: no code in site, heavymap, abc, operator-site, publish or service-data names a literal `E####`. Not checked: data and content files, including any published page that shows entity IDs. Open choice: use it for entities too (recommended) or keep short sequential `E####` for entities that survive matching and namespace only the other rows.

**B. Batch promotion.** `store promote JN-a JN-b ...` previews the chain cumulatively (each Join sees the previous Joins' result), and one approval covers the ordered batch under one plan hash; blocks still stop it. On the five real Joins that is one approval plus two resolutions (one company, one event) instead of five approvals plus the same two. Applies are still one transaction per Join, in the order given.

**Human touchpoints on the five real Joins under decisions 1 to 6 (checked against the real proposals):** 3 exact company merges (listed, no action), 1 possible company match that blocks (JN-0005 "TCS Industries / TCS Electronics" against the seed's "TCS Electronics, Inc."), 1 possible duplicate event, and the plan approvals.

## 12. Adopted details (2026-11-11)

- **ID format.** `ns` is the origin Dispatch ID without its hyphen (`DP-0017` becomes `DP0017`). Entities: draft `E0154` becomes `E-DP0017-0154`. Others keep the draft's family prefix and sequence and replace the year: `IEVT-2026-000011` becomes `IEVT-DP0017-000011`; likewise `ISH-`, `IPER-`, `ICV-`, `IIE-`, and aliases `A-2026-000001` becomes `A-DP0017-000001`. Actors `A0050` become `A-DP0017-0050`. Mapping is by table and column, not by pattern. IDs that a delta row references but does not define (for example an existing seed entity) are never changed. Merged entities map to the existing entity's ID.
- **AT1 changes.** Because IDs are namespaced, JN-0001 no longer reproduces the approved view byte for byte. The test is now: promote JN-0001 into a clone, map every new ID back to its draft through `_idmap`, and the 15 tables must equal the approved view. AT3 becomes: the same five Joins in the reverse order give the same IDs, not just the same content.
- **Batch and single.** `store promote JN-a [JN-b ...]` takes one or many; a single Join is a batch of one. One plan, one hash and one approval cover the ordered list; each Join is its own transaction and its own git commit. `--resolve JN-0005:E0159=NEW` or `=E0027`; events `--resolve JN-0003:IEVT-2026-000012=skip|keep`.
- **Rehearsal only.** `--include-unreviewed` lets a rehearsal clone promote Joins that the owner has not yet accepted, so the five real proposals can be exercised without faking any approval. The plan states it prominently; it is refused on a `live` store.
- **The real store is untouched.** It stays at schema 1 and `seeded-copy`. Preview runs on a temporary copy of it. Migration to schema 2 happens on clones, and on the real store only at cutover.

## 13. Built and rehearsed (2026-11-11)

Everything below ran on rehearsal clones of the real store (`assembly store clone`), through the installed commands, with the real five proposals. The real store was verified unchanged afterwards (schema 1, `seeded-copy`).

| # | Result | Evidence |
|---|---|---|
| AT1 | Pass | JN-0001 into a clone; with new IDs mapped back through `_idmap`, all 15 tables equal the approved isolated view; 23 id-map, origin and history rows |
| AT2 | Pass | Five Joins in order (with two resolutions): 19 new companies, 3 merges, 172 companies, 32 events (one duplicate skipped), validate and verify clean, 5 git commits |
| AT3 | Pass, refined | Reverse order: same 172 companies and names; 169 of 172 entity IDs identical. The 3 that differ are the companies two Joins share: they take the ID of whichever Join arrived first. One event differs for the same reason. Everything else is identical in any order |
| AT4 | Pass | Re-promoting a promoted Join is refused |
| AT5 | Partly tested | An unaccepted Join is refused. Not yet exercised: changed proposal, changed reviewed hash, base not a prefix (tracker X-19) |
| AT6 | Pass | A plan made before another promotion landed is refused; the new hash is shown |
| AT7 | Pass | While another process holds the store, apply is refused |
| AT8 | Pass | Killed after COMMIT and before export: `status` shows drift and "export pending"; `verify` fails; `sync --apply` completes it |
| AT9 | Pass | Rollback restores the earlier export byte-identically; an earlier promotion cannot be rolled back; re-promotion after rollback gives byte-identical IDs |
| AT10 | Pass | A tampered database cell is caught; duplicate IDs are refused by the database |
| AT11 | Pass | The real seeded-copy store previews but refuses to apply |
| AT12 | Pass | A possible company match (TCS) and a possible duplicate event block the plan until resolved; the resolution changes the plan hash |
| AT13 | Partly tested | A second promotion of the same Join is refused; the per-digest rule was not tested separately (X-19) |

Deviations from the design as written: rehearsal stores keep their backups beside themselves; `verify` checks the seed rows plus an accounting of the rows promotions added, not equality with the source for the whole table; `status` shows current row counts with the seed count in brackets. Not built: cutover (X-21 builds the command; the owner decides when to run it), migration of the real store (part of cutover), restore from export (X-16), a verified reviewer (X-20 after A6).

## Change log

- 2026-11-11 example-host-a: section 11 added: namespaced IDs and batch promotion proposed.
- 2026-11-11 example-host-a: v1 written from the real store and the five real Join proposals; simulation of two promotion orders included.
