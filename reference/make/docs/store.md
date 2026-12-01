> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# The intel store (`assembly store`)

SQLite is the source of truth for the live intel data. CSV exports are derived, tracked in the store's own git repo for history and rollback. The live database file is never committed and never synced (Syncthing plus SQLite WAL can corrupt it); copy it only with `assembly store backup` (`VACUUM INTO`).

Location: a MAKE-owned data root outside the code repo, `~/na/local-data/make-data/intel` (override with `$MAKE_STORE_ROOT` or `--root`). This is separate from the record root (`$MAKE_DATA_ROOT`, which holds Assembly profiles). `service-data` is a read-only mirror, not the system of record.

## Commands (all take `--json`; writes preview until `--apply`)

| Command | Does |
|---|---|
| `store status` | provenance, authority, tables and rows, integrity, WAL, export drift, git state |
| `store init --from REPO --commit SHA` | seed from a source commit; refuses if a store exists |
| `store verify` | SQLite integrity; export folder equals database; database equals the source commit (parsed content, and bytes where the source is canonical) |
| `store validate` | soft data checks: references between tables, id formats, every event has a stage row |
| `store backup` | copy the live database to `~/backups/machine-flows/intel-store/` (rehearsal stores back up beside themselves) |
| `store migrate` | add the promotion tables (schema 2); clones are created at schema 2 |
| `store clone --to PATH` | a rehearsal copy (authority `rehearsal`, its own git repo); never overwrites |
| `store promote JN-ID [JN-ID ...]` | append accepted Joins; plan first, then `--apply --plan-sha256 HASH --reviewer NAME` |
| `store rollback` | undo the latest promotion |
| `store sync` | finish the export and git steps of an interrupted promotion |
| `store history` | the change history |
| `store cutover` | make the store authoritative (owner only): needs `--confirm-frozen` and `--source-commit SHA` (the old `--na-research-commit` still works); migrates, records the cutover, sets authority `live` |
| `store restore --from BACKUP --to PATH` | rebuild a store from a backup file into a new folder; never overwrites |

## What the seed is

The 15 CSVs under `intel/` of `example-organization/na-research` at commit `a7a0059` (504 rows). That repository is retired history, not a merge target: the store replaces it, and cutover only records which commit was copied. Values are stored as exact text, so the import is lossless. Two files quote fields that need no quoting; their parsed content is identical, and `canonical_bytes = 0` records that. The workbook and notes in that folder are not imported (`PROVENANCE.json` says so).

Keys are chosen by hand per table (`entities.entity_id`, `entity_events.event_id`, and so on); `market_data`, `region_counties`, `relationships` and `sources` have no unique key and keep row order only. References between tables are checked by `validate` and are not yet enforced by the database.

## Authority

The store is a seeded copy (`authority = seeded-copy`). There is no promote step yet, so nothing is merged into it, and the source remote stays the place Joins are merged until the owner records a cutover. Not built yet: promote (real ID assignment and appending Join rows), restore from export, change history beyond the import record, enforcing foreign keys.

## Promote

`store promote` appends the rows of one or many accepted Joins. A single Join is a batch of one. It is a plan first: the plan is computed on a temporary copy of the store, so the real database is not touched until `--apply` with the plan's hash. One approval covers the ordered list; each Join is its own transaction, its own git commit and its own promotion record. Before applying it takes a backup and a lock.

**Authority.** `seeded-copy` (the real store today): promote is refused. `rehearsal` (a clone): allowed. `live`: allowed, set only by a cutover, which is the owner's decision (not built yet).

**IDs.** New IDs come from the origin Dispatch, so nothing can collide and no counter is needed: Dispatch `DP-0017` turns draft `E0154` into `E-DP0017-0154`, `IEVT-2026-000011` into `IEVT-DP0017-000011`, and so on for stage history, people, conflicts, issue links and aliases. IDs a row only refers to (an existing company) are not changed.

**Matching is the part that needs people.** For each new company: an exact normalised-name match (or an alias) merges into the existing company and is listed in the plan; a possible match (same website, similar name, or one name containing the other) blocks the plan until resolved with `--resolve JN-0005:E0156=E0027` (merge) or `=NEW`. An event that looks like one already in the store (same company, type, date and source) blocks until `--resolve JN-0003:IEVT-2026-000013=skip` or `=keep`; `skip` drops the event and the rows that depend on it. Nothing already in the store is edited. If an earlier Join in a batch is blocked, later ones are not evaluated.

**Checks.** The Join and its digest must be accepted (the same chain `pipeline release` checks), the Join's rows must extend the store's seed rows exactly, typed evidence counts must be zero, one promotion per digest, and `store validate` must show nothing new after the insert. `--include-unreviewed` (rehearsal stores only) lets a clone take Joins the owner has not accepted, so real proposals can be exercised without any faked approval.

**Recovery.** The database is the truth. If the process stops after the commit and before the export, `status` shows the promotion with `export pending` and drift, and `store sync --apply` completes it. `store rollback` removes the latest promotion's rows (earlier ones are refused), and the export folder then equals the commit before it. Re-promoting after a rollback gives byte-identical IDs.

**Not built yet:** cutover (`authority = live`), migration of the real store, restore from export, a verified reviewer (the name typed with `--reviewer` is recorded as unverified).

## Cutover and restore

**Cutover** is the owner's decision (tracker X-15). Preview shows what blocks it. It is refused unless the store verifies and validates, the owner confirms the source repository's `intel/` is frozen, and the frozen commit is named. Applying takes a backup, migrates to schema 2, records the cutover (who, when, the frozen commit, the store head before) in `_meta`, `PROVENANCE.json` and `_history`, sets authority `live`, and commits. After it, promote works on the real store, and anything merged into the source repository's `intel/` is out of sync and must be reconciled by hand, which is why the freeze comes first. The command was built and tested on clones only; no agent runs it on the real store.

**Restore** rebuilds a store from a backup file made by `store backup`. The backup carries everything (data, history, promotions, id map), so the rebuilt store verifies, validates and exports identically; the restore itself is recorded as a `restored_from` and `restored_at` entry and one history row. A corrupt or non-store file is refused, and restore never overwrites. Restoring from the CSV exports alone is not possible yet: they hold the data tables but not the history, promotions or id map (tracker X-22).

Note on backups: a live store backs up to `~/backups/machine-flows/intel-store/`; rehearsal clones back up beside themselves.

## Re-checking promote

`python3 scripts/store_promote_acceptance.py` runs 21 acceptance checks (plan 29 section 7: the approved view reproduced, five Joins in both orders, replay, stale plan, lock, crash recovery, rollback, tamper, the real store refusing, and eight refusal paths) on throwaway clones and scratch copies of the record root. It takes about 25 seconds and never writes to the real store or real records. Run it after any change to `assembly/store.py` or `assembly/promote.py`. It is an acceptance script against real data, not a unit-test suite.
