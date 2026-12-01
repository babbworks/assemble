> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# MAKE artifact lifecycle map

**Basis:** read-only audit of the main-disk MAKE source and its docs on
2026-11-21, plus the 150-test scratch suite for MAKE commit
`8b0173c677a0705b4f0d302ce62e3c1f5ac6b1af`. The suite covers synthetic code
contracts; it does not qualify production Bays, publication delivery, live
provider capture or downstream Operator rendering. Operator-site UI work
remains parked.

Every file mentioned below is an artifact in a handoff; only the named native
record/service is authoritative for its status or decision. Common narratives
are readable projections with `make-narrative-artifact/v1` metadata inside
`make-artifact-index/v2`. They never replace evidence files, native decisions,
Bay events, or publication receipts.

**Implementation audit note (2026-11-21):** the current exporter emits
`request-brief`, `preparation-summary`, `dispatch-brief`,
`join-proposal-summary`, `execution-report`, `return-summary`, and
`digest-summary` narratives. The question-bank hygiene narrative is opt-in and
on demand. The regional issue-package builder independently emits
`regional-news.issue-package-brief` with Bay telemetry. All use
`make-narrative-artifact/v1` metadata and appear in the package-level
`make-artifact-index/v2`; `related_artifacts` requires a non-empty `relation`
and defaults omitted source relations to `evidence`. This source review is not
runtime qualification. No tests were run in this audit.

| MAKE element / handoff | Source-of-truth artifacts | Narrative / package representation | Authority and remaining system work |
|---|---|---|---|
| Request intake | `bundle_request` profile/revision and immutable request document hash | Implemented exporter narrative `request-brief` | Narrative preserves submitted text and actor, bound to the exact native request document and revision. It does not select questions or authorize Dispatch. |
| Question bank and refinement | Question profile/revision, linked candidate question profile, question-context `events.jsonl`, bank hygiene report | Optional `question-bank-report` narrative plus full JSON snapshot in `make-artifact-index/v2`; compact context stays separate | Explicit `--include-question-bank-hygiene` refreshes the current report and binds every active question profile hash/revision. It is not run on ordinary exports or on a schedule. Question owner controls wording/review; company/product bank ownership and reusable tuning remain Q-AB-01/03; review batching Q-AB-02 and persistent refresh Q-AB-12 remain open. |
| Preparation | Bundle request/profile, exact selected question snapshots, optional Tasktivity BASICS task/revision/selection hash, support/recipe revisions, preparation review | Implemented exporter narrative `preparation-summary` | Uses the native preparation snapshot for review decision, stale question pins, blockers, readiness and selected BASICS mode/hash. It does not authenticate Tasktivity, run BASICS checks, authorize Dispatch or execution. |
| Frozen Dispatch | `DP` profile/revision, frozen manifest and its SHA, exact preparation and BASICS selection handoff, assignment/executor enrollment, gate history | Implemented exporter narrative `dispatch-brief` | Summarizes hash-bound scope, window, period, budget, selected question IDs, work packages, recipe pin and BASICS selection hashes. Assignment and Mach gate state remain separate and are not inferred from the frozen manifest. |
| Execution | Worker journal, sealed `regional-harness/v1` report, run/event head, usage basis, output references | Implemented exporter narrative `execution-report` | Sealed verifier is the source for report integrity. `final` means this narrative is complete for the run; it does not approve findings. MAKE exporter indexes existing bytes and reports hash/missing-file issues. |
| Return arrival | News Researcher `result.json`, exact files and hashes, copied Dispatch/report, closed event log/manifest, arrival receipt | Implemented exporter narrative `return-summary` | Return receipt records validated arrival; failed return remains auditable but not digest-acceptable. Preserve counts, coverage, missing files and limitations. |
| Digest and review | Native `DG` record/revision, manifest/result hashes, separate review event, reviewer attribution/note | Implemented exporter narrative `digest-summary` | Digest outcome allows the next native workflow only; it is not factual acceptance, Join authorization or publication. The narrative reports the observed native decision. |
| Join proposal/review | `JN` profile/revision, exact proposal bytes/hash, validation report, review/authorization records, isolated stage receipt | Implemented exporter narrative `join-proposal-summary` | Summarizes proposal counts and native review bound to the exact proposal hash; authorization, isolated staging, production merge and publication remain separate. |
| Shared Bay | Per-Bay append-only `events.jsonl`, hash-linked membership/review observations, adjustment/rerun links, rebuildable state projection | Bay state summary can be a narrative, but the JSONL log is the telemetry source | Bay membership does not change Join review. Each event binds exact source refs and event head. Event-level lifecycle metrics derive from the log, not prose. The model includes shared accepted/pending membership, issue-local decisions and adjustments, and immutable issue-package revisions. Ordinary event applies append a linked `operation.completed` measurement; package generation, item decisions, and editorial adjustments record their own completion measurements. These carry same-process monotonic elapsed time and describe command handling, not useful effort. If the follow-up measurement cannot be appended after three journal replans, the committed domain event remains and the caller receives `operation_timing_recorded: false`. Bay closure remains untimed because the closed journal accepts no later event. Synthetic test coverage exists; live Operations-attempt correlation remains open. |
| Issue package | Immutable `issue-package.json`, `artifact-index.json`, issue Markdown, source Join proposal and verified isolated stage files, `issue-package.generated` event | Implemented `regional-news.issue-package-brief` with namespaced type; package index links arbitrary files and includes stable event-log telemetry bound to its head | Package captures accepted and pending members, eligibility and stable Bay activity counts/durations. Clock-dependent open-state dwell remains in the rebuildable `bay-log state` projection, not a saved issue package. `include`/`exclude`/`defer` decisions are issue-local append-only Bay events. Headline/note/details adjustments use a separate immutable artifact and `issue-item.adjusted` event, then flow into regenerated draft formats. Package JSON carries ordered event references for item decisions and adjustments; new revisions pin the prior package/index hash, source Bay head and deterministic candidate-decision digest. Saved-plan replay verifies exact event and file hashes before returning. Synthetic lifecycle, replay, lineage and timing coverage exists; downstream Operator rendering and live Operations-attempt correlation remain unqualified. The narrative shows counts and latest events. |
| Publish / delivery | Publish build manifest/artifacts and destination-specific receipt, if/when a target is configured | Candidate `publication-summary` | Build readiness, editorial release, send/deploy remain separate decisions. No internal publication target was found in this source audit; Q-CL-02 gates choosing one. Do not infer one from draft exports. |

## Cross-stage lineage to retain

Use exact IDs and hashes at each seam: request receipt → question ID/revision →
bundle revision and selected snapshot hashes → Dispatch ID/revision/manifest
SHA → Mach run ID and sealed report SHA/event head → return result SHA and file
hashes → digest ID/revision/review-event hash → Join ID/proposal/review hashes
→ Bay event IDs/member snapshot hash → issue-package generation event and
artifact-index hash → explicit Publish build/destination receipt.

Where a historical record lacks an ID/hash, mark lineage unavailable or
unknown. Do not match by title, routing tags, filenames, or similar content.
Use typed link relations (`frozen-input`, `execution`, `received-return`,
`digest-manifest`, `native-review`, `bay-member`, `issue-package`,
`publication-receipt`) so readers can tell what a link means.

## Implementation sequence

1. Qualification: exercise the implemented lifecycle narratives and
   issue-package projection against invented disposable records, preserving
   exact lineage, hashes, `final` artifact status, and native review/approval
   boundaries. Keep any test records in scratch; do not release them.
2. Question-bank ownership/tuning and high-volume review remain gated by
   Q-AB-01/02/03; refresh cadence remains Q-AB-12. Continue to keep hygiene
   output opt-in until its source lifecycle is settled.
3. Bay summaries remain projections. Instrument the remaining successful Bay
   operations and correlate them to Operations attempts without making
   narrative text a telemetry source.
4. Add publication narratives only after Q-CL-02 selects a declared internal
   destination and its native receipt contract. Distinguish build, release,
   delivery and deployment.

Source references: MAKE `docs/native-question-requests.md`,
`docs/question-adjustment-context.md`, `docs/question-bank-hygiene.md`,
`docs/preparation-bundles.md`, `docs/dispatch-console.md`,
`docs/returns-console.md`, `docs/operator-export.md`,
`docs/narrative-artifact-contract-draft.md`, `docs/bay-event-log.md`,
`docs/local-pipeline.md`, `assembly/narratives.py`,
`assembly/issue_packages.py` and `assembly/bay_events.py`.
