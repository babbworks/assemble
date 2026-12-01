> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# The gap register (`assembly gaps`)

One queue of everything a digest or review leaves unresolved, with an origin, a priority, a cost estimate and a closure rule (plan 28 S1). It does not run anything: `gaps plan` only previews which gaps a sweep of a given size would take.

Location: `~/na/local-data/make-data/gaps/gaps.sqlite` (override with `$MAKE_GAPS_ROOT` or `--root`). Derived data: `gaps ingest` rebuilds it from digests, but closures and parkings are decisions recorded in it, so back it up before deleting.

## Types (this slice)

| Type | From | Who |
|---|---|---|
| `unknown_date` | a returned article with no publication date | agent |
| `failed_fetch` | a source that could not be accessed, with its typed failure (`stage checks` types; a reused retained extract is not a failure). Sources with only a domain become `domain:` subjects | agent |
| `unassigned_entity` | an approved event in a staged packet with no company yet | owner |
| `followup` | a record decided F or X | agent |

Dedupe: one gap per type and subject (URLs are canonicalised); every sighting in a later digest is kept for lineage. Entity and follow-up subjects include the digest, because workspace-local IDs repeat across workspaces.

## Commands (all take `--json` and `--brief`; writes preview until `--apply`)

| Command | Does |
|---|---|
| `gaps ingest [DG-ID ...]` | read digests (all when none named) into the register |
| `gaps list [--type --status --region --doer]` | gaps by priority |
| `gaps show G-ID` | detail, sightings, history, any closure candidate |
| `gaps close G-ID --kind resolved\|unresolvable\|wontfix\|superseded --evidence TEXT` | close; refused without evidence; a closed gap stays closed |
| `gaps park G-ID --reason TEXT` | park with a reason |
| `gaps plan [--minutes --pages --queries --region]` | preview what a sweep of that size would take; skips failures that must not be retried (403, captcha, robots, geo block); groups by domain |

## Rules that matter

- **Nothing closes itself.** If a later digest shows an open gap answered (a dated article for an `unknown_date` gap, a successful access for a `failed_fetch`), the gap gets a *closure candidate* note. A person or a reviewed sweep confirms with `gaps close`.
- **Priority and cost are starting values, not measurements.** Type weights, failure-type adjustments, an age bonus and an attempts penalty give the priority; costs come from a small estimate table labelled `estimate`. They should be replaced by ledger figures (`assembly ledger`) once there is enough history.
- **Only sealed bytes are read.** Packets are read through the digest's sealed file list and checked against the sealed hashes, not found by building a path.
- **No circumvention.** Failures such as 403, captcha, robots and geo blocks are never offered to a sweep.

## Acceptance check (done 2026-11-11)

Ingesting DG-0014 gives 17 `unknown_date` and 21 `failed_fetch` gaps, exactly the digest's own counts (`publication_unknown` 17, `assigned_access_failures` 21 less the 11 reused extracts); ingesting every digest gives 30 `unassigned_entity` gaps, matching the entity worksheet. Not yet exercised: the closure-candidate path (no later digest answers any current gap).
