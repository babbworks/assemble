> **Imported reference — working-file-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../docs/IMPORT-POLICY.md).

# Sitesical work assessment snapshot

Recorded 2026-11-29 by Codex. This preserves the assessment discussed with the owner and adds the findings from the local tracking and Stream review. It is a dated assessment, not an approval, release or implementation plan.

## State of work

Sitesical has an established product direction and substantial integration design, but no qualified live Assemble integration. G0 source mapping and G1 owner contracts/privacy remain partial. G2 projection/feed, G3 read-only operating views, and G4–G6 interactions and wider views remain unqualified for Sitesical.

Sitesical is intended to be the executive/admin workspace and a window into MAKE. ABC, WORK/Tasktivity, MAKE, Join, Bay and Publish retain their respective authorities. Stage-first navigation with a type-first toggle is agreed. Audience policy must apply before serialization; views and navigation do not grant access.

Three documentation commits exist locally in the canonical checkout:

| Commit | Result |
|---|---|
| `901af71` | Assemble projection lineage |
| `47e742f` | Profile grouping and stage/type views |
| `8c95dc4` | ZAKO projection boundary |

Claude also produced the standalone [WORK reconciliation proposal](work-map-reconciliation-proposal.md) and corpus-exposure note (`source reference: sitesical-corpus-exposure-note.md`). They did not implement integration or change the WORK draft.

## Checkout evidence

Git remote references for Stream and canonical Sitesical were successfully refreshed during this review. No pull, merge, checkout, push or deployment was performed.

| Checkout | Observed state |
|---|---|
| `/example/home/make/sitesical` | Canonical `babbworks/sitesical`; clean `main` at `8c95dc441314dbdbfb408e4861044f02ce6075b9`; three commits ahead of refreshed `origin/main` |
| `/example/home/make/sitesical (copy)` | Separate clone of the same origin; clean at `c97f2a6549810362d301bed05863a015f56a1c25`; its remote refs were not refreshed; lacks the three later design commits |
| `/example/home/main-disk-work/work` | Handoff refresh: `38de02b`, branch `codex/na-388-company-gaps`; modified README/repository list and untracked repository map/supporting copy folder |
| `/example/home/main-disk-work/make` | Handoff refresh: `3532f6a`, documentation clarifying Operations ownership; runtime and deployment not established |

The second Sitesical clone is an ambiguity to label, not a reason to change canonical ownership or delete files. The existing owner-confirmed canonical path remains `/example/home/make/sitesical`.

## Privacy evidence

The reviewed source writes root and `docs/corpus.json` copies. `serve()` regenerates outputs and invokes Zensical without an authentication step in that function. `build()` invokes unpinned Staticrypt after requiring a password. No artifact/hosting test in this work proves the final treatment of JSON or other non-HTML outputs.

The README's statement that machine-readable exports stay out of the published site conflicts with the deliberate `docs/corpus.json` write. QUESTIONS.md item 24 also discusses unencrypted exports as a possible disclosure trade. This inconsistency should be resolved with a synthetic build and output inspection, not by trusting either prose statement.

Private Assemble data remains outside generated corpora until field filtering and serving controls are qualified. The earlier exposure note's definite claim about deployed JSON accessibility is not a tested result.

## How work is currently tracked

The governing standard is WORK/Tasktivity plus repo-owned records; Linear is optional. Sheet sets use `index.csv` and the CSVs it lists as source of truth; workbooks are generated.

Sitesical currently uses:

- `docs/plan.md` and several phase/feature plans for the original toolkit implementation.
- `QUESTIONS.md` for decisions and open questions, including historical phase notes that have not all been reconciled with current code.
- Three committed integration design notes.
- The external crosswalk, handoffs and proposal files in this directory for the Assemble integration.
- The machine-flows storage inventory to locate those files. That inventory does not track task acceptance or completion.

No dedicated Sitesical task record/register was found in the inspected WORK tasks/registers, including the main-disk review and Operations-transfer checkouts and selected `/fast` WORK copies. GitHub searches returned no Sitesical repository issue results and no Sitesical matches in `example-organization/work`; these search results are not proof that no record exists elsewhere. No live Tasktivity database was located and queried for this audit.

Conclusion: a standard is prescribed, and useful plans exist, but this integration's work tracking is fragmented. A single operational task/decision register linked to the existing design evidence was not demonstrated. It would be inaccurate to describe the process as fully standardized and running.

## Proposed tracking alignment

Keep WORK responsible for cross-service commitments and each repo responsible for its design and implementation evidence. Once the owner selects the Stream study focus, record a Sitesical/Assemble work item with stable identity, scope, owner, status, dependencies, evidence, decision references and next action. Link G0/G1 records and subsequent implementation slices to it. Keep the existing crosswalk as detailed design evidence rather than creating another competing specification.

Stream's new lab process could supply reproducible experiments and evidence records, but adopting that tooling for Sitesical is a separate choice. A lab's acceptance, a task's completion, a standard's release and a service's production qualification are distinct states.

## Owner direction added in this review

The owner intends Assemble to place the new Stream logging method at its core, with Sitesical consuming Assemble's resulting information. Sitesical may later use Stream for its own operations. Stream Alpha is unfinished and is not ready for inclusion. This task is preparatory study and comparison; it does not select a methodology or integrate a dependency.

See [Stream methods and Sitesical implications](stream-methods-and-sitesical-implications-2026-11-29.md) for the candidate comparison and confirmation questions, and the [next-agent handoff](sitesical-next-agent-handoff-2026-11-29.md) for the prior G0/G1 work sequence.

## Verification boundary

This work inspected source, documentation, Git metadata and selected tracking locations. It did not run product or conformance tests, validate a live installation, query production stores, or adopt a Stream design. Only the assessment/study and their inventory/lesson records were written.

Inventory maintenance incident: a failed CSV rewrite required recovery of the machine document index from its nightly workbook. All 801 workbook path records were restored, but exact prior CSV metadata is not fully recoverable. See recovery record (`source reference: docs-index-recovery-2026-11-29.md`). Product repositories were unaffected.
