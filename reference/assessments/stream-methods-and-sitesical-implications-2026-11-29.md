> **Imported reference — working-file-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../docs/IMPORT-POLICY.md).

# Stream methods and implications for Assemble and Sitesical

Prepared 2026-11-29 for owner review. The owner intends Assemble to use Stream as a core logging method, with Sitesical consuming Assemble projections and possibly recording its own operations later. Alpha is unfinished. This is a comparison of existing evidence and design consequences, not a selection or integration authorization.

## Repository and worktree inventory

The inspected repository roots were `/example/home/make`, `/example/home/main-disk-work`, `/example/home/github.old-fast`, `/example/workspace/github` and `/example/workspace/work`, supplemented by Stream's own worktree list. Git config inspection found one independent `babbworks/stream` clone in those roots. Stream and Sitesical remote references were fetched successfully; working files were not changed.

| Location | Role and state |
|---|---|
| `/example/home/make/stream` | Primary clone; origin `https://github.com/babbworks/stream`; clean `main` at `5d18970655d14a4bf67394345e377c7a763c73f0`, level with fetched `origin/main` |
| `/example/workspace/work/stream--na-0-lab-tooling` | Linked worktree, clean `feat/labs-record` at `32d5e3a`; ten commits ahead of main, no main-only commits at inspection; contains newer lab tooling |
| `/example/workspace/work/stream--na-1-mark-boundary-seed` | Linked worktree, clean `research/mark-boundary-seed` at `1dc1563`; its commit is already an ancestor of main, 29 commits behind |
| `/tmp/stream-foundation-publication` | Linked worktree, clean `docs/foundational-design-synthesis` at `940df9d`; ancestor of main, 24 commits behind; tracking branch marked gone. Existing historical location, not a recommended evidence home |
| `babbworks/babb-home` and its worktrees | Rendered copies and website tooling. Stream AGENTS.md says to edit the Stream source, never the website copies |
| `/example/home/make/stream-docs`, `stream-images`, `/example/home/inbox/stream` | Supporting documents, lab exports and media; not independent Stream clones |
| Workwarrior `services/stream` and `babbworks/ww-standard` | Earlier telemetry implementation and standards lineage; not alternate clones of `babbworks/stream` |

The `~/work` spellings point into `/example/workspace/work`; they are not extra clones. `/fast` was mounted read-only during inspection. No remount or worktree change was attempted.

There is an old local `origin/HEAD` symbolic reference to `claude/stream-logging-handover-5juejo`. It should not be mistaken for evidence that this is the current recommended design branch. The primary checked-out branch and refreshed `origin/main` are both `5d18970`; the server's default-branch setting was not independently queried. The older handover branch and compact-header commit are additional history within the same repository.

## Status and authority

design/README.md (`source reference: /example/home/make/stream/design/README.md`) is explicit: no standard version has been released; the intended landmark is Version Alpha after review of candidate designs. Existing `v1` labels mostly describe the Rust implementation and predate this release policy. They are not evidence of a released Alpha.

Only the owner changes versions and design states. Earlier and rejected designs remain visible. An experiment or build is not a standard version. `design/stream.json` still says current `v1`, while the newer README explains that its labels and schema await migration. Consumers must not resolve that conflict by automatically treating the JSON label as an approved release.

## The candidate families

These are related layers, not six mutually exclusive complete products. Semantic taxonomy, reader machinery, encoding and application language have separate choices.

| Family | How meaning is organized | Standing |
|---|---|---|
| Legacy Workwarrior Stream and Journal v0.1 | Five fields: time, OP, action, object, context. OP families such as tasks, punches, transitions and signals; named lenses interpret them | Historical starting point. The journal trial added stronger append/retry/accounting rules; later verb+phase design superseded OP.action as the shared type |
| Rust implementation commonly labelled v1 | Four fields: time, optional profile plus verb plus phase, object, canonical JSON. 64 verbs in eight blocks, four phases | Implemented reference and conformance fixtures; not a released Alpha or the unfolding interpreter |
| Relational / 128-position model | IN, IS, MAY, TO plus context, direction, modality and phase; typed facts with subject/object/kind/measure | Design inquiry and corpus model, not current Rust semantics |
| Unfolding seed / guarded occurrence model | Definitions are recorded, checked and activated; later events use effective definitions. Atomic operations consume exact live occurrences and produce fresh ones | Candidate direction; Reader A versus Reader B remains unresolved |
| Compact header variants | Alternative encodings of semantic coordinates, roles, absence, time and flags | v0.1 is an adopted working draft, not frozen. Caps and G1 parser variants are unchosen v0.2 explorations |
| Loom | A proposed language for screens, forms, rules and automations compiled to packs | Application-language proposal, not built. Existing pack/run formats do not imply Loom execution |

Sources: origin (`source reference: /example/home/make/stream/docs/creation/analysis/01-origin.md`), journal trial (`source reference: /example/home/make/stream/docs/creation/analysis/02-journal-draft-and-trial.md`), current vision (`source reference: /example/home/make/stream/docs/overview/current-design-vision.md`), Loom README (`source reference: /example/home/make/stream/docs/loom/README.md`).

## How the implemented log is built

1. The log begins with a preamble naming the SHA-256 identity of its kernel descriptor. Normal initialization writes a genesis OPEN naming log identity, roots, clock and timezone.
2. Declarations and adopted packs establish units, objects, profiles, accounts and views. Pack identity is a content hash; adoption is a BIND entry. The Register is reconstructed from history.
3. Writers submit canonical entries. The API sets the recorder from the supplied submitter; actor and recorder remain distinct. Authority is checked against roots and grants. The CLI's `--as` label is not an independent remote identity provider.
4. Positions are segment:sequence addresses. Retry identity is recorder plus producer sequence, so retries do not erase two separate real occurrences with equal content. Recorded refusals preserve a distinction between rejection and missing capture; not every malformed or unaffiliated submission necessarily receives a journaled refusal.
5. Seals bind segment bytes and previous chain values. Replay reconstructs state under definitions effective at each position. A trusted external witness is still needed against wholesale history replacement.
6. Views fold the log into state. Corrections append and reference earlier evidence; they do not erase history. External actions must not execute again merely because the log is replayed.

Readable example from the repository:

```text
1752300000 R:ACT( task-42 {"actor":"agent:claude-07","ps":1,"run":"k42"}
```

The type has 6 verb bits and 2 phase bits. Canonical JSON uses ordered keys and integer JSON numbers; resource quantities use exact decimal strings, optionally prefixed `~` for estimates.

Important source limitation: `Log::open_store` parses and folds entries and checks that the entry list is nonempty; it does not thereby enforce genesis-first/only. Its apply path replaces roots on a genesis entry. Existing process notes report experiments exposing this gap. This review inspected those code paths but did not rerun the probes. The normal init path, replay validation and root authentication must not be conflated.

Sources: entry grammar (`source reference: /example/home/make/stream/design/stream/entry-grammar.md`), authority (`source reference: /example/home/make/stream/design/stream/authority-and-packs.md`), integrity (`source reference: /example/home/make/stream/design/stream/integrity-and-replay.md`), log source (`source reference: /example/home/make/stream/crates/stream-log/src/lib.rs`), seed-boundary process record (`source reference: /example/home/make/stream/docs/creation/process/2026-11-26-seed-boundary.md`).

## The implemented taxonomy

The eight verb blocks are System, Identity, Structural, Exchange, Work, Observe, Schedule and Learning. Each contains eight verbs. Examples include GRANT/REVOKE, CREATE/BIND, AMEND/DISPUTE, SEND/ACK, START/FINISH, MEASURE/ESTIMATE, ATTEND and QUERY/ACT.

Four phases are instant, begin `(`, end `)`, and sample `*`. An ATTEND end says presence ended; it does not claim that a task is FINISH. Profile letters add local pairing, required fields and other domain rules. These Stream profiles are distinct from Sitesical's presentation profiles.

The Books derive balances and resource allocation. Explicit postings balance independently per book and unit. End-phase `use` with a `pool` can imply a transfer from the pool to the activity. Unit conversion differs from pricing. Measured, estimated and settled values have different evidence. Parent/child spans expose remainder and over-attribution rather than inventing measurements for missing detail.

For Sitesical this supports useful cost and activity views, but energy, tokens, currency and elapsed time must not be silently summed into a single number. An interval ending, a successful attempt, accepted output and satisfied commitment remain distinct.

Sources: verbs and phases (`source reference: /example/home/make/stream/design/stream/verbs-and-phases.md`), Books (`source reference: /example/home/make/stream/design/stream/the-books.md`).

## Relational taxonomy and unfolding machinery

| Family | Question it answers | Potential Assemble use, subject to owner contracts |
|---|---|---|
| IN | Where does it belong, within which scope or interval? | Company/project membership and contextual containment |
| IS | What is claimed, observed or defined about it? | Typed claims, status evidence and revisions |
| MAY | Who is authorized to do which operation within which scope? | Native action capabilities and grants |
| TO | What directed effect occurred, under which quantity laws? | Resource movement and typed state transitions |

These families overlap conceptually and are not a ready-made replacement for MAKE stages. A JOIN relation in a generic log is not automatically MAKE Join acceptance; a generic COMMIT is not publication approval.

The full 128-position coordinate uses frame/world, sign/substance, actual/possible, self/other, four relations and direction. Phase sits alongside it. The model's table contains 51 placed ZAKO verbs, 35 proposed names and 42 open cells. The model reports a 75-entry corpus exercise, including 74 byte round trips with the remaining case intentionally noncanonical. Those are reported model results, not tests rerun here or proof of universal semantic coverage.

A later proposal stores six bits—relation 2, direction 1, modality 1, phase 2—and derives other context. Recovery of that context is not established. It is different from both the Rust verb byte and the compact draft's explicit seven-bit position.

The unfolding language proposes eight forms: relation, rule, action, activate, invoke, fresh, emit and retire. They are language machinery, not the eight bootstrap verbs or eight verb blocks. Proposal, check, authorized activation, applicability and external execution are separate stages. Activation affects later positions, never authorizes earlier acts retroactively.

Reader A uses finite positive relational closure; Reader B uses more restricted acyclic definitions and bounded forest traversal. A remains the reference in the candidate notes until B is shown sufficient. This matters to Assemble because company membership, shared questions, dependencies and delegated authority need not form a single-parent tree. Sitesical may display a tree without requiring the underlying domain graph to be one.

Sources: relations and matrix (`source reference: /example/home/make/stream/design/stream/relations-and-matrix.md`), seed language (`source reference: /example/home/make/stream/docs/creation/review/15-candidate-seed-language-and-activation.md`), reader comparison (`source reference: /example/home/make/stream/docs/creation/review/18-seed-reduction-against-the-transcript.md`).

## Encoding alternatives and typed absence

The adopted working compact draft uses five characters for 30 bits, optionally five more for a total of 60. It carries a seven-bit position, phase, modality, direction, role presence, estimate/change flags and a time delta. The extension adds per-role absence kinds, a dictionary index and check bits.

Its absence vocabulary is present, not-yet, unknown, withheld, not-applicable, refused and ambiguous, with one reserved value. An estimate is a present qualified value, not absence. A missing account leg cannot be treated as zero; withheld identity is not a request to infer it.

Two v0.2 alternatives compete:

- Caps uses a paired alphabet so case carries named flags, retaining fixed width but changing alphabet/layout.
- G1 uses a parser-driven `#` header and variable-length decimal/base-36/factored deltas, improving readable large deltas but losing fixed width.

Neither v0.2 option has been selected. v0.1 still needs independent decoder agreement, valid/invalid vectors, real-log filtering, version signalling and settled time-overflow behavior. Header filtering is a query optimization, not authorization. These encoding decisions should remain behind the Assemble adapter, not become Sitesical page contracts.

Sources: compact draft (`source reference: /example/home/make/stream/docs/compact-header/bitpack-header-draft-v0.1.md`), v0.2 comparison (`source reference: /example/home/make/stream/docs/labs/v0.2-exploration.md`).

## Work and design records are a separate taxonomy

Stream now documents a stronger process for managing the standard itself:

- `design/` holds elements, sources, relationships, evidence basis and earlier designs.
- Open means under study. Proposed means a change to an existing element, either contained or dependent. New identifies a new element. Change kind is separate from progress and acceptance.
- Proposed links include follows, uses, about, revises, affects, produces and illustrates, with source/analysis/owner basis. Approval of this scheme does not approve every existing link.
- Labs preserve a question, exact base, changed files, artifacts, test evidence and later notes. Their statuses are open, accepted, rejected, deferred, withdrawn and superseded. Rejected work remains and records what was learned.
- Releases are versions of the standard, not lab builds. Alpha requires owner review.

On main, the November 29 labs spec and implementation plan are present but the record tooling is not. On `feat/labs-record` at `32d5e3a`, element/authors/tools tables, `record.py`, evidence and publication commands, and four indexed historical labs exist. All four lab rows are open. The broader links/figures/sources/attribution register and issue linkage remain incomplete according to that branch's README. Tests exist but were not run in this review.

This distinction is useful for Sitesical: it could display both design records and operational histories, but should not use the same status field for a proposed standard element, accepted lab, completed task, running process and released product.

Sources: standing design record (`source reference: /example/home/make/stream/design/README.md`), labs spec (`source reference: /example/home/make/stream/design/specs/2026-11-29-labs-and-releases-design.md`), newer branch README (`source reference: /example/workspace/work/stream--na-0-lab-tooling/design/README.md`).

## Consequences for Assemble and Sitesical

The following are design recommendations inferred from the reviewed sources and the owner's stated direction, not approved contracts.

1. **Put interpretation in Assemble.** Stream supplies a common record/interpretation foundation; Assemble services bind their domain meanings and authority to it. Sitesical consumes authorized projections and sends bounded requests through those services. A shared standard does not require one physical global log or immediate replacement of every native store.
2. **Version meaning and preserve historical interpretation.** Expose source log/address, native record ID/revision, kernel or seed identity, active definition/pack identity, projection version and policy version. A current view and a view as understood at an earlier prefix need explicit semantics, including corrections.
3. **Keep event, claim and action states separate.** Proposed, admitted, active, applicable, requested, dispatched, observed, accepted and settled are different. A denied attempt may be in audit history without changing domain state. A forecast is not an observed result.
4. **Preserve evidence and completeness.** Show supporting records, actor versus recorder, measured versus estimated, supersession, coverage and source freshness. Typed absence complements outage/filtering/retention metadata; the two should not be collapsed. Even an existence marker may disclose restricted activity and needs policy.
5. **Keep domain navigation independent.** IN/IS/MAY/TO and raw verbs can support inspection and filtering. They should not replace MAKE stages, company functions or native record types. A profile can present the same graph differently without changing source semantics.
6. **Do not infer user capabilities from vocabulary alone.** A generic MAY fact or CLI submitter label is not a verified Sitesical session. Assemble must provide authenticated, scoped, revision-bound capabilities and receipts. Stream hashes do not themselves solve login, group policy or publication authority.
7. **Treat replay and live feeds separately.** Source positions and deterministic replay help rebuild projections. Remote transport, cross-log ordering, coverage, snapshots, revocation and measured update latency still require contracts. Current single-writer and full-replay limits are not a proven company-wide deployment design.
8. **Use safe counters and resource views.** Distinguish duration from completion and conserved capacity from elapsed wall time; retain units, boundaries, valuation rules, uncertainty and attribution gaps.
9. **Design privacy around actual generated outputs.** Stream withholding semantics do not fix Sitesical's corpus pipeline. Private fields must be filtered before JSON, search, agent indexes or artifacts are generated or served. Do not assume redacted derivative bytes retain the same hash identity as source records.
10. **Keep optional Sitesical telemetry separate.** Future build/serve/deploy, projection-refresh, authentication and action-routing events could use Stream. Give them an explicit component/log namespace and correlate to native receipts. A page click is not native task acceptance; a build finishing is not successful deployment. Exclude private payloads and secrets, define retention, and prevent projection refresh from recursively logging itself into its own activity feed.

The existing Assemble question-first foundation (`source reference: /example/home/main-disk-work/worktrees/work--na-388-operations-transfer/docs/assemble-stream-question-first-foundation.md`) already explores questions producing candidate declarations, authorized adoption and derived company views. It is a working hypothesis, not an implemented bridge. The Stream study should extend that analysis while preserving ABC/WORK/MAKE ownership boundaries.

## Questions for owner confirmation

1. For the Assemble/Sitesical design study, should the primary reference be **A: the implemented verb/phase model**, **B: the IN/IS/MAY/TO model with the unfolding reader**, or **C: an explicit comparison and migration bridge between them**? Recommendation: C initially, with B as the design hypothesis and A as concrete evidence, if that matches the owner's intent. This chooses study scope, not Alpha adoption.
2. Should compact-header v0.1, Caps and G1 remain transport candidates behind the adapter while we study semantic and authority contracts? Recommendation: yes; do not select an encoding through Sitesical UI design.
3. For managing this work, retain WORK commitments and repo-owned task/decision records, and evaluate Stream's new lab process for experiments once its owning branch is accepted. Does that separation match the intended standardized process? It is not yet established for Sitesical.

Reader A versus B, final type encoding/migration, trust profile, genesis admission and Alpha release remain Stream owner decisions. This study does not change their state.

## Next bounded exercise after confirmation

Map one representative Assemble path—question proposal, review, Dispatch attempt, refusal/retry, result, Join/Bay decision and publication receipt—against the selected Stream methodology. Include one corrected claim, one withheld actor, one missing event interval and one resource measurement. For each step identify native authority, Stream occurrence/definition references, privacy, derived Sitesical state and evidence drill-down. Use synthetic examples and label unrepresentable or ambiguous cases. Do not install Stream or write live company logs as part of that exercise.

## Tracking audit and scope

See the companion [state assessment](sitesical-state-assessment-2026-11-29.md). Searches found plans and questions, but no dedicated Sitesical integration task/register in the inspected WORK locations. GitHub searches returned no results; live Tasktivity contents were not audited. These documents are evidence and discussion inputs, not a substitute task system.

This review changed no Stream/Sitesical/WORK source, pins, design labels, lab statuses, installations or runtime stores. Existing test claims are attributed to their source documents; no product tests were run here.

Inventory maintenance incident: a failed CSV rewrite required recovery of the machine document index from its nightly workbook. All 801 workbook path records were restored, but exact prior CSV metadata is not fully recoverable. See recovery record (`source reference: docs-index-recovery-2026-11-29.md`). Product repositories were unaffected.
