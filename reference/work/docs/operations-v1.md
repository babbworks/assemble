> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Scoped operational backend v1

TASK-OPS-001 / LEGACY-367. Optional provider service. Python 3.11 standard library.

The service is directly callable with `bin/operations-service` from the source
checkout or its standalone Autos package; it does not need the Workwarrior `ww`
dispatcher or an active profile. `services/packages.json` declares the code-only
package boundary used by Autos.
`ww operations` remains a compatibility route to the same service during the
transition. Autos can deploy the declared code-only package independently;
that deployment does not project Operations records into Workwarrior tools.

The store lives outside repositories and existing profiles. Reads never initialize it. Init previews first; apply requires the exact preview hash. Local POSIX SQLite transactions serialize mutation of records, retained versions, events and request receipts. Organization and issued instance identity must match store metadata. Profile is explicit per call and is not a separate security principal. The initialized OS UID controls writes; actor labels never grant authority.

## Actions and lifecycle

`assign` retains instructions, exact native bindings, acceptance requirements, input artifact references, bounded attempt/concurrency policy, and an optional Tasktivity task ID/revision reference. `start` requires a current assignment pin and creates an independently issued attempt. `heartbeat` and `finish` require current attempt pins. Finish outcomes are `succeeded`, `partial`, `no_change`, `failed`, `interrupted`, and `returned`. Finish retains a distinct unreviewed return with artifact metadata and measured/reported/estimated usage. A linked assignment may include a structured agent disposition recommendation bound to its Tasktivity task revision; it does not change Tasktivity status or mean the suggestion has been delivered or accepted. External artifact metadata is an attributed report, not independent file verification. `cancel` requests cancellation when attempts are open; it does not claim a process was stopped. No action executes commands or grants native review acceptance.

`link-task` adds a Tasktivity task ID/revision to an existing assignment after a
Tasktivity create receipt is reviewed. It is a separate plan/apply mutation,
refuses replacing an existing link, and does not read the Tasktivity store.

`task-create-request` writes a proposed task request to the Operations outbox;
`handoff-ack` records the Tasktivity receipt after successful delivery. The
bounded `outbox` read returns pending task requests and recommendations;
delivery records remain available as Operations objects and events.
Recommendations on returns remain pending until their source return has a
Tasktivity handoff receipt. The sync command is caller-invoked; no background
schedule is installed. `outbox --after CURSOR --limit N` returns a bounded,
lexically paged list of pending requests and recommendations.

`observe` retains producer/source-event identity, occurred and recorded time, actor, object, category and source data. Repeated identical source events are reused; changed content under that identity is refused. A changed-content reuse also appends one idempotent `source.identity-conflict` administrative event in a separate transaction after the rejected write rolls back. It retains hashes of the producer and source-event identity, canonical and incoming payload fingerprints, and the `canonical-source-retained` resolution marker; it does not retain either payload or raw identity strings. If this evidence cannot be persisted, the caller receives `source_conflict_unrecorded`. Native event namespaces are reserved. New request keys do not duplicate a previously recorded producer event. Unknown unit labels remain visible and are flagged unregistered.

`ingest-mach-activity` is an offline, explicit preview/apply path for minimized
`assemble.activity/v1` JSONL. It reads at most 8 MiB, accepts at most 1,000
events per call and 64 KiB per line, validates an allow-listed envelope, and
never reads a Mach transcript or modifies the source file. Preview output
contains a source-file hash, bounded line cursor and per-event plan hashes, not
event payloads. Apply requires the exact preview hash and uses deterministic
request keys. Request fingerprints use the same stable identity projection as
source receipts: timing-only replays reuse the first receipt, while a stable
content mismatch reaches the durable conflict path. Interrupted batches can be
retried safely, and line offsets can be resumed explicitly. Provider occurrence
time is preserved when present. If Mach did not report one, the required
Operations timestamp falls back to Mach's recorded time and is marked
`source_time_basis=mach_recorded_fallback`;
it is not represented as provider occurrence time. The first imported event
retains replay-volatile collector timestamps, but Mach duplicate identity
excludes those fields and the fallback timestamp. This command is not scheduled
or enabled as a live feed.

Every mutation is plan/apply. Plans bind scope, normalized payload, request key and exact referenced versions/hashes. Apply validates the plan in a writer transaction; replay returns the earlier receipt before testing dependencies for a new effect. Snapshot and cursor reads are explicit; empty is different from unavailable or failed. This is one local store, not an atomic transaction across company/provider databases.

## Lens results

`ww-lens-result/v1` carries the inventor name, descriptive label, method version, typed data and derivation metadata: scope, input cursor/hash, eligible/excluded event counts, [start,end) bounds, as-of clock, filters and warnings. Reconstruct attempt intervals from history before clipping to a requested window. Bundy/Board require an explicit as-of timestamp. Bundy distinguishes exact attempt microseconds, per-actor interval unions and elapsed union; overlapping attempts do not become fabricated actor effort.

Burroughs inspects all selected categories. Baldwin compares native record revisions, distinguishing missing fields, nulls and typed values. Frick shows native recorded transitions. Bundy reconstructs clipped intervals. Board shows open attempts and heartbeat age. Felt counts eligible observation events. Grant defaults to operational counts. Explicit alternate Felt/Grant methods compute first/second differences on a bounded UTC-hour grid, separate from business value. Dey exposes explicitly defined event-rate, type richness and entropy features. Cooper renders the identical rate samples in UTC with dates retained and absolute scales. Hollerith retains all event identities per cell. Pacioli is explicitly cumulative counting, separate from signed/double-entry accounting.

Density and signal exclude derived and administrative events. Names preserve lineage; method versions preserve exact semantics. No geometric or signal result proves productivity, fatigue, causation or permission. The legacy `ww stream` format and logs are neither migrated nor rewritten. Existing historical defect repairs remain separate work.

## Example

```sh
ww operations capabilities
ww operations --store DATA init --organization COMPANY_ID
# Inspect, then repeat with --apply --plan-sha256 HASH.
ww operations --store DATA --scope-file SCOPE.json snapshot
ww operations --store DATA --scope-file SCOPE.json plan assign --input INPUT.json --key assignment-one
ww operations --store DATA --scope-file SCOPE.json apply --input PLAN.json --plan-sha256 HASH
ww operations --store DATA --scope-file SCOPE.json lens bundy --as-of 2026-11-05T12:00:00Z
```

`SCOPE.json` contains organization, instance and profile. `request --input -` is the structured subprocess adapter. CLI help lists implemented actions. No service, timer, agent provider, Taskwarrior mirror or cross-tool sync is enabled implicitly.

The normative formulas, units, invariants and qualification limits are in lens-mathematics-v1.md (`source reference: lens-mathematics-v1.md`). Inventor names are not substitutes for method identities or empirical validation.
