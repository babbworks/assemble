# Logger and Questions: first service designs

Status: design draft. No bridge below is asserted to exist. Both services expose the [common contract](SERVICE-CONTRACT-DRAFT.md) and may begin as local libraries. Their domain language is independent of how Stream encodes the underlying acts.

## Logger

Logger helps a person, agent or integration describe activity and inspect its history. It is a purposeful service over Reader and Writer, not another kernel or an unrestricted replacement for Writer. Its first version supports explicit submissions; continuous hover or machine capture is future instrumentation with a declared collection policy.

| Operation | Input | Result | Requirements / unresolved work |
|---|---|---|---|
| describe | service version and requested form | Supported forms, input meanings and availability | Never advertise an unavailable bridge as executable. |
| capture | request ID, board/scope, typed activity form, source or claimant, text or artifact, relevant citations and time context | Accepted record, accepted no-op, refusal, or unresolved receipt | Define purpose kind, signature and bridge; distinguish external observation, intended action and enacted act. |
| history | scope, optional filters, cursor and limit | Labelled Reader results and continuation | Enforce read access; show stratum, phase, source, unsupported time and missing data. |
| inspect | accepted digest or prior service receipt | Exact citation, provenance, derived explanation and any applicable refusal | A refusal may be stored outside accepted chain; retrieval depends on Writer receipt policy. |

A caller's observation of an external fact and an act carrying an enacted consequence are not interchangeable. Source attribution may differ from recorder identity. If the original is external material, use a content digest only when the material is retained and retrievable under stated policy; a digest cannot reconstruct it. Large activity streams need sampling and retention choices. No capture operation claims a duration merely because two clock readings exist; time source, continuity and gaps matter. A sample has no posting effect. An end requires a compatible begin even in record-only strata; a report of an end without a known begin needs an appropriate sample or instant form, subject to a valid bridge.

A Logger View can show activity, create a supported entry, inspect records and display the Writer's result. Its filters and appearance may vary; the underlying service semantics do not silently change. Machine and agent clients use the same operation contract without the View.

## Questions

Questions captures and develops questions without assigning or executing them. The smallest model is an original question with an identity and source, later linked developments and explicit review when needed. It does not require a research-specific geographic taxonomy, one board per question or a dispatch.

| Operation | Input | Result | Requirements / unresolved work |
|---|---|---|---|
| capture | request identity, scope, exact original text or retained artifact, source attribution and optional context | Record reference or actual refusal | Preserve original bytes where required; decide canonical text versus external artifact, bridge and identity. |
| inspect | question reference and scope | Original, source, linked developments, review evidence and derived status | Show unavailable artifacts and incomplete access; do not infer an answer from absence. |
| list | scope, filters, cursor | Scoped reading and completeness notes | A question list is a derived Reader view with declared method. |
| relate | exact source and target references, relation type and reason | Link act result | Vocabulary, role mapping and authority need a bridge; links must not rewrite originals. |
| develop | source question and context | A proposed linked elaboration | No automatic replacement, acceptance or assignment. A human or agent may supply the proposal. |
| review | exact subject/version, reviewer and scoped decision | Attributable review result | Optional beyond initial capture; question review is not bundle or answer acceptance. |

Exact preservation needs a concrete policy: Stream canonical text and arbitrary source bytes are not assumed byte-identical. If the bytes cannot be represented canonically, retain them externally, cite an algorithm-tagged digest, and expose availability and access. A title, category, region or cadence may be optional metadata; domain profiles may add requirements, but the old regional-news fields are not universal prerequisites.

Questions are not themselves proof of a factual claim. Search similarity or a suggested duplicate is a reading to review, not grounds for automatic supersession. To correct wording, retain the original and create a linked development; any identity, version and review rules must be explicit and testable. Preparation can select exact question references and ask for separately scoped review of its composition.

## A shared interaction

An agent requests question capture with a stable request key and exact text. Questions checks input and access, resolves the declared bridge and asks Writer to submit. Writer either returns the actual first refusal, accepts a new record, or reports an accepted no-op for an eligible flagged retry. Questions returns the outcome and citation without initiating work. A user later inspects the question through Reader; a Preparation operation may cite that exact reference. This is a behavioral sketch: it cannot run on Stream until the bridge and mapping are settled.

Logger uses the same request and outcome patterns, but its forms have different meanings. Shared envelopes and provenance are reusable; equating a question with a factual observation or treating a Logger entry as an assignment is not.

## Prior work to preserve selectively

The earlier Assembly System question schema separated trust, sensitivity, source, cadence and linked work but assumed a particular regional taxonomy and handoff path. Keep the useful distinction between source and permissions; do not impose the regional category or automatic handoff on the general service. Its deterministic handoff and exact-versus-agent procedure distinction are useful optional patterns.

The MAKE native question request contract describes exact source-revision checks, stable request keys, recoverable receipts and separate capture versus preparation. Its preparation model separates question review from bundle review and makes stale content explicit. These are patterns to evaluate, not proof that its historic storage or identifiers should be reused. ABC describes exact original preservation, version-bound plans, payload-conflict refusal and dependency revalidation. Publish documents a verified draft-build boundary distinct from approval and delivery. Workwarrior documents hooks and derived readings, but its earlier event log is not thereby gen-spec-2. One inspected helper fails softly and the historical ingest dedup key excludes context; choose a deliberate gap and event-identity policy rather than copying either behavior uncritically. The historical schema also separates observed event time from correction time and excludes metadata from activity counts. These observations are based on selected source review; no source tests were rerun.

## Decisions before a Stream-backed implementation

1. Define minimal accepted input and identity model for each operation, including source attribution and access policy.
2. Produce the purpose-kind census entry and full bridge for each effect-bearing operation, with phases, roles, loss and vectors. Do not invent a QUESTION purpose kind at the secondary coordinate.
3. Specify Reader query and Writer receipt/citation semantics against a named Stream version and profile, including one writer per board.
4. Choose artifact retention and precise original-byte policy; define missing-artifact behavior.
5. Design capture retry, changed-key conflict, concurrent submit, post-commit response loss and receipt lookup.
6. Decide how review and related-question links work, then add them incrementally rather than blocking basic capture on full workflow.
