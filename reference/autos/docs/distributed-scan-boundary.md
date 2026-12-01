> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Distributed scans: current boundary and next contract

LEGACY-367 / LEGACY-366, 2026-11-05. Independent immutable bays make parallel collection practical; they do not make native multi-writer state safe. Autos replicas retain the same native counters and identities. MAKE's ID lock protects one filesystem, not separate machines. Git neither merges SQLite state nor reconciles factual duplicates.

## Operating rule with the current implementation

- One designated native writer prepares distinct frozen Dispatches and later registers digests, reviews and Join decisions. Workers receive an already-issued Dispatch and its exact hash.
- Allocate each execution a globally unique run identity and separate output directory and Git branch. Do not create competing native DG/JN/Q IDs on restored stores. Do not reuse or overwrite a sealed arrival or bay path.
- Workers commit their bounded return artifacts and evidence on separate branches. Do not merge their whole restored native store, counters, operational databases or replacement company snapshot into the common state. Branch sharing transports candidates; it does not accept findings.
- The designated writer verifies the native report/arrival contracts and registers returns. Repeated company/news findings need entity/event matching and review even when their files merge cleanly. Distinct review bays can contain incompatible proposals against the same baseline.
- Before canonical Join, verify that the proposal's baseline still matches. If another accepted Join changed it, prepare and review a fresh proposal against the new baseline. Never treat a clean Git merge as permission to apply stale writes.

Autos 0.2 automates assignment publication/reception through `dispatch send` and `dispatch receive`; completed-return collection remains manual. This is not a distributed writer lease. A common remote can reject non-fast-forward pushes normally; separate branches avoid workers overwriting each other's branch, but reconciliation remains explicit.

## Example Host A and Muse procedure available now

Example Host A is the designated native integration writer for this arrangement. Example Host A prepares separate frozen Dispatches for Example Host A and Muse, with explicit scope, cutoff, budgets and exact hashes. Assignment ownership is coordinated manually: do not execute the same assigned occurrence on both machines.

Muse installs the pinned Autos workspace and receives its assigned Dispatch plus all frozen support. A snapshot does not contain Dispatches issued after it was captured: transfer those exact new input files separately or issue a new checkpoint. Verify the native frozen input/report contracts before research and before collection; never edit sealed bytes to replace old paths.

Each worker uses an independently generated UUID for its execution, a fresh external runtime directory and its own `codex/scan-<worker>-<uuid>` branch in private `example-organization/company-data`. Both may accumulate returns under distinct paths:

```text
incoming/<execution-uuid>/input/
incoming/<execution-uuid>/run/
incoming/<execution-uuid>/packets/
incoming/<execution-uuid>/arrival/
incoming/<execution-uuid>/HANDOFF.md
```

Retain the complete referenced evidence/support closure and the original relative layout, not only the summary/report JSON. Use the existing research harness for reservations, resource declarations, evidence, checkpoints and sealing, then research `pipeline arrival` with the sealed harness report. HANDOFF.md records worker identity, execution UUID, Dispatch ID/hash, source/data baseline commits, scope/cutoff, declared usage and any missing coverage. This note is a manual handoff, not the proposed machine-validated return envelope.

A supervising runner reviews and pushes only that execution's bounded artifacts through explicit Git paths. Research steps do not independently push or modify canonical stores. No credentials, native registries/counters, operational databases, replacement snapshot manifests or canonical warehouse edits enter a worker-return branch. Keep original approvals and unreviewed findings distinct. Workers do not mint Q/DP/DG/JN identities in their restored replicas.

Example Host A fetches each branch into a separate inspection checkout, verifies artifact closure and hashes, and imports the return through native receipt/digest operations. New remote paths may need an explicit local path-map entry; this collection mapping remains manual. Example Host A handles matching/review and exact baseline-bound Join proposals sequentially. It does not merge a worker's restored native state or automatically accept a returned bay. Update the shared data snapshot only after deliberate integration.

### Muse telemetry limitation

Until producer attribution is generalized, leave the WW observation bridge disabled on Muse: unset `NA_OPERATIONS_CONNECTION`, do not supply an explicit observation connection and do not run observation import/sync against the shared WW identity. Keep Muse's actual harness records and identify the real producer in HANDOFF.md; later telemetry import must retain historical/reconstructed provenance and must not invent live timers or attribute Muse's activity to Codex. Disabling this optional observer does not remove the native harness accounting requirement.

Autos 0.2 now allocates assignment execution identities, finalizes reviewed jobs, publishes frozen inputs and receives/initializes worker runs. Use [Dispatch transfer](dispatch-transfer.md) instead of manually copying assignment files. Completed-return packaging and import remain manual; no distributed lock is implied.

## Next implementation

Add a portable worker-return envelope binding a central Dispatch ID/hash, globally unique execution ID, producer, baseline version, artifact hashes and declared usage. Import into an append-only inbox with idempotent receipts keyed by execution identity and return hash; reject conflicting retries and retain duplicate-evidence relationships. Keep native ID issuance/review/Join under one authority. Extend the existing assignment commands with completed-return packaging and verified collection, without merging native databases. A new collection manifest must be a distinct checkpoint, never an automatic replacement of another machine's current snapshot.

Automatic writer transfer/leases and unattended canonical reconciliation require separate native protocols. No such guarantee is implied by installation, separate bays, content addressing or Git push.
