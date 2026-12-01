> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Issue item review contract — local first slice

Status: locally implemented, not runtime-qualified, 2026-11-20. Applies to an internal
regional-news issue package generated from a shared Bay. It does not change
native Join, evidence, store or publication authority.

## Review unit and identity

An issue item is a publication candidate derived from an accepted, staged Join
and an exact event row. Its stable package-local key is derived from Bay ID,
source Join ID and native event ID. The candidate snapshot binds the exact
event, related accepted claims, source references, review lineage and stage
receipt hashes. Same-event candidates from multiple Joins are grouped only when
their content hashes match; differing versions remain visible as a duplicate
conflict for manual choice.

Pending or returned Joins remain visible as Join work in the issue package, but
their proposed rows do not become publication candidates before native Join
acceptance and isolated staging. Rows withheld by the existing regional,
period, provenance or publication-eligibility checks cannot be included by an
issue-level decision; change those inputs through the owning native workflow.

## Issue-level decision

Each candidate begins with `pending` issue review. The proposed editor decision
values are:

- `include`: include this eligible item in the next draft build for this issue.
- `exclude`: omit it from this issue; keep the source evidence and item visible.
- `defer`: omit it from this issue and leave it available for a later issue.

These decisions apply only to this issue package. They do not mark a fact true,
approve a Join, alter store data, or publish anything. The existing native
`publish_status` remains the eligibility input; `include` is an issue-specific
editorial choice after eligibility checks pass.

An append-only `issue-item.decided` event binds the item key, exact item hash,
package revision, decision, actor attribution, time and optional short reason.
Changing a decision appends a new event that names the prior decision event
hash. A new package revision shows the latest decision plus its history link.
An old decision whose item hash no longer matches is marked stale and is never
silently carried onto changed content.

## Editorial adjustment

An editor or agent may prepare an issue-local wording adjustment without
changing the native event or Join proposal. The adjusted narrative fields live
in a separate, immutable, hash-bound package artifact. An `issue-item.adjusted`
event records the source item hash, adjusted artifact hash/path, exact changed
field paths, actor, and optional compact reason. Revisions preserve prior
wording and link to the preceding adjustment event. Only allowed editorial
fields (public headline, note and display details) may change; identifiers,
source URLs, dates, evidence and claims stay bound to native inputs. Regenerate
the package, then a reviewer records `include`, `exclude`, or `defer` against
the adjusted artifact hash.

## Plan and apply behavior

Read-only plans list the exact candidate, decision or adjustment artifact,
source references, current package revision and event-chain head. Applying
requires the saved plan hash. Concurrent changes, stale item hashes, or an
unavailable source artifact invalidate the plan. Replays with the same request
identity return the existing event. Verbose agent reasoning is kept in a
separate hash-bound artifact; the journal stores only compact paths and hashes.

The next package revision includes item candidates, issue decisions, adjusted
editorial views, withheld candidates and the exact source artifact references.
Each new package revision also pins its previous package path and artifact-index
hash, the Bay event-log head used as input, and a deterministic digest over the
sorted candidate-to-decision and adjustment mapping. Revision one has no prior
package. This creates a verifiable package chain without making the issue brief
or package index an authority for the decisions themselves.
For every eligible or now-withheld item, `issue-package.json` also carries the
ordered decision and adjustment event references: event ID/hash, actor/time,
decision or changed fields, exact item/artifact hash, package hash and any
supersession link. The readable issue brief shows history counts and the latest
event; the append-only Bay journal remains the source for complete event data.
Standard edition files are built from included items only and remain drafts.
Sending, hosting, deploying or publishing them remains a separate owner action.

## Implemented first slice and follow-up boundary

1. Item extraction from each active accepted Join uses the existing verified
   staging, regional, period, provenance and publication-eligibility rules.
2. `include`, `exclude` and `defer` plans bind exact item and package hashes;
   append-only decisions carry supersession links and compact reasons.
3. Rebuilding the immutable package reflects current adjustments/decisions and
   regenerates newsletter, web and email drafts from uniquely included
   candidates only.
4. Package revision lineage and candidate-to-decision digest are now included
   in each newly generated package and event. Cross-Join merge/edit tools remain
   follow-up work.

The first CLI slice uses `issue-item-adjustment-plan` and
`issue-item-adjustment-apply`; the adjustment is an immutable JSON artifact
copied into the next generated package and its artifact index. The event log
remains the source of history. Actor attribution is not authentication.

Operator UI remains parked. The CLI and machine-readable package contract are
the first review surfaces. This proposal does not define a BASICS profile for
news scans; BASICS remains independently selectable as `off`, `light`, or a
named profile under the WORK `docs/basics-work-selection.md` contract.
