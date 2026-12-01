> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Returned work and digest review — LEGACY-389

Operator now supplies the return half of MAKE's existing native pipeline:
returned artifacts → validated receipt → unreviewed digest → explicit batch review.
No individual-record decisions, Join, bay integration or release are performed here.

## Browser

- `#/make/returns`: arrivals from enrolled Inbox/route locations; validation failures,
  source label, candidate counts, limitations, coverage and packet audit notes.
- `#/make/digests`: searchable digest queue filtered by status and native IDs.
- `#/make/digest/DG-ID`: inspect findings, evidence, proposed mapping and declared
  execution/time accountability, then preview an accept/rework/reject decision.
- Dispatch detail links directly to its returned work and digests.

Receive and review are separate preview/confirmation operations. A valid receipt
creates an **in-review** native digest. Failed returns may be received for audit but
cannot be accepted. Review derives the actor from the enrolled account's short-lived
local review session; browser-supplied identities are refused. Execution-only worker
sessions have no writer/review authority. Notes are retained with the exact reviewed
hash. Final batch decisions are immutable; rework needs a fresh Dispatch attempt.

Native decisions are saved before shared exports refresh. An export-refresh failure
is reported as a transport problem and must not cause a repeated native decision.
Other machines read the verified shared view and available retained artifacts;
mutations still require Example Host A. Evidence not present in the shared artifact export must
be inspected on Example Host A rather than claimed to be available remotely.

## External configuration and placement

In the machine's existing private `assemble-services/v1` configuration:

```json
{
  "returns_console": {
    "inboxes": [
      {"key":"worker-returns", "path":"/example/home/inbox/projects/operator-site/dispatch-returns"}
    ]
  }
}
```

The workspace defaults to `dispatch_console.workspace`; alternatively declare an
external `returns_console.workspace`. Native state and working paths remain outside
source and installed code. Inbox is Syncthing's working transport. Supported return
layouts are `result.json`, `<return>/result.json` and `<return>/arrival/result.json`
below each declared root. Managed assignment and registered historical route arrival
locations are also discovered. Search is bounded and does not crawl arbitrary home
folders. Browser requests select an opaque discovered return key, never a path.

The writer retains a complete copied payload at `workspace/arrivals/<payload-hash>`
before native receipt. Exact preview pins include the frozen Dispatch hash, result
hash and every copied file's relative path/hash/size. The native result/typed
execution/time contracts validate before copy; a second full check after copy
refuses changes during transfer. Symlinks and special files are refused. Copy limits
are 128 MiB per file, 512 MiB per payload and 4000 files; larger payloads require a
separate native intake review. Original returns remain untouched.

`workspace/return-operations` holds exact intents, pending markers and receipts.
Changed inputs cannot reuse a preview/key. Retrying an interrupted operation recovers
only matching native receipt/review state. Ambiguous or conflicting state stays
visible for reconciliation. Native operations serialize with cooperating MAKE writers.

## What is checked

Native MAKE validates the Dispatch/result identity, declared file hashes and any
required sealed execution and time contracts. Historical returns retain their
original contract; no execution journal or approval is invented retroactively.
This is integrity and declared accountability, not authentication of the sender or
proof of source truth, exhaustive coverage or publication suitability.

Packet metadata/classification audit reuses the existing regional packet schema and
semantic/code validators. It does not invent another taxonomy, score or factual
review. Unsupported packets, missing required fields, invalid references/codes and
other validator messages remain visible. Domain audit notes do not silently grant
or replace a batch decision. A clean structural check is not complete research.

Artifact inspection binds the selected artifact SHA to its currently validated
return/digest. Plain text, JSON, CSV and HTML are displayed as untrusted **text**;
HTML is never executed/embedded. JSON candidates are shown as readable records with
links to their declared sources. Display caps are explicit (256 KiB text, first 100
candidates per section). Binary evidence stays retained for native inspection.

## CLI

- `assembly returns state`: native current projection; no mutations.
- `assembly returns preview --from -`: stdin `{ "session":"...", "input":
  {"action":"receive", "fields":{"return_key":"return-..."}} }`, or action
  `review` with fields `digest`, `decision` and `note`.
- `assembly returns apply --from -`: stdin `session`, exact preview `plan` and its
  matching `sha256`. Session tokens must never be command arguments or synced.
- `assembly returns artifact --from -`: stdin `digest` **or** `return_key`, plus
  the declared artifact `sha256`. Read-only; no browser-selected paths.

These extend the existing `assembly pipeline receive/review` semantics. Operator
is a thin adapter; MAKE owns IDs, validity, immutable decisions and receipts.
Qualification uses disposable native/auth stores and invented typed returns only.
