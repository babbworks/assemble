> **Imported reference — working-file-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# 27: MAKE scale-up: the live intel store and the improvement backlog

Status: active (started 2026-11-11 example-host-a). Phase 0 done 2026-11-11 except the owner items: Layer 1 terminal commands are committed on branch `layer1-stage-commands` (unmerged, unpushed) and installed on Example Host A as `82fdba5` for `make` and `join`. The live-store home is undecided and waits on the owner. **Tracking update (2026-11-21):** work is tracked in WORK and MAKE-owned registers. Linear tickets and IDs are optional and are not prerequisites for MAKE system work or branch names; this supersedes earlier ticket-dependent wording below.

Scanning and Dispatch volume are about to rise a lot. A walk through the Review & Join backlog on 2026-11-10/11 showed where the pipeline will strain first: where approved Joins land, how IDs are minted, who is trusted to decide, and how fast review can keep up. This plan holds the two batches of improvement suggestions from that walk, tagged so they can be sorted, plus the Layer 1 status and the open decisions. Companion docs: plan 24 (Operator site), plan 22 (WORK coordination), plan 26 (asks of Example Host A).

**Next owner decisions:** review of JN-0002 to JN-0005, the entity worksheet, and (later) the cutover date (DEC-19). The store home (A1) is decided: the MAKE-owned data root.

**Status tracker (source of truth for status, pickup notes, decisions and artifact locations):** `plans/27-tracker/` (read its README first). Dispatch and scanning specs: `plans/28-make-dispatch-and-scanning-specs.md`. Store promote design: `plans/29-store-promote-design.md`. The checkboxes below are a narrative snapshot; on any conflict the tracker wins.

## 1. How to read the tags

- **Area:** `store` · `ids` · `identity` · `review` · `dispatch` · `promotion` · `tooling` · `ops` · `docs` · `testing`
- **Size:** `fundamental` (changes how the system works) or `minor` (adjustment).
- **Priority:** `P1` do first · `P2` next · `P3` when convenient.
- **Batch:** A = architecture and scale-up answer; B = further improvements; C = broad MAKE ideas; D = deepening round (all 2026-11-11).

## 2. Batch A: the live store and the scale-up design

- [x] **A1** `store` `fundamental` `P1` (done 2026-11-11 example-host-a: owner chose the MAKE-owned data root; seeded at `~/na/local-data/make-data/intel`, store git `cae072c`, authority seeded-copy): Keep the live `intel/` outside the MAKE repo (MAKE's `AGENTS.md`: no data here; `services/README.md`: native state external). External data root on Example Host A, e.g. `~/na/local-data/intel-store/`, its own git repo, MAKE the only writer, `service-data` the read-only mirror (its README: delivery and snapshots, not a system of record). **Decided by the owner 2026-11-11.** Cutover to authoritative is a separate decision (tracker DEC-19).
- [ ] **A2** `ids` `fundamental` `P1`: Mint real IDs at one point. Workspaces use provisional IDs (`P-0001` style); `promote` assigns `E####`/`IEVT-` from the store under a lock. Cause today: every workspace starts from the same snapshot, so JN-0002 to JN-0005 each mint `E0154` onward (checked 2026-11-11 from their `changes.json`).
- [ ] **A3** `store` `fundamental` `P1`: Stage from the live store, not the bundled snapshot. Record the store commit each proposal was built on; `promote` refuses or re-resolves if the base moved. (Staging copies `intel/` from `domains/regional_news/resources`, `services/join/stage_packets.py` lines 78-80.)
- [ ] **A4** `identity` `fundamental` `P2`: Entity resolution at intake. Match names, aliases and website domains; grow the alias table when people confirm matches. 15 of 18 events lacked an entity on 2026-11-11 and entity-match candidates were empty for those digests.
- [ ] **A5** `review` `fundamental` `P2`: Route review by the flags already in the data (`identity_unresolved`, `reported_only`, `not_ready`). Bulk-approve only clean, dated, primary-source records by rule; flagged ones go to a person.
- [ ] **A6** `review` `fundamental` `P1`: Bind reviewer identity. `assembly pipeline review` accepted a typed name with no login (used for DG-0001 to DG-0014 on owner instruction); the Operator flow requires `assembly review login`.
- [ ] **A7** `promotion` `fundamental` `P2`: Dedupe across digests at promotion (entity + event type + date + source). W44 and W45 runs overlapped.
- [ ] **A8** `dispatch` `fundamental` `P3`: Retire the legacy `assembly pipeline` route to a Join in favour of `assembly route`; two paths double the surface.
- [x] ~~**A9** `docs` `minor` `P3`: Fix the stale `packet stage` mention in `docs/regional-routing.md`~~ dropped 2026-11-11: the claim was wrong. `join-service packet stage` exists; `join-service --help` simply does not list it because `cli.py` handles `packet` before argparse. Optional follow-up: list `packet`, `edition`, `records` in `--help`.
- [ ] **A10** `promotion` `minor` `P2`: Validate gate before and after promotion (no duplicate IDs; every event points at a real entity). `join-service warehouse validate` exists.
- [ ] **A11** `tooling` `minor` `P3`: Index for `assembly stage queue`; it starts one subprocess per digest.
- [ ] **A12** `testing` `minor` `P1`: Tests around `promote` first (the only step that writes the store). Tests elsewhere stay cut for now per owner.

## 3. Batch B: further improvements

- [ ] **B1** `dispatch` `fundamental` `P1`: Backpressure. Cap unreviewed digests per region; warn or refuse to freeze new Dispatches past the cap. Twelve digests sat in review for days.
- [ ] **B2** `dispatch` `fundamental` `P2`: Shared content-addressed evidence cache (URL, hash, fetched-at) checked before spending budget; record blocked or paywalled domains so later Dispatches skip or reroute. DG-0014: 21 access failures of 48 links; `cycle learn` is the natural home.
- [x] **B3** `tooling` `fundamental` `P1` (done 2026-11-11 example-host-a, `assembly/stage_model.py`; Operator `floor.py` does not read it yet): Define the stage order once as data (stage, next action, who may act). It is encoded separately in `operator_site/floor.py`, `assembly/stages.py` and the routing docs.
- [ ] **B4** `tooling` `fundamental` `P2`: Replayable multi-step commands: idempotency keys and receipts so a half-finished `stage join` can resume (as `route propose` already does).
- [ ] **B5** `ops` `minor` `P3`: Cheaper workspaces: shared base plus a small overlay instead of copying all of `intel/` and `research/news` per packet (about 1 MB each now).
- [ ] **B6** `ops` `minor` `P3`: Retention and an index for run folders under `~/na/runs/` (what, when, which JN, safe to delete).
- [ ] **B7** `review` `minor` `P2`: A `basis` field on each decision (individual, bulk or rule) plus what ran it.
- [ ] **B8** `review` `fundamental` `P3`: An audited correction path for digest decisions (immutable today; rework needs a fresh Dispatch).
- [ ] **B9** `ops` `minor` `P3`: Autos check that every installed tool has a source repo. The Operator checkout holds only a README; the code exists only in `~/.local/opt/operator-site/current`.
- [ ] **B10** `testing` `minor` `P2`: One end-to-end smoke fixture (synthetic digest to Join to promote to edition) run after changes.
- [ ] **B11** `dispatch` `minor` `P3`: Report spend per region and week against budget (usage is externally reported, not metered).
- [ ] **B12** `tooling` `minor` `P3`: Days-in-stage and a stuck flag in `assembly stage queue`.

## 4. Suggested order

1. A1 (owner decision), B1, B3, A12.
2. A2, A3, A6 with the store build: external store from na-research `main` at commit `a7a0059`, then `assembly store status | validate | promote`, rehearsed on JN-0001.
3. B2, A4, A5, A7, B7 as volume grows.

## 5. Layer 1 status (terminal review and stage commands)

Where: worktree `~/work/make--layer1-stage-commands`, branch `layer1-stage-commands`, commits `45e6c64` and `82fdba5` on top of `803df8f`. Not pushed, not merged. Tests skipped on owner instruction (MAKE `AGENTS.md` says tests first). Docs: `docs/stage-commands.md` in that branch.

**Base branch finding (2026-11-11):** the installed MAKE was `803df8f` from the unmerged branch `codex/na-389-native-requests` (13 commits ahead of `main`; it carries `assembly request`, `review`, `returns`, `dispatch-console` that Operator uses). Installing a branch cut from `main` would have removed those, so the work was rebased onto `803df8f`. `a105e42` (the old Join install) is an ancestor of it and `services/join` did not change between them. **Merging order matters:** `codex/na-389-native-requests` must land on `main` before `layer1-stage-commands`, or both are merged together; do not merge Layer 1 alone.

**Installed:** `autos deploy` of `82fdba5e85ca` for `make` (launcher `assembly` preserved, hash `5a75b325…`) and `join`; `~/.config/autos/deb-services.json` updated (backup `~/backups/machine-flows/deb-services.json.2026-11-11`). Regression checks after install: `assembly returns state`, `assembly review context`, `join-service capabilities` OK. **Rollback:** repoint `/fast/tools/local-opt/make/current` to `releases/803df8fcb057` and `/fast/tools/local-opt/join/current` to `releases/a105e423ba0a` (old releases are kept), or redeploy those commits with `autos deploy ... --apply`.

- [x] `assembly stage queue | model | legend | show | packet | arrival | unassigned | assign | prepare | approve | join | bay | edition | draft`, every one with `--json` and `--brief`; `join-service records list | decide | unassigned | assign` (built 2026-11-11 example-host-a).
- [x] Tested read-only on the real records; write paths tested on a copy of the DG-0006 workspace, plus real runs of `prepare` (DG-0007) and `approve` (DG-0003, DG-0007). `bay`, `edition` and `draft` were only previewed (`bay` on JN-0001); `edition` and `draft` were not run because no bay exists.
- [x] Bundle printout (`stage show PB-…`), raw returned-packet view (`stage arrival`), provisional `P-####` labels in `stage show JN-…`.
- [x] B3 stage order defined once in `assembly/stage_model.py` (`stage model`); C18 legends (`stage legend`, `packet --legend`); C26 `--json`/`--brief`.
- [x] Docs, commit, install through Autos (2026-11-11 example-host-a).
- [ ] Not built: `stage trace`/`history` (Phase 3), listing `packet`/`edition`/`records` in `join-service --help`.

## 6. Open data work (as of 2026-11-11)

- [x] 12 digests accepted as reviewer "Example Owner" on owner instruction (DG-0001, 02, 04 to 09, 11 to 14); DG-0003 and DG-0010 were already accepted.
- [x] Join proposals recorded, unreviewed by owner request: JN-0002 (DG-0013), JN-0003 (DG-0002), JN-0004 (DG-0011), JN-0005 (DG-0012). **Hazard:** their new entity IDs overlap (see A2); do not promote without the remap.
- [x] DG-0003: 5 records approved as "Example Owner" (2026-11-11, `assembly stage approve`).
- [x] DG-0007: staged at `~/na/runs/2026-11-11-dg0007-review`; 45 records (12 articles, 23 claims, 10 events) approved as "Example Owner".
- [ ] **30 events in nine digests need an entity** (DG-0001, 03, 04, 05, 06, 07, 08, 09, 10). Worksheet: `~/na/runs/2026-11-11-entity-assignment/entity-assignment.csv` (fill `YOUR_ENTITY_ID`, then `assembly stage assign --sheet … --reviewer NAME`). It supersedes the 18-event sheet of 2026-11-10.
- [ ] DG-0010's loose event (EVT-2026-000031, Premier Precision Machining) cannot be assigned inside JN-0001 (already accepted); it needs a new Join after promotion, or a decision to leave it.
- [ ] After assignment: `assembly stage join DG-…` for DG-0001, 03, 04, 05, 06, 07, 08, 09.
- [ ] Owner review of JN-0002 to JN-0005 (`assembly stage show JN-…`, then `assembly pipeline review`).

## 7. Where the live store is today (found 2026-11-11)

- Production `intel/` is `main` of `example-organization/na-research` (not archived on GitHub; last push 2026-11-10 05:46 UTC; local archive `/example/workspace/making/repository-archives/research-history`, HEAD `a7a0059`, 153 entities, matches `origin/main`).
- Read-only copies: `service-data` `originals/research/intel` and `exports/legacy-views/production-intel`; `~/na/shared/research/originals/intel`; MAKE `domains/regional_news/resources/intel` (the snapshot every packet was staged from).
- No MAKE code merges a bay into any store ("owner merge/publication still required"). The older `renumber_scan_ids.py` and `resolve_scan_csv_merge.py` cover git-branch scan merges and `PREFIX-YYYY-NNNNNN` IDs only, not `E####`.

## 8. Owner decisions and approvals (2026-11-11)

- Owner approved all of batches A, B, C and D as direction (not a go-ahead to build everything at once; sequencing still follows section 4 and each build step previews first).
- **SQLite:** every data asset that is best served by its own SQLite gets its own SQLite. The intel store is the first. CSV or JSON stays as derived export for git and `service-data`.
- **Starting point:** the one versioned state API (C29, D12).
- **Very important to owner:** C9 parent/subsidiary model; C14 automatic follow-up questions from gaps; C16 budget calibration with recursive learning; the dispatch and scanning ideas (C10 to C16, D1 to D11) to be fleshed out.
- **Correction:** the claim that people and relationships are always zero was wrong. Issue One has people identified from its articles, and the store has `event_people.csv`. Only the 14 reviewed digests returned zero people and relationships; whether a run extracts them is a recipe choice (C1).
- **Claims, checked 2026-11-11 in `services/join/news_core.py`:** in the Join path used for JN-0002 to JN-0005, a claim's value is not written to the store. Claims only add the articles behind an event to its `source_article_ids`, create follow-up tasks when decided F or X, and are checked for orphans. The newer regional-evidence extension (proposal counts `field_evidence`, `assessments`, `observations`) may carry them; not verified for our returns (C4).

## 9. Batch C: broad MAKE ideas

- [ ] **C1** `dispatch` `minor` `P2`: People and relationship extraction as an explicit recipe option; find out why the 14 digests returned none.
- [ ] **C2** `data` `fundamental` `P2`: Derive confidence from evidence (primary vs company-reported, corroboration count, date certainty); today every row seen was `medium`.
- [ ] **C3** `data` `minor` `P3`: Review the event-type taxonomy; `other_material_update` is the catch-all (3 of 5 events in DG-0013).
- [ ] **C4** `data` `minor` `P1`: Decide where claims should land (store fields or evidence extension) so claim review is not wasted effort.
- [ ] **C5** `dispatch` `minor` `P3`: Date-recovery Dispatch for links with no publication date (17 of 48 in DG-0014).
- [ ] **C6** `store` `fundamental` `P1`: SQLite per data asset (see D14); intel store first.
- [ ] **C7** `store` `fundamental` `P2`: Append-only change history with rollback.
- [ ] **C8** `data` `minor` `P3`: Geocode at facility or event-address level, derived and cached (not per entity).
- [ ] **C9** `identity` `fundamental` `P1`: Parent/subsidiary and facility model with typed, dated, sourced edges (see D15).
- [ ] **C10** `dispatch` `fundamental` `P1`: Coverage ledger: the known universe of sources per region and sector with last-checked dates.
- [ ] **C11** `dispatch` `fundamental` `P1`: Deterministic monitors (RSS, sitemaps, change detection) for known sources; model only interprets changes.
- [ ] **C12** `dispatch` `fundamental` `P1`: Dispatch templates (see D9).
- [ ] **C13** `dispatch` `minor` `P2`: Retry-only-the-failures Dispatch (21 failed links in DG-0014).
- [ ] **C14** `dispatch` `fundamental` `P1`: Automatic follow-up questions from gaps (see D1).
- [ ] **C15** `dispatch` `minor` `P3`: Second-executor verification for high-stakes events.
- [ ] **C16** `dispatch` `fundamental` `P1`: Budget calibration and recursive learning (see D3 to D5).
- [ ] **C17** `review` `minor` `P2`: Run packet checks and injection-string detection at receive; show warnings in `stage show`.
- [x] **C18** `tooling` `minor` `P1` (done 2026-11-11 example-host-a: `stage legend`, `packet --legend`): In-tool legends for stage, flags and decision codes from `controlled-values.json`.
- [ ] **C19** `tooling` `minor` `P3`: Risk-ordered, keyboard-first Operator review.
- [ ] **C20** `review` `minor` `P3`: Optional two-person rule for promotion and publish.
- [ ] **C21** `edition` `minor` `P2`: Pre-publish report (qualifiers, withheld items, dead links) and archived copies of cited pages.
- [ ] **C22** `edition` `minor` `P3`: Corrections log for published items.
- [ ] **C23** `tooling` `minor` `P2`: `assembly stage trace` (event back to Join, digest, Dispatch, question).
- [ ] **C24** `tooling` `minor` `P3`: `assembly stage history ID`.
- [ ] **C25** `ops` `minor` `P2`: `assembly doctor` (record root, connection files, runtime configs, installed vs source revision, review sessions).
- [x] **C26** `tooling` `minor` `P1` (done 2026-11-11 example-host-a, every `stage` command): `--brief` and `--json` on every `stage` command (agent token cost).
- [ ] **C27** `ops` `minor` `P3`: Daily "needs you" digest to Agenda via `mach note` (needs a recorded scheduled job, `inventory/<host>/76-custom-scheduled-jobs.md`).
- [ ] **C28** `tooling` `minor` `P3`: Shell completion for IDs; `stage open EVT-…`.
- [ ] **C29** `tooling` `fundamental` `P1`: One versioned state API for the CLI and Operator (see D12, D13).
- [ ] **C30** `docs` `minor` `P2`: Glossary and one-page diagram (digest, bundle, Dispatch, arrival, Join, bay).
- [ ] **C31** `testing` `minor` `P2`: Golden dataset regression run.

## 10. Batch D: deepening round

- [ ] **D1** `dispatch` `fundamental` `P1`: **Gap register and sweep Dispatches.** Normalise every open gap (unresolved or failed links, unknown dates, unmatched entities, F/X decisions, each digest's "Gaps and next work") into one register: type, origin digest, priority, age, cost estimate. A routine sweep Dispatch draws a budget-sized batch from it and writes results back, closing gaps with lineage to the originating digests. This is the combined multi-dispatch follow-up.
- [ ] **D2** `dispatch` `fundamental` `P1`: **Two sweep modes.** Rider: extra custom questions ride on a sweep and share its fetched evidence. Fork: clone a prior Dispatch's question set and add custom inquiries as a new Dispatch with `derived_from` lineage and a question-set diff.
- [ ] **D3** `dispatch` `fundamental` `P1`: **Per-question outcome ledger** (answered, partial, unsearched, failed) so riders do not dilute attribution and learning has a unit.
- [ ] **D4** `dispatch` `fundamental` `P1`: **Performance ledger and learning loop.** Per question class, recipe and source type record cost (minutes, pages, queries) and yield (events, unique entities, acceptance rate). The planner proposes budgets from past usage plus headroom and finds stopping points from the yield curve; harness early-stop after N pages with nothing new. Proposals only; `cycle evaluate/learn` and a human decide.
- [ ] **D5** `dispatch` `fundamental` `P1`: **Weekly budget portfolio.** Split a total across regions, sectors, sweeps and discovery by priority and marginal yield, with a reserve. Headline metrics: cost per accepted event, cost per closed gap.
- [ ] **D6** `review` `minor` `P1`: **Structured reason codes** on R, D and F (duplicate, out of region, not new, unsupported, wrong entity, stale). Review decisions become the learning signal for source and recipe priors.
- [ ] **D7** `dispatch` `fundamental` `P2`: **Recipe experiments.** Versioned recipes; run versions on matched question sets, compare yield, promote winners with a changelog.
- [ ] **D8** `dispatch` `minor` `P2`: **Question bank hygiene:** near-duplicate detection, retirement, merge, and a revisit cadence per question class.
- [ ] **D9** `dispatch` `fundamental` `P1`: **Templates** = question selection (a fixed set or a rule over the master question list) + execution recipe + time-plan policy + budget policy + expected outputs and success measure + review policy. Instantiated per week and region into a Preparation Bundle for human review.
- [ ] **D10** `dispatch` `fundamental` `P2`: **Entity watch-lists:** periodic checks per entity (newsroom, filings), with cadence by past activity.
- [ ] **D11** `data` `fundamental` `P2`: **Event lifecycle linking.** Match new reports to existing events as stage updates (intent, announced, approved, award, under way, completed) instead of new events, and schedule revisits by stage.
- [ ] **D12** `tooling` `fundamental` `P1`: **State API design.** Resources: questions, bundles, Dispatches, arrivals, digests, records, Joins, bays, editions, gaps, entities. One envelope; `queue` and per-ID reads; every action as preview then apply bound to a plan hash; idempotency keys; versions or ETags; machine-readable next actions with permissions; the CLI's `--json` is the same payload (CLI as a thin client); loopback only, using the existing review-session auth; contract tests.
- [ ] **D13** `tooling` `fundamental` `P2`: **Change feed:** every state change emits an event (digest.received, record.decided, join.proposed). Operator, notifications, metrics and the learning ledgers all consume it.
- [ ] **D14** `store` `fundamental` `P1`: **SQLite estate rules.** One writer per database; WAL; versioned migrations in code; `PRAGMA foreign_keys=ON`; integrity check on open; exports to CSV or JSON as derived artifacts. Never sync a live database file (Syncthing plus WAL can corrupt); replicate with `VACUUM INTO` snapshots. A small catalog lists each asset, its version and its owner. Cross-database references use stable IDs, not foreign keys. Standard library `sqlite3` only.
- [ ] **D15** `identity` `fundamental` `P1`: **Entity resolution service.** Blocking plus scoring on name tokens, aliases, website domain, city and parent, with explainable scores; confirming a match adds an alias; merges and splits with redirects; non-company types (municipality, institution, program) and facilities as first-class entities.
- [ ] **D16** `review` `minor` `P2`: **Audit bulk approvals:** spot-check a random sample with a skeptical verification Dispatch, and track agreement between rule approvals and later human decisions.
- [ ] **D17** `review` `minor` `P3`: **Review by cluster** (all events for one entity or source together), with "similar to previously accepted" hints.
- [ ] **D18** `dispatch` `minor` `P2`: **Typed access failures** (paywall, 403, JavaScript shell, timeout, robots), each with its own remedy.
- [ ] **D19** `dispatch` `minor` `P2`: **Politeness:** per-domain rate limits, robots handling and a blocked-domain policy.
- [ ] **D20** `ops` `minor` `P2`: **`assembly stage metrics`:** weekly Dispatches, spend, accepted records, cost per accepted event, backlog age, gap-register size.
- [ ] **D21** `ops` `minor` `P3`: **Restore drill** monthly from the `service-data` checkpoint into a scratch root (Autos restore).

## 11. Execution plan (drafted 2026-11-11)

Sizes are relative effort: S (one session), M (a few sessions), L (several, with review points). No dates are promised. Item IDs refer to sections 2, 3, 9 and 10.

**Rules for the whole programme**
- At most two phases in flight. Every phase ends with a gate that is checked on real data, with previews shown before any apply.
- Anything that writes the live store is rehearsed first on a copy, then on JN-0001, with a tested rollback.
- Code stays standard-library Python (MAKE rule). Deterministic code does the work; agents are not in the loop for review or routine runs, to protect quota.
- Earlier plan: create an epic and one issue per phase in "NA Research Systems" and rename branches with NA numbers. Superseded 2026-11-21 by the owner decision above; continue through WORK/MAKE registers without waiting on Linear.
- Tests: the owner cut routine tests; the exceptions that stay are the `promote` tests (A12), the end-to-end smoke fixture (B10), and the golden dataset (C31).
- Every new login service, scheduled job or tracked folder gets its inventory entry in the same task (machine-flows rules).

### Phase 0: settle and stabilise (S to M)
Items: finish Layer 1 (section 5) · C18 legends · C26 `--brief` and `--json` · A9 doc fix · B3 one stage definition · commit and install through Autos · clear the open data work in section 6, except promotion.
Owner decisions: A1 (store home); C4 (should claim values populate event fields).
Gate: `assembly stage` installed and recorded with provenance; `stage queue` shows only owner reviews and the store as open.
Result 2026-11-11: gate met for installation and provenance (section 5). Still open in this phase, all owner-dependent: A1 and C4 decisions, filling the entity worksheet, reviewing JN-0002 to JN-0005, and merging the base branch.

### Phase 1: store, IDs, promotion (L, the critical path)
Items: A1 · C6/D14 SQLite estate rules (catalog, migrations, backup, no live-file sync) · create the intel store from na-research `main` at `a7a0059`, imported to SQLite and exported back byte-identical to the source CSVs as proof · A2 provisional IDs · A3 stage from the live store, recording the base commit · A10 validate gate · A7 dedupe · C7 change history · A6 reviewer identity binding · `assembly store status | validate | promote` · A12 tests · mirror and checkpoint to `service-data` · D21 restore drill.
Depends on: Phase 0 decisions.
Rehearsal order: copy, then JN-0001 (already approved), then JN-0002 to JN-0005 after owner review, one at a time.
Gate: JN-0001 promoted; validate passes before and after; rollback performed once on purpose; restore drill passes.
Progress 2026-11-11: store created and verified (`assembly store`: status, init, verify, validate, backup); seeded copy of na-research `a7a0059`, 504 rows, all checks pass. Not built: promote (A2, A3), restore (X-16), enforced foreign keys (X-17), cutover (X-15). Nothing merges into the store yet.

### Phase 2: instrument now, learn later (M, can start beside Phase 1)
Items: D6 reason codes · B7 `basis` on decisions · D3 per-question outcome ledger · D4 performance ledger (capture only, no planner) · D18 typed access failures · D13 change feed · B1 backpressure · C17 packet checks and injection-string detection at receive (added to this phase 2026-11-11; it had been left unassigned). Aliases: C16 = D3 to D5; C29 = D12.
Why early: learning needs history, so capture starts before any planner exists. The reason codes and basis change the decision schema, which is cheaper to do before review volume grows.
Gate: new runs write ledger rows; a Dispatch is refused when the review backlog passes its cap.

### Phase 3: state API and Operator (L)
Items: D12 state API, reads first (queue, items, trace) and then actions as preview and apply on a plan hash · CLI as a thin client · C23 `stage trace` · C24 history · C28 completion and `stage open` · Layer 2 exports (floor stages Inspect and Publish live) · Layer 3 screens (records, Join, bay, publish handoff, Next-step button) · C19 risk-ordered review · C27 daily digest · A11 queue index · B12 stuck ages · C30 glossary.
Depends on: B3 and D13 from earlier phases; the store from Phase 1 for the Join screens.
Gate: any item can be moved to its next stage from Operator, including bay and edition; publish remains a human push.

### Phase 4: entities and identity (L, parallel with Phase 3)
Items: D15 resolver · C9 parent/subsidiary and facilities · A4 intake matching · non-company entity types · C8 facility-level geocoding, derived and cached.
Depends on: Phase 1 store.
Gate: the unmatched share of events in a new digest falls measurably against the 15 of 18 seen on 2026-11-11; merges and splits tested with redirects.

### Phase 5: dispatch scale engine (L)
5a: D1 gap register and sweeps · C14 follow-up questions from gaps · D2 rider and fork modes · C13 retry-only-failures · D9/C12 templates · D8 question hygiene · C1 people and relationship recipe option · C5 date recovery.
5b: B2 evidence cache · C10 coverage ledger · C11 deterministic monitors · D19 politeness · D10 watch-lists · D11 event lifecycle linking.
Depends on: Phase 2 ledgers; Phase 1 store.
Gate: one combined sweep run end to end from the gap register, with results written back and gaps closed with lineage.

### Phase 6: learning and calibration (M, needs several weeks of Phase 2 data)
Items: D4 planner (proposals only) · D5 weekly budget portfolio · D7 recipe experiments · B11 spend reports · D20 metrics · C15 second executor · C2 derived confidence · C3 taxonomy review.
Gate: a calibration proposal is generated from real ledger data, reviewed by the owner, and adopted or rejected; nothing changes automatically.

### Phase 7: edition, review routing and hygiene (M)
Items: C21 pre-publish report and page archive · C22 corrections log · B8 correction path · C20 two-person rule · A5 route review by flags · D16 audit bulk approvals · D17 review by cluster · A8 retire the legacy `pipeline` route · B5 workspace overlay · B6 retention index · B9 Autos source check · C25 `assembly doctor` · B4 replayable commands.
Gate: a full edition built with the pre-publish report clean.

### Risks and mitigations
- **Corrupting the store:** rehearsal on copies, validate gates, tested rollback, `VACUUM INTO` snapshots.
- **Review cannot keep up with scanning:** backpressure (B1) lands in Phase 2, before volume grows.
- **SQLite files synced by Syncthing:** policy in D14; checkpoints only.
- **Single writer (Example Host A) offline:** document recovery steps in Phase 1; a restore drill covers it.
- **Scope creep:** the two-phase cap and the gates.

### Owner decisions needed, in order
1. A1: store home (recommended: external MAKE-owned data root with `service-data` as mirror).
2. C4: do claim values populate event fields?
3. Commit and install timing for Layer 1.
4. Review of JN-0002 to JN-0005 before they are promoted.
5. Later: bulk-approval rules (A5), weekly budget totals (D5), whether to adopt the two-person rule (C20).

## Change log

- 2026-11-11 example-host-a: plan created from the Review & Join session; batches A and B recorded.
- 2026-11-11 example-host-a: execution plan (section 11) added.
- 2026-11-11 example-host-a: `store promote` built, installed (`62294bd`) and rehearsed on clones (plan 29 s13). A2, A7, A10, C7 done. The real store is unchanged and still a seeded copy; cutover is the owner's (X-15).
- 2026-11-11 example-host-a: Promote designed (plan 29); A2 reframed: proposals keep draft IDs, promote remaps them. Six owner decisions open (DEC-20 to DEC-25).
- 2026-11-11 example-host-a: Phase 1 started. Owner chose the MAKE-owned data root (A1); `assembly store` built and installed (`50834e7`); store seeded and verified. See tracker X-15 to X-17.
- 2026-11-11 example-host-a: M1 (plan 28) built and installed as `4b5e508`: backpressure (warn mode), typed failures, reason codes and decision basis, on-demand receive-time checks, terminal-safe output. Items B1, B7, D6, D18, C17 are `underway` in the tracker, not done. Existing Join-core tests unchanged versus base.
- 2026-11-11 example-host-a: Phase 0 carried out. Layer 1 finished, rebased onto the installed base `803df8f`, committed (`45e6c64`, `82fdba5`), installed through Autos; A9 dropped (claim was wrong); DG-0003 and DG-0007 approved; 30-event entity worksheet written.
- 2026-11-11 example-host-a: owner approved batches A to D as direction; sections 8 to 10 added; people and relationships claim corrected; claims behaviour checked.
