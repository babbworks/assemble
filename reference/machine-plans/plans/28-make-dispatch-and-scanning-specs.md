> **Imported reference — working-file-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# 28: MAKE dispatch and scanning specs

Status: draft v1 written 2026-11-11 (example-host-a), owner review pending. Nothing in this plan is built. Companion to plan 27 (backlog, phases, store); item IDs such as D1 or C10 refer to plan 27, and status of every item lives in the tracker `plans/27-tracker/` (see its README).

This plan specifies the Dispatch and scanning half of the MAKE scale-up: how open gaps become routine follow-up work, how Dispatches are composed from templates, how the system learns what each question costs and yields, and how budgets are set from evidence. The goal is that scanning volume can grow a lot while each unit of review effort and spend gets more useful, not less. Numbers in this document are proposed defaults to be tuned from real ledger data; they are not measured facts.

**Next owner decisions:** section 8.

## 1. What exists today

Seen in code, docs or runs during the 2026-11-10/11 session:

- A Dispatch is frozen from a Preparation Bundle (selected questions Q-####, framing) plus an execution recipe, a time plan (reporting and retrieval dates, cutoff, timezone) and budgets (global and per task: minutes, pages, queries). It is assigned to an executor, passes a Mach before-run gate, runs under the `regional-harness/v1` ledger (reserve before web or tool work; record outcomes, usage, checkpoints, claim checks, bounded repairs), and returns a sealed arrival that becomes a digest.
- Digests report counts such as `articles`, `claims`, `events`, `new_entities`, `people`, `relationships`, and (enrichment runs) `unresolved_links`, `assigned_access_failures`, `publication_unknown`, `links_with_conflicts`, `confirmed_complete_originals`, `page_attempts`, `queries`. Usage is labelled measured, reported or estimated; provider usage is externally reported, not metered. Every digest states it has no recall denominator.
- `regional-news` has `inquiry`, `treatment`, `time`, `cycle` (revisits, evaluate, learn), `campaign` (bounded rounds with carried research memory), `assess`, `packet`, `scan`, `runs`, `schedule`. `assembly preparation` has `propose-question`, `review-question`, `compose`, `finalize`. Question, bundle and Dispatch reviews are separate decisions.
- Review decisions are per record (A/E/R/D/F/H/X/N), append-only. Events carry `stage`, `flags`, `publish_status`, and `event_stage_history.csv` exists.
- Not read in detail: the code behind `cycle` and `campaign`, the harness internals, Mach routing. Specs below that build on them say "confirm in code".

## 2. Principles

1. **Honest measurement.** Keep measured, reported and estimated apart end to end. Never show a reported figure as measured.
2. **Propose, never auto-adopt.** The system proposes budgets, recipe changes and priorities. A person adopts them. No learning step changes a factual decision, an entity identity or a publication state.
3. **Reuse before spending.** Check the evidence cache before reserving page budget.
4. **Every gap has an origin and a closure test.** A gap closes only with evidence, or is parked with a reason. Nothing disappears.
5. **Clean signal.** Learning uses individual and rule-based decisions, not bulk approvals (needs the `basis` field, B7). A bulk "A" says nothing about quality.
6. **Deterministic first.** Use a plain fetch, diff or lookup when it can answer; call the model to interpret.
7. **One writer, previews everywhere.** Single native writer (Example Host A). Every command previews until `--apply`; every command supports `--json`.

## 3. Data stores

Each asset gets its own SQLite file (owner decision 2026-11-11), under the MAKE-owned external data root chosen in A1 (decided 2026-11-11): `~/na/local-data/make-data/`, with the intel store at `intel/` (seeded) and the four databases below to sit beside it. Rules from D14: one writer, WAL, versioned migrations in code, foreign keys on, integrity check on open, exports derived, never sync a live file (use `VACUUM INTO` snapshots), cross-database references by stable ID only.

| Database | Holds | Spec |
|---|---|---|
| `gaps.sqlite` | gap register, sweep plans | S1, S2 |
| `ledger.sqlite` | question runs, yields, budget proposals, experiments | S4, S5, S6 |
| `evidence.sqlite` | fetch records, blocked-domain registry, rate state | S7 |
| `coverage.sqlite` | source universe, monitors, watch-lists, lifecycle links | S8, S9 |

Templates (S3) and recipes (S6) stay as hash-bound records and files, because Dispatches already bind recipes by hash.

## 4. Specs

### S1. Gap register (D1, C14, C13, C5)

**Purpose.** Turn everything a digest or review leaves unresolved into one queue of work with a priority, a cost estimate and a closure test.

**Gap types and where each comes from.**

| Type | Source | Closes when |
|---|---|---|
| `unresolved_link` | digest `unresolved_links`, per-link status in the arrival | the link is retrieved and summarised, or parked after typed failures |
| `failed_fetch` | `assigned_access_failures`, typed by S7 | retrieved, or rerouted (alternate source), or parked |
| `unknown_date` | `publication_unknown` | a dated source or page metadata is recorded with evidence |
| `missing_original` | references without a confirmed complete original | a complete original is retained, or the source is marked summary-only |
| `conflict` | `links_with_conflicts`, flag `conflict` | a deciding source is recorded, or the conflict is accepted as stated |
| `unassigned_entity` | `join-service records unassigned` | an entity is assigned (E#### or new) |
| `followup` | review decisions F and X, with reason code (D6) | the follow-up question is answered or dropped by a person |
| `stale_event` | lifecycle schedule (S9) | a newer report links to the event, or the revisit finds nothing |
| `coverage_due` | coverage ledger (S8) | the source is checked within its cadence |

**Table `gaps`.** `gap_id` (local sequence, allocated only by this database), `type`, `status` (`open`, `queued`, `in_sweep`, `closed`, `parked`), `origin_digest`, `origin_dispatch`, `origin_ref` (link hash, event candidate, entity), `region_id`, `sector`, `subject` (URL, event or entity), `detail_json`, `priority` (0 to 100), `est_cost_json` (minutes, pages, queries, `basis`), `first_seen`, `last_seen`, `attempts`, `last_attempt_dispatch`, `closed_at`, `closed_by` (Dispatch or `manual`), `closure_kind` (`resolved`, `unresolvable`, `wontfix`, `superseded`), `closure_evidence` (digest, record or artifact reference), `dedupe_key`.

**Dedupe.** `dedupe_key = type + canonical subject` (use the existing canonical-URL function for links). A repeat sighting raises `last_seen` and never creates a second row.

**Priority (proposed default, tuned by S4).** `value` (type weight × stage weight × region priority) `+ age` (log of days open, capped) `− cost` (estimated pages) `− attempts` (a gap that failed three typed attempts is parked, not retried forever).

**Commands.** `assembly gaps ingest DG-…` (read-only extraction preview, then `--apply`), `gaps list [--type --region --status --json]`, `gaps show G-…`, `gaps close G-… --kind … --evidence …`, `gaps park G-… --reason …`, `gaps plan --budget …` (sweep selection preview, S2).

**Done when.**
- Ingesting DG-0014 gives every one of its 48 links exactly one gap or a documented closure, with the 21 access failures and 17 unknown dates deduped onto links.
- Re-ingesting changes nothing.
- A gap cannot be closed without evidence or a parking reason.

**Depends on.** D14 store rules, S7 typed failures, plan 27 Phase 1 store. **Confirm in code.** Which arrival file lists per-link status.

### S2. Sweep Dispatches and their two modes (D2, C14)

**Purpose.** Run routine Dispatches that combine open gaps from many digests, and let you attach extra inquiry to them.

**Composition.** `gaps plan --budget B` selects open gaps by priority until the budget is full, then groups them by source domain so one fetch serves several gaps. It writes follow-up questions as proposed questions through the existing `propose-question` path (so the question bank and its review stay the single record of what is being asked), then a Preparation Bundle for human composition review. Freezing, assignment and the Mach gate are unchanged.

**Mode A, rider.** A sweep carries extra questions you supply (`--rider Q-… [Q-…]`). Riders share the sweep's evidence cache and fetches. Each rider gets its own budget slice (default 20% of the sweep, reserved up front) so gap work is not starved, and its own outcome row (S4).

**Mode B, fork.** `assembly dispatch fork DP-… [--add-questions Q-…] [--drop-questions Q-…]` creates a new Preparation Bundle from a prior Dispatch's question set, recipe and time-plan policy, with `derived_from` lineage and a stored question-set diff. It is a new attempt with a new Dispatch ID; the original is untouched. Use it to repeat a successful focus with your custom inquiries added.

**Rules.** A sweep records which gaps it targeted (`in_sweep`). On return, closure is proposed per gap from the outcomes (S4) and confirmed by the normal review, never inferred silently. Gaps not attempted return to `open`.

**Done when.** One sweep goes end to end from the register: gaps selected, questions proposed and reviewed, Dispatch run, results received, gaps closed or parked with lineage to the originating digests.

**Depends on.** S1, S4, S7. **Confirm in code.** How `cycle revisits` already builds revisit sets, to reuse rather than duplicate it.

### S3. Dispatch templates (D9, C12)

**Purpose.** Stop hand-authoring each Dispatch. A template is a versioned definition from which a Preparation Bundle is generated for a given week and region.

**Fields.** `key`, `version`, `purpose` (family below), `question_selection` (either a fixed list of Q-IDs, or a rule over the question bank: region, lens, work type, status, "due by cadence"), `recipe` (path and hash), `time_plan_policy` (reporting window rule such as "since last run, with overlap of N days", cutoff, timezone), `budget_policy` (starting budgets, floors, ceilings, and whether S5 may propose changes), `expected_outputs`, `success_measure`, `review_policy` (which records need a person, per A5).

**Families (proposed defaults, tuned by S5).**

| Family | Purpose | Success measure |
|---|---|---|
| `discovery` | new events and unfamiliar firms in a region | accepted new events per cost |
| `verification` | independent second look at high-stakes items | disagreements found, items confirmed |
| `enrichment` | resolve known links and sources (like DG-0014) | links resolved, originals retained |
| `sweep` | work the gap register (S2) | gaps closed per cost |
| `date_recovery` | find publication dates (C5) | unknown dates resolved |
| `entity_resolution` | match unassigned items (A4, D15) | events assigned |
| `watch` | recheck watched entities and sources (S8) | changes found |
| `people_relationships` | extract people and relationships (C1) | people and relationships accepted |

**Instantiation.** `assembly template instantiate KEY --region R --period …` previews the resulting bundle (questions, recipe, time plan, budgets) and, on `--apply`, creates a Bundle Request and Preparation Bundle for the normal question and composition reviews. A template change is a new version; old Dispatches keep the version they used (it is part of the hash they bind).

**Done when.** A week's WNY discovery Dispatch is generated from a template and matches what is hand-built today in questions, recipe, time plan and budget; differences are listed.

**Depends on.** the question bank; S5 for budget proposals.

### S4. Outcome and performance ledger (D3, D4, C16)

**Purpose.** Make cost and yield measurable per question, so learning has a unit.

**Capture (Phase 2, before any planner exists).**
- `question_runs`: `dispatch`, `task`, `question`, `template` and `recipe` version, `executor`, `status` (`answered`, `partial`, `unsearched`, `failed`, `blocked`), `minutes`, `pages`, `queries`, `tokens` (if known), `accounting_basis` (`measured`, `reported`, `estimated`).
- `yields`: per question run, candidate counts (events, entities, claims, sources, people, relationships), cache reuse, and later (joined from review decisions) accepted counts and rejection reason codes (D6), excluding decisions whose `basis` is bulk.
- `page_events`: per page in order (from the harness journal), whether it produced anything new. This gives the yield curve.

**Sources.** The harness journal and sealed arrival (outcomes, usage, checkpoints), the digest counts, and review decisions. Backfill from the 14 existing digests gives counts only; label backfilled rows `reconstructed` and do not use them to calibrate.

**Metrics.** `cost_per_candidate`, `cost_per_accepted_event`, `acceptance_rate` (non-bulk decisions only), `failure_rate` by domain and failure type, `cache_hit_rate`, `marginal_yield_at_page_k`.

**Done when.** A new Dispatch writes ledger rows without manual steps, and a report shows cost and yield per question for that run with each figure carrying its accounting basis.

**Depends on.** D13 change feed, D6, B7. **Confirm in code.** Exact journal and arrival layout for per-page events.

### S5. Budget calibration and weekly portfolio (D4, D5, B11, D20, C16)

**Purpose.** Set budgets from evidence, and spread a weekly total sensibly.

**Calibrator (proposals only).** For each question class and template, with at least 5 comparable ledger runs: propose `pages = P80(used pages) × 1.10`, likewise for queries and minutes, never above the template ceiling and never below its floor. With fewer runs, keep the template default and say so. Add an early-stop proposal where the yield curve is flat: stop after N consecutive pages with nothing new (N chosen from the curve, default 6). Each proposal is a `budget_proposal` row with its evidence runs, the expected saving, and the risk (for example "would have cut off 2 of 11 accepted events in the sample"). A person adopts, edits or rejects it; adoption creates a new template version.

**Guardrails.** A budget changes by at most 25% per adoption cycle. A cooling-off of one cycle after any change. No proposal from reconstructed or bulk-only data.

**Weekly portfolio.** Input: a weekly total per resource (owner decision). Buckets: regional discovery per region, verification, sweeps, watch and monitors, and a reserve (default 10% to 15%). Allocation: weights by priority and recent marginal yield, with a floor per bucket and an exploration share (default 10% to 20%) for under-covered sources and new templates. Output: planned versus actual per bucket, remaining budget, and a warning at 80% of any bucket. The Dispatch-level hard stop stays with the harness reservation; the portfolio only warns and refuses to freeze new Dispatches when a bucket is spent (owner can override with a recorded reason).

**Reports.** `assembly spend report [--week] [--region]` (B11, D20) showing cost, yield, cost per accepted event and cost per closed gap, each with its accounting basis.

**Done when.** One calibration proposal is generated from real ledger data, reviewed by the owner, and either adopted as a template version or rejected, with the reason recorded.

**Depends on.** S3, S4. Needs several weeks of Phase 2 data.

### S6. Recursive learning loop and experiments (D4, D6, D7, C2)

**Loop.** observe (ledger) → evaluate (metrics against each template's success measure) → propose (budgets, recipe version, source priors, cadence, executor routing) → review (person) → adopt (new version) → measure (next cycle). `cycle evaluate` and `cycle learn` are the natural entry points (confirm in code); this spec says what feeds them and what they may change.

**May learn:** budgets, recipe versions, domain reliability priors, revisit cadence per question class, executor routing by task type.
**May not learn:** factual acceptance, entity identity merges or splits, `publish_status`, anything that publishes.

**Signals.** Individual and rule-based decisions, reason codes on R, D and F (duplicate, out of region, not new, unsupported, wrong entity, stale), corrections after publication, time-to-review. Exclude decisions with `basis = bulk`. Record sample sizes with every statistic; below the minimum sample (default 5 runs or 20 decisions) say "insufficient data".

**Recipe versions and experiments.** A recipe has an ID, a version and a hash, and a changelog. An experiment runs two versions on matched question sets in the same period and executor class, records both in the ledger, and compares cost per accepted event with a stated minimum difference before any winner is proposed. A winner becomes a new default only by owner adoption.

**Derived confidence (C2).** Compute from evidence and show it alongside the stored value first: primary versus company-reported source, number of independent corroborating sources, date certainty, stage. Replace the constant `medium` only after you have compared the two on a sample.

**Done when.** A reason code is on every new R, D and F decision, and one two-version experiment has run and been reported, without any automatic change.

### S7. Evidence cache, typed failures, politeness (B2, D18, D19)

**Evidence cache.** Keyed by canonical URL. Row: `url`, `canonical_url`, `fetched_at`, `status`, `failure_type`, `content_sha256`, `etag`, `last_modified`, `artifact_path` (content-addressed; the same bytes are stored once; links to the run's retained artifact), `source_class`, `ttl`. Before reserving a page, the harness asks the cache; a fresh hit costs 0 pages, is journaled as `cache_reused` with a reference to the original fetch, and still counts in the ledger as reuse. Revalidate with conditional requests when the TTL expires. TTLs by class (proposed defaults): company newsroom 1 day, municipal agenda 1 day, press release archive 7 days, static report 30 days.

**Typed failures.** `paywall`, `http_403`, `http_404_410`, `timeout`, `js_shell`, `robots_disallowed`, `captcha`, `geo_block`, `rate_limited`, `pdf_unparsed`, `content_mismatch` (a homonym such as the wrong Rochester), `redirect_loop`. Each failure is recorded with its type in the journal and rolls up to the digest and to S1 as `failed_fetch` gaps.

| Failure | Default remedy |
|---|---|
| `paywall` | find the issuer's own page or a syndicated copy; else park |
| `js_shell` | retry with a rendering fetch if available; else park |
| `http_403`, `captcha`, `geo_block` | park; do not circumvent |
| `rate_limited` | back off and retry within limits |
| `pdf_unparsed` | retry with the PDF route |
| `content_mismatch` | close as not the target; record the homonym |

**Blocked-domain registry.** Per domain: failure counts by type, last success, policy (`fetch`, `reroute`, `skip`, `manual`). A domain with repeated hard failures (default 3 in 30 days) moves to `reroute` or `skip` automatically, and the change is visible, not silent.

**Politeness (D19).** Per-domain rate limit (default one request per 5 seconds), a daily cap per domain, honor `robots.txt` (never override a disallow), exponential backoff on 429 and 5xx, and a generic client name in requests (do not put the owner's email in any header). Respect site terms; unknown terms default to fetch-lightly.

**Done when.** The same URL requested by two Dispatches is fetched once, the second is a journaled cache reuse, and every failure in a new run carries a type.

**Depends on.** D14, harness change (confirm in code where fetches are reserved).

### S8. Coverage ledger, monitors, watch-lists (C10, C11, D10)

**Coverage ledger.** The known universe of sources per region and sector, so coverage becomes a measured share. Row: `source_id`, `region_id`, `sector`, `source_type` (municipal, regulator, association, company newsroom, media, other), `urls`, `cadence`, `last_checked`, `last_changed`, `last_yield`, `status` (`monitored`, `manual`, `blocked`, `unknown`), `discovered_via`. Metrics: share of the known universe checked within cadence, per region and sector. The ledger never claims the universe is complete; the digests' "no recall denominator" statement becomes "N of M known sources checked", with M growing as discovery finds sources.

**Deterministic monitors.** For sources with feeds or stable pages: fetch RSS, sitemaps or the page itself on its cadence, compare content hashes (using the cache's conditional requests), and when something changed create a `lead` that becomes a gap or a watch hit. The model is called only to interpret the changed content. Monitors are plain scheduled jobs: each one is a scheduled job and must be recorded in `inventory/<host>/76-custom-scheduled-jobs.md` and the master `inventory/schedules/jobs.csv` in the same task.

**Watch-lists.** An entry names an entity, its sources and a cadence, with triggers (new page, new filing, mention). Cadence rises for entities with recent activity and falls for quiet ones, within bounds set by the portfolio (S5).

**Done when.** Twenty known company newsroom pages are monitored deterministically for a month, each change either becomes a lead or is logged as noise, and the coverage report shows "checked within cadence" per region.

**Depends on.** S7, A4/D15 for entity links.

### S9. Event lifecycle linking and revisits (D11)

**Purpose.** Treat an announced project as one thing that moves through stages, not as new events each time.

**Link candidates.** A new event candidate is compared with existing events: same entity (or an alias), same event-type family, overlapping location, similar project descriptors, time order. The result is a ranked list with the score components shown. A person confirms a link; a confirmed link writes a row to the stage history (`event_stage_history.csv` shape) instead of creating a duplicate event. Matching never links across different entities on its own.

**Revisit schedule by stage (proposed defaults, tuned by S4).** `announced` or `intent`: check at 30, 60 and 90 days; `application` or `approved_plan`: 60 days; `award` or `under_way`: 90 days; `completed`: no revisit; `reported_only`: none. Each due revisit becomes a `stale_event` gap (S1) with the event as subject.

**Done when.** A report that updates an existing project shows up as a proposed stage update on that event, not a new event, and a due revisit appears in the gap register.

**Depends on.** the Phase 1 store, A7 duplicate detection, S1.

### S10. Backpressure (B1)

**Purpose.** Stop scanning from outrunning review.

**Policy (proposed defaults).** Per region: at most 3 digests in review, at most 150 undecided records, and the oldest unreviewed digest no older than 7 days. When any cap is passed, freezing a new Dispatch for that region warns, or refuses if the owner has set it to enforce. An override needs a recorded reason. The check reads the same state as `assembly stage queue --json`, so it adds no new source of truth.

**Reporting.** The queue shows the cap and current value per region, and days in stage (B12).

**Done when.** With caps lowered in a test region, finalizing a Dispatch is refused with the reason, and the override is recorded.

### S11. Small recipe options

- **People and relationships (C1).** A recipe flag that adds person and relationship extraction tasks and fields. First find why the 14 reviewed digests returned none (recipe, template or question set), then decide the default per template.
- **Date recovery (C5).** A `date_recovery` template that reads page metadata and the issuer's pages for unknown publication dates; closes `unknown_date` gaps.
- **Retry-only-failures (C13).** A sweep restricted to `failed_fetch` and `unresolved_link` gaps with typed remedies (S7) applied.
- **Second-executor verification (C15).** For events above a stated materiality (for example awards, or items marked high-stakes by a template), a verification Dispatch to a different executor with only the claim and its sources; disagreement raises a flag, never a silent change.
- **Question bank hygiene (D8).** Near-duplicate detection, retirement and merge with history kept, and a revisit cadence per question class used by S3's "due by cadence" rule.

## 5. Interfaces

Everything above ships as `assembly` commands with `--json` and as resources of the versioned state API (D12): `gaps`, `sweeps`, `templates`, `ledger`, `proposals`, `evidence`, `coverage`, `watch`. Changes to any of them emit change-feed events (D13) that the ledger and Operator consume. No new service starts without being recorded in the machine inventory.

## 6. Build order

| Step | Content | Acceptance |
|---|---|---|
| M1 | S10 backpressure; S7 typed failures only; D6 reason codes and B7 basis | caps enforce; failures typed; decisions carry reason and basis |
| M2 | S4 capture (ledger writes, no planner) | new runs write ledger rows with accounting basis |
| M3 | S1 gap register and ingestion | DG-0014 acceptance test in S1 |
| M4 | S3 templates (discovery and sweep first) | WNY week matches hand-built Dispatch |
| M5 | S2 sweep (rider, then fork) | end-to-end sweep closes gaps with lineage |
| M6 | S7 evidence cache and politeness | same URL fetched once across two Dispatches |
| M7 | S8 coverage ledger, then monitors, then watch-lists | monthly monitor trial |
| M8 | S9 lifecycle linking | stage update appears as proposal |
| M9 | S5 calibrator and portfolio | one reviewed proposal |
| M10 | S6 experiments and derived confidence | one reported experiment |

M1 and M2 start early because history cannot be recreated later.

**M9 first slice (2026-11-11 example-host-a):** `assembly ledger propose` (S5 calibrator, proposals only) built and installed (`84e4fb1`). Rule as specified (at least 5 runs, P80 x 1.10, at most 25% change, no reduction where the cap was binding in 30% or more of runs). Not built: the weekly portfolio, the adoption workflow that turns a proposal into a template version, early-stop proposals (the journal records actions, not pages), derived confidence. The owner has not seen the proposal table yet (X-26, DEC-28).

**M3 status (2026-11-11 example-host-a):** gap register built and installed (`bd4f0fc`; `docs/gaps.md`) and created from all 14 digests: 104 gaps. Departures from the spec as written: four types so far (unknown_date, failed_fetch, unassigned_entity, followup); closure candidates are noted but never closed automatically; costs are labelled estimates. Not done: missing_original, stale_event and coverage_due types, sweep Dispatches (M5), follow-up question generation (C14).

**M2 status (2026-11-11 example-host-a):** capture built and installed (`6b39dd4`), docs in `docs/ledger.md`, real ledger created from the original journals of all 14 digests (no reconstruction needed). Departure from the spec as written: outcomes are kept per task and inquiry with a mapping to question IDs, and cost is exact per task and not split across questions (an allocation would not be a measurement). Not done: page-level events for the yield curve (the journal records actions, not pages), the join to review outcomes (X-23), and typed failures (X-24).

**M1 status (2026-11-11 example-host-a):** built, installed (`4b5e508`) and partly verified; see tracker items B1, B7, D6, D18, C17 (all `underway`) and X-11 to X-14. Departures from the spec as written: failure types are derived from the executors' free-text reasons (the harness does not record them), with two added types (`tool_error`, `not_attempted`); the receive-time checks run on demand, not automatically at receive; backpressure ships in `warn` mode; the Dispatch path checks digests-in-review and age only. Acceptance not yet met: "caps enforce" needs X-11 (end-to-end with a review session); "decisions carry reason and basis" holds for record decisions only (X-12). Everything touching the live store waits for plan 27 Phase 1.

## 7. Risks

- **Bad signal.** Bulk approvals would teach the system the wrong lessons; hence `basis` first.
- **Over-fitting budgets to a few runs.** Minimum samples, caps on change per cycle, human adoption.
- **Politeness and terms.** Rate limits, robots, no circumvention of blocks.
- **Cache staleness.** TTLs and conditional requests; cache hits are labelled so reviewers know the age.
- **Registry growth.** The gap register must be pruned by parking and expiry, or it becomes a second backlog nobody reads.
- **SQLite and sync.** Live files are never synced; replicate by snapshots.
- **Scope.** These specs are large; the build order and the two-phase cap in plan 27 apply.

## 8. Owner decisions needed

1. Approve or adjust the principles in section 2, especially "no auto-adoption" and "no bulk decisions in learning".
2. Weekly budget totals and the reserve and exploration shares (S5).
3. Backpressure caps and whether to warn or enforce (S10).
4. Whether the first template families are `discovery` and `sweep` (S3).
5. Which source classes and TTLs matter most for the evidence cache (S7).
6. Where the external data root is (plan 27, A1), which the four databases depend on.

## Change log

- 2026-11-11 example-host-a: v1 written from the plan 27 batches C and D and the session's findings.
