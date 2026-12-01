> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Local questions → Dispatch → digest → Join pipeline

LEGACY-367. Working increment, 2026-10-28. Python standard library; no execution or scheduling from Assembly. This branch builds on the published LEGACY-363 question-capture core. It leaves the site branch and its server configuration alone. No Assembly commit or push has been made.

## Records and boundaries

Question profiles remain the question database. `pipeline plan` groups selected or all complete questions by region, cadence, intake, origin, trust, sensitivity and effort; it lists missing metadata instead of dropping unresolved submissions. Large groups have numbered parts. Planning writes nothing.

`pipeline prepare` reads a versioned recipe outside this code repository. The recipe binds original question text to developed inquiry keys, selects focused work packages, resolves output families, names support documents and sets a shared budget. These keys are recipe references, not newly minted entity IDs. Governed store/vocabulary changes still require their own approval.

Prepare checks compatibility, inquiry/task/reference links, scope/window agreement and budgets before creating a managed `DP` profile through the creation action. The profile holds pointers and hashes. Question text, developed guidance, frozen support bytes and the emitted work package live in an operational folder outside the code repository. No tool or machine is chosen. Non-owner trust/external origin remain marked as requiring approval before external execution; preparing is not submitting a task.

An occurrence is keyed by compatible scope, period, part and explicit attempt. Identical replay reuses the ID. Changed inputs for the same occurrence are refused; a new attempt is explicit. Question edits that invalidate the declared development mapping require redevelopment. This increment accepts authored development mappings; it does not claim to infer all semantics from arbitrary text or provide the site's AI processing button.

Receive verifies the Dispatch, emitted prompt, frozen supports, manifest lineage and all returned file hashes. A result names its Dispatch, status, files, counts, coverage and limitations, including a proposed mapping artifact. Paths must remain in the arrival folder. A failed result can be reviewed as failed but cannot be accepted for Join. A managed `DG` points to the immutable digest; interrupted registration resumes under the same ID.

The digest reports candidate quantities and bundle coverage. It does not assert recall, truth or regional vitality. `accept`, `rework` and `reject` are digest outcomes, distinct from research record decisions. Accepting a digest permits a propose-only Join request; it does not approve each fact or store write.

Join's source and command implementation live in this MAKE repository (`services/join/`), and it is installed as an independent service package. It returns an exact, hash-bound change-set. `propose-join` registers a `JN` review record. A separate review accepts/reworks/rejects those exact bytes. `release` emits authorization for a staged bay only. Bay merge, publication and external delivery remain separate actions. Changes to reviewed inputs, output or hashes invalidate the affected crossing. Control mutations are serialized and prior profile versions are backed up. Runtime configuration, native records and research data remain outside this source repository.

## Commands

Set `ASSEMBLY_ROOT` to the existing external record root when using this checkout. Capture questions through `bin/assembly new question --draft --from QUESTION.json`, preview first and then add `--apply`. The current site can read the generated questions because their live metadata uses its current schema; richer inquiry selection stays in the recipe.

```bash
bin/assembly pipeline plan
bin/assembly pipeline prepare $QUESTION_IDS --recipe RECIPE.json --start YYYY-MM-DD --end YYYY-MM-DD --period PERIOD --out JOBS
# Repeat with --apply after reviewing the preview; use --part for planner partitions.
bin/assembly pipeline receive "$DP_ID" --result RESULT.json
bin/assembly pipeline review "$DG_ID" --decision accept --reviewer REVIEWER --note 'Mapping/package review'
bin/assembly pipeline join-request "$DG_ID" --out JOIN-REQUEST.json
bin/assembly pipeline propose-join "$DG_ID" --proposal CHANGES.json
bin/assembly pipeline review "$JN_ID" --decision accept --reviewer REVIEWER --note 'Exact writes reviewed'
bin/assembly pipeline release "$JN_ID" --out AUTHORIZATION.json
```

Every mutating command previews by default; repeat that same command with `--apply` to record it. IDs above are values returned by the front door. `show`, `list dispatch`, `list digest` and `list join` inspect managed state. Do not use synthetic test approvals for real evidence.

The regional-news research and Join implementations were migrated from `example-organization/na-research` into this repository (`domains/regional_news/`, `services/news_researcher/` and `services/join/`). `na-research` is retired history; active source and installed packages no longer depend on it. Runtime data and native records remain external. The current Join workflow handles reviewed research records and exact integration proposals; it is not the Industrial Atlas geospatial parcel/overlay processor. GIS processors produce declared artifacts, and typed GIS promotion through Join remains future work. Machine-flows handoff v1, runner events, automated due-time planning, production database adapters, richer pool schemas and the site controls remain separate integration work. Existing legacy warehouse IDs are preserved during this pilot; centralizing all historical domain-ID allocation is still migration work.

## Verification and next acceptance

Tests exercise grouping and unresolved metadata, compatible partitions, exact original text, frozen context/prompt integrity, budget/reference failures, explicit attempts, hash-checked receipt, interrupted registration recovery, both separate reviews and CLI errors. A separate local synthetic demonstration crosses both repositories and verifies exact CSV writes plus a SQLite mirror without modifying source stores.

Two real regional packages each contain six questions, four focused tasks and ten frozen references. They are prepared working Dispatches, not evidence that their full research programs ran. Evaluate returned evidence against a known case set: preserved stage/date roles and quantities, attributable claims, useful company/product/process updates, nonduplicated stories, observed coverage and total cost. Compare matched scope/windows and resources; do not claim better recall merely because a richer prompt exists.


## Strict regional execution contract, 2026-10-29

New research recipes declare `execution_contract: regional-harness/v1`. Native receipt now independently validates the portable execution envelope: canonical bytes, embedded run manifest and event journal, frozen Dispatch/inquiry/support/context hashes, task allocations and cumulative resource reservations/actual use, named defects and repair attempts, complete inquiry outcomes, stopping reasons, positive research work for supported findings and separate per-claim skeptical verification. Result status, coverage and candidate quantities must match the sealed report. This validates integrity and accountability, not the semantic truth of claims or exhaustive regional coverage.

The result carries exactly one execution-report artifact. Digest verification repeats these checks before review, Join request and release. Old frozen Dispatches remain on their original protocol and are not silently rewritten.

Reviewed treatment-backed question mappings preserve original text, regional/date framing and exact semantic review hashes. They may span several domain lenses; a question's single routing lens does not discard explicit reviewed inquiry aspects. Treatment source bytes are frozen as a support reference. An authored mapping attestation does not grant execution or Join approval.

The research implementation provides durable task journals, focused context projections, bounded repair, internal assessments, exact typed evidence proposals and newsletter draft exports. See its research/routines/REGIONAL-CYCLE.md. Provider calls outside its direct adapter are explicitly externally reported; ledger caps do not meter those tools. Cross-run/cross-host ownership remains pending with Mach. No site working tree, timer or final machine-flows contract is changed here.

## Optional research plans and ordered work

`regional-dispatch-plan/v1` binds a proposed research plan to the exact original
question mapping, region, reporting/time plan, source snapshot hashes, task
intent and resource allocations. Native preparation and verification reject
changed framing or lost task intent. The initial research factory proposes six
routes/tasks; an authored proposal can refine those choices before freezing.
`proposed` describes planning state and does not approve candidate facts.

`regional-dependencies/v1` adds checked task dependencies. Native report
validation independently reconstructs readiness, exact predecessor checkpoints,
finished current-attempt action output references/status and cumulative budgets.
Unknown or insufficient evidence can pass forward with its qualification. Once
consumed, an upstream result cannot be replaced in the same run.

Planned task contexts carry their exact package, research purpose and a checked
`regional-dispatch-plan-ref/v1` reference to one canonical plan file at the run
root. Full plans remain in the Dispatch, manifest and report. Selected whole
context records retain original source data, review states and uncertainty;
complete indexes and candidate archives remain available separately. A selected
record allowance is not a universal prompt-size limit.

The two October 30 regional pilots reached digests in review. They establish
working preparation/execution/intake bindings, not comprehensive regional
coverage or factual acceptance. Operator section comments, AI revision service,
pre-freeze web proposals and final Mach integration remain separate increments.

## Preparation Bundles design boundary

The proposed operator workspace is named **Preparation Bundles**, initiated by a natural-language **Bundle Request**. It reuses question-bank records and supporting materials, logs newly proposed questions, and separates question acceptance from acceptance of the bundle composition. See the workspace proposal (`source reference: operator-workspace-proposal.md`) (LEGACY-367). The editable foundation and shared question reviews now exist through the separate `preparation` front door; see [the working contract](preparation-bundles.md). `pipeline prepare` still supports direct authored-input freezing. The Preparation Bundles finalizer binds exact reviewed composition and the previewed execution recipe before delegating to it. Connected AI refinement remains separate.

## Portable retained artifacts

An owner-configured `WORK_PATH_MAP` JSON (`version: 1`, `mounts: [{from: absolute-old-prefix, to: absolute-restored-prefix}]`) resolves historical manifest/support locations at read boundaries. Longest complete path prefix wins; sibling prefixes do not match. Native profile fields, sealed JSON, original provenance and hashes are not rewritten. Dispatch inspection returns the resolved artifact location alongside the unchanged native record. Configuration is external, not a new review decision or permission. This supports private company-data restore without requiring the originating machine's filesystem.
