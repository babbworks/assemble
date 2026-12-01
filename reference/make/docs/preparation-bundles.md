> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Preparation Bundles: working foundation

LEGACY-367. Implemented locally, 2026-11-02. Python standard library. No research execution, scheduling or automatic factual acceptance.

## Records and decisions

`bundle_request` (`BR`) preserves the original natural-language request and actor in an immutable external artifact. `preparation_bundle` (`PB`) points to a revisioned composition: exact question content snapshots, per-question framing and selection reasons, supporting-reference locations/excerpts, desired outcomes and anchored commentary. Profiles contain pointers, hashes and control state. Runtime content must live outside the code repository.

All creation uses Assembly's creation action and minted identities; all profile changes use its change action and retain prior profile backups. Preparation artifacts are atomically installed and hash checked. An interrupted question registration can resume with the same proposal retry key and reuse the question already created.

Question-bank review accepts/reworks/rejects the exact question content. Its decision and content hash live on the authoritative question record. Reading a bundle derives the current question decision from that record; acceptance in a different interface cannot leave an independent local approval flag behind. Original capture-only question text and its originating question link remain immutable. To propose new wording, create a linked question proposal rather than overwriting the original.

Bundle review is a separate decision against the exact composition hash. Accepting questions does not accept a bundle; accepting a bundle does not accept questions. A question accepted without content changes updates review state without making the membership snapshot stale. A substantive question change exposes stale membership and stale question review. Refreshing it is explicit. A substantive bundle change needs renewed bundle review.

`ready` means the composition is accepted and its selected question snapshots have current acceptance. It is not a claim that execution metadata, an authored recipe or regional coverage are complete. Finalization independently validates those requirements through the existing pipeline. A retired bundle is never ready. Removing or abandoning a bundle does not remove questions from the bank.

## Reuse and composition

`preparation suggest` is read-only **metadata and text retrieval**, not AI interpretation. It identifies known region labels, including the human name inside a known country/subdivision region code, and ranks matching question metadata and text with visible reasons. Ambiguous or unresolved scope and dates stay visible. It does not invent aliases, taxonomies, geography or reporting periods. Different compatible Dispatch scopes can require separate preparation bundles or later explicit splits.

Composition can start empty or reuse selected questions. A new manual question proposal is immediately logged as a capture-only question with its originating request/bundle and a retry key. The interface distinguishes existing questions, new proposals and proposed linked revisions from their independent review states. Automatic expansion/decomposition is not connected. Optional library retrieval supplies declared, versioned supporting blocks for operator selection; it does not establish factual truth or make a catalog authoritative.

Comment anchors currently cover the whole bundle, purpose/framing/outcomes, individual questions, references and individual reference keys. Reordering preserves anchors; removing a target leaves its comments visibly unplaced. Comments are retained with actor/time and the content hash seen when they were posted. Adding commentary does not mean it was incorporated into the assignment. Arbitrary nested inquiry/task trees, text-span anchors, threaded reconciliation and AI comment dispositions remain future work.

For compact question-level adjustment reasoning independent of a bundle
revision, use [`question-adjustment-context.md`](question-adjustment-context.md).
Its append-only stream pins one native question revision and does not replace
the separate proposed question record or native question review.

## Front door

Set `ASSEMBLY_ROOT` to an external record store. Commands preview by default; apply only the reviewed operation. Values such as `$REQUEST_ID` and `$BUNDLE_ID` below are taken from actual command results, never invented.

```sh
bin/assembly preparation request --text-file request.txt --key stable-request-key
# Repeat with --apply after inspecting the preview.
bin/assembly preparation suggest "$REQUEST_ID"
bin/assembly preparation compose "$REQUEST_ID" --key stable-composition-key --questions $QUESTION_IDS --title 'Regional inquiry'
# Optional: bind the exact Tasktivity BASICS task revision and selection hashes.
bin/assembly preparation compose "$REQUEST_ID" --key stable-composition-key --questions $QUESTION_IDS --basics-handoff tasktivity-basics-handoff.json
bin/assembly preparation show "$BUNDLE_ID"
bin/assembly preparation list
bin/assembly preparation propose-question "$BUNDLE_ID" --rev "$BUNDLE_REV" --key stable-question-key --fields question-fields.json --reason 'Coverage gap'
bin/assembly preparation revise "$BUNDLE_ID" --rev "$BUNDLE_REV" --document composition.json
bin/assembly preparation comment "$BUNDLE_ID" --rev "$BUNDLE_REV" --target "$QUESTION_ID" --text-file comment.txt
bin/assembly preparation review-question "$QUESTION_ID" --rev "$QUESTION_REV" --decision accept --actor operator
bin/assembly preparation review-bundle "$BUNDLE_ID" --rev "$BUNDLE_REV" --decision accept --actor operator
```

A revise document is the complete `document` returned by `show`. Preserved question snapshots cannot be edited as text. To refresh or add a membership, supply its question ID, framing and reason without a snapshot; the core explicitly binds current question content. Original request identity and saved commentary cannot be rewritten through composition editing. Historical snapshots can be read with `show --revision-hash` only when the bundle actually referenced them.

If composition includes a Tasktivity BASICS handoff, that handoff is immutable
under bundle revision. A changed Tasktivity selection needs a newly composed
bundle, preserving the old selection with its original review and Dispatch
history.

The new website adapter exposes the same operations through `/api/preparation`, request/bundle routes and `/api/questions/<ID>/review`. It never keeps a second question bank. Writes carry explicit revisions and apply flags. Stale changes return 409; failed saves retain operator input.

## Exact finalization

```sh
bin/assembly preparation finalize "$BUNDLE_ID" --rev "$BUNDLE_REV" --recipe recipe.json --start YYYY-MM-DD --end YYYY-MM-DD --period PERIOD --out OPERATIONAL_DIR
# Inspect the complete preview, then repeat with --apply --plan-sha256 HASH_FROM_PREVIEW.
```

Finalization requires both independent reviews and unchanged question snapshots. Its preview hash binds the bundle revision, question records, recipe bytes, dates/period, output location and attempt. Applying with a changed plan is refused. It delegates to existing `pipeline prepare` and retains its scope/security/mapping/support/budget/occurrence validation. The emitted manifest and work package include exact Preparation Bundle lineage and selected framing/reference excerpts. Commentary remains recorded history rather than being silently adopted as research guidance.

An optional `tasktivity-basics-handoff/v1` selection reference is preserved in
the Preparation Bundle and frozen Dispatch. MAKE recalculates each selection's
canonical hash and records the Tasktivity task ID/revision. These identifiers
and selector attribution are caller-asserted; there is no Tasktivity lookup or
authentication in this handoff. Missing selection is reported as “not
supplied,” never as `off`. This path preserves scope only: assessment execution
and assessment-based readiness remain unimplemented.

A frozen Dispatch remains valid history when a live question or bundle changes later. Its portable preparation binding is independently checked against the frozen document, question content and recipe hash. Replay reuses the original Dispatch; changed occurrence inputs require an explicit attempt. Finalization does not select a provider, run research or install a schedule.

## Existing operator site integration

The site increment extends `assembly-site`'s `claude/assembly-dispatch-website-arqoos` branch in an isolated feature worktree. It preserves Map, Dispatch workbench, metadata groups, week schedule, records, notes and other existing views. The original LEGACY-365 capture site and its uncommitted planning are untouched.

The broader site previously required core APIs absent from LEGACY-367: held handoff drafts, record actions, grouping/period helpers, lint and run-result reading. Those same-repository capabilities were reconciled with this core while preserving capture-only drafts, immutable original text, strict validation and profile backups. The legacy per-question handoff route remains distinct from Preparation Bundle finalization. New capture-only question proposals cannot be emitted or released through that legacy route.

No runtime data migration, hosted publication, commits or pushes are part of this increment. Final Mach ownership/provider/scheduler integration remains pending. See the broader workspace design (`source reference: operator-workspace-proposal.md`) for the intended richer AI and operator interaction model.


## Versioned supporting library

The core now retrieves supporting materials before Dispatch. A caller explicitly
supplies an external `preparation-library/v1` catalog; the website reads its path
from `ASSEMBLY_PREPARATION_CATALOG`. Browsers select declared keys and the catalog
hash they reviewed, never server filesystem paths. Leaving the variable unset
preserves manual references and displays the missing connection honestly.

A catalog has exactly `contract`, a nonblank `version`, and an `entries` list.
Every entry has `key`, `title`, `role` (`reference`, `taxonomy`, `framing`, `rule`),
`path`, `sha256`, `scope`, and `terms`. Paths are relative to and contained within
the catalog directory, including after symlink resolution. Sources are whole
UTF-8 text blocks. Scope optionally constrains `region`, `lens`, `cadence` and
`horizon` to explicit metadata values; omit an unrestricted dimension. A declared
constraint with unresolved or incompatible question metadata does not match.

```json
{
  "contract": "preparation-library/v1",
  "version": "operator-authored-version",
  "entries": [{
    "key": "scope-framing",
    "title": "Scope framing",
    "role": "framing",
    "path": "blocks/scope.txt",
    "sha256": "REPLACE_WITH_SHA256_OF_EXACT_UTF8_SOURCE_BYTES",
    "scope": {"region": ["existing-region-code"]},
    "terms": ["industrial"]
  }]
}
```

This example is a schema illustration; placeholder hashes are rejected. A scoped
block can match its declared scope without lexical overlap. Unrestricted blocks
need a declared term match. Results show reasons, source versions, exact excerpts
and omissions. Scope mismatch, unavailable/changed source, insufficient relevance
and context limits remain distinct. No web content is fetched during retrieval.

Selection preserves source bytes, CRLF and Unicode in a hash-bound provenance
snapshot. Catalog/source changes after retrieval refuse selection. The total
library allowance is **24,000 canonical UTF-8 bytes and 12 blocks**, including
attribution, across the complete bundle: repeated additions cannot reset it.
Blocks are selected or omitted whole, never silently truncated. This allowance
covers pinned library references, not original question text or manual references.

New source versions require explicit removal/reselection. Pinned content and its
attribution cannot be rewritten through the manual editor; the operator can
remove it or add a separate manual reference. Any membership change must retain
compatible reference scope. Adding or replacing a reference changes composition
and requires renewed bundle review. Frozen Dispatch validation independently
checks the pinned source content and declaration hashes; later removal of a live
catalog or source does not invalidate historical Dispatch.

```sh
bin/assembly preparation suggest "$REQUEST_ID" --catalog catalog.json
bin/assembly preparation compose "$REQUEST_ID" --key stable-key --questions $QUESTION_IDS --catalog catalog.json --reference-keys $REFERENCE_KEYS --catalog-sha256 "$CATALOG_HASH"
bin/assembly preparation references "$BUNDLE_ID" --catalog catalog.json
bin/assembly preparation attach-references "$BUNDLE_ID" --rev "$BUNDLE_REV" --catalog catalog.json --reference-keys $REFERENCE_KEYS --catalog-sha256 "$CATALOG_HASH"
# Inspect each mutation preview, then repeat with --apply.
```

A preview library was assembled from existing regional research framing, the
working universal inquiry taxonomy and regional context explicitly dated
2026-10-28. It is an external review artifact with original-source hashes.
The taxonomy's JSON whitespace was compacted with decoded-value equality checked;
no taxonomy fields, values or source references were removed. In isolated tests,
each regional request reused six bank questions and three compatible support
blocks in less than 24,000 bytes; the other region's block was excluded. These
are composition previews, not new research, accepted facts or executed Dispatches.
The library is a starting collection; broader curation, taxonomy-driven question
construction, AI refinement and the website finalization control remain further
work. Authored recipe/task support selection remains independently validated.
