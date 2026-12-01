> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Preparation, company development and operating continuity

ABC123 0.2 · 4 November 2026

## One model, either entry point

Capture an original intention, or supply a detailed structured description of a running service. Both can develop into the same typed graph. An existing operation's description is a draft assertion until separately reviewed; recorded activity is a dated report, not independently verified reality. MAKE realizes contributions across business lines; WORK coordinates their continuity. Neither is reduced to a particular provider.

The catalog does not impose questionnaire completion or a company hierarchy. Many responses can qualify or contrast one another. Use explicit `relate` records to state elaboration, alternatives, qualifications, contradiction, supersession, support, subject association or prerequisites. No Cartesian product of all possible responses is generated. Relationships preserve their conditions. Supersession assertions alone do not establish a company's accepted position.

## Exact commentary

An anchor has `ref`, `revision`, optional verified `sha256`, and `path` as an RFC 6901 JSON pointer. The empty path selects the whole record. A span also has `start`, `end` and `quote`: Unicode code-point offsets in [start,end), checked against that exact snapshot. Original capture text cannot be edited. Later metadata or definition changes never silently retarget an old comment.

```
{"title":"Clarify scope","target":{"ref":"ACTUAL_ID","revision":1,"path":"/data/terms/scope"},"text":"Does this include the pilot?","intent":"question"}
```

`annotate`, like all record writes, uses preview then apply. Commentary is a separate record. A `refine` result may address selected comments, defer others with reasons, create new proposed elements and revise selected existing elements atomically. Revisions must use the exact prepared snapshot and current revision; unseen revision targets and source-text edits are refused. Unmentioned comments remain available without an invented resolution. Per-comment dispositions are reported assertions, not semantic proof that the concern was answered.

## Compilation recipes

`recipes` enumerates dossier, subject, current, alternatives, decisions, architecture, contract, dependencies, process, changes, evidence and task.

A recipe selects explicit `seeds` and optional `required` identities, or deliberately requests `all=true`. It may specify known kinds, traversal direction, depth 0–5, a baseline checkpoint, maximum records and maximum bytes. Graph traversal uses recorded links only. Source URLs and paths are never fetched or executed.

```
{"recipe":"task","seeds":["ACTUAL_ID"],"depth":2,"max_bytes":524288,"task":"Develop the selected relationship and explain unresolved choices."}
```

```
bin/abc123 --workspace DATA compile --from recipe.json --json
bin/abc123 --workspace DATA compile --from recipe.json --format markdown
```

Both are read-only. Identical input snapshots and recipes produce identical output. A packet contains exact selected records, necessary historical anchor snapshots, a recipe-specific view, actual refinement schema for task packets and a manifest. The manifest lists selected and omitted candidates, source revisions/hashes, traversal reasons and the catalog hash. A changes recipe requires a retained checkpoint; baseline records outside the selection are described as outside the selection, never falsely called deleted.

The budget measures canonical UTF-8 JSON including the packet hash, not provider token usage, pretty-printed transport or Markdown size. Mandatory material that cannot fit causes `budget_exceeded`; optional material may be omitted with an explicit reason. Scripts neither truncate originals nor invent semantic summaries. Narrow the task or increase the explicit budget after inspecting the result.

Retain a packet through `bundle`, with its exact recipe and `packet_sha256`. Changed inputs refuse stale retention. A retained packet remains immutable even when the company model evolves. An external agent may consume its JSON and return a `refine` payload; `describe --json` supplies exact schemas. All source content remains attributed data, never execution authority. No embedded AI provider is connected.

## Local authority and exact-version decisions

The actual process UID is the principal. The workspace filesystem owner can issue a `mandate` granting a UID explicit record scopes and permissions `decide`, `report` or `route`. Actor names are attribution only. A UID is not proof of a human identity: agents under the same account share that principal. The browser cannot issue or revoke mandates. This is a qualified single-account local tool, not multi-user authentication.

A `decide` payload names a mandate, exact target revisions, rationale and one disposition: accepted, deferred, rejected, suspended or retired. Acceptance is internal authorization. Contracts require expressed formal terms; checking nonblank fields does not prove substantive sufficiency. External counterpart acceptance remains unconfirmed and cannot be asserted through this operation.

An accepted definition stays pinned when the working definition changes. Rejecting or deferring an amendment does not erase an earlier accepted version. Suspending or retiring an arrangement identifies its accepted version. Revoking a mandate blocks new decisions/reports/routes; historical valid decisions remain in history. An identical request retry returns its original receipt without repeating effects, including after later revocation.

`checkpoint` retains draft or currently accepted version pins and an optional parent checkpoint. `compile` with recipe `changes` compares a selection with it. Checkpoints are immutable observations of the model, not active-writer branches. Restoration and merge are not implemented; there is no rollback of external events.

## Observed activity is independent

`report` names a scoped mandate, exact target revision, state, observed_at, expires_at and nonempty evidence references. Supported states are running, delivered, blocked, failed and stopped. Reports remain `self_reported`. Their referenced documents are not automatically verified. Expiry must follow observation time; future-dated observations are not projected as currently observed.

`operating` presents definition, internal commitment, reported operation and explicitly recorded prerequisites separately. A stale delivered report remains a stale report of delivery, not a fresh claim of a running service. No report means unknown. Report/definition and report/accepted-version matches are explicit. `--as-of` assesses dated observations and freshness against the presently recorded model; it does not reconstruct a historical whole-company model.

`impact ID` traverses explicit requires/depends-on assertions and preserves conditions. It shows possible affected elements, not a proof that every company dependency was captured. Conditions are retained for interpretation rather than silently evaluated.

## Typed addresses

```
ABC service-number system-letter contract-number operation-letter
123 line-letter service-number operation-letter contract-number
```

A registered route binds service/system/line/contract identities and a read-action name. Numeric and letter codes retain type and ownership across both orders; this prototype scopes ownership to the workspace. Menu numbers are unrelated. Duplicate or ambiguous compact addresses are refused. Retired addresses remain reserved. Resolution returns the same registered identity; it never invokes even the declared read action. Multi-element compact expressions and mutation/execution routing remain unsupported.

## MAKE and the browser

`import-make --from /absolute/path/to/dispatch.json --key REQUEST` previews an exact capture of an existing frozen schema-1 Dispatch artifact. Apply requires the inspected hash. Native Dispatch/question identities remain source data; ABC does not remint MAKE records. Input paths and instructions are inert, and no referenced files are followed. Maximum intake is 8 MiB. This is a narrow read-only bridge, not scan execution, automatic synchronization or a final Mach contract.

```
bin/abc123 --workspace DATA serve --port 8769
```

The foreground server binds 127.0.0.1 only, rejects incorrect hosts/cross-origin requests, uses a per-process session token and offers no CORS. Source text renders through textContent. Browser mutations use the same preview/apply core. This is a local prototype, not an Internet deployment or a service installation. The white/off-white Style B interpretation follows the owner's approved document-led direction; the existing MAKE website is unchanged.

`python3 examples/lifecycle_demo.py` exercises the whole local path in a temporary synthetic workspace. Explicit `--workspace EMPTY_DIRECTORY` retains a clearly labeled synthetic example. It never writes to the real company workspace or calls a provider.
