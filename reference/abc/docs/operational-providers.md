> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# ABC, MAKE and scoped Workwarrior operations

5 November 2026 · LEGACY-367 · local prototype.

Owner naming decision: the research CLI currently exposed through `na.py` will become **`make`**. Entry-point/help/script/test migration is pending; existing commands and IDs are unchanged. The shared WORK coordination routine is maintained in machine-flows at `ai-authored/routines/work-make-abc.md`, with the generic execution boundary in Mach `docs/PROVIDER-COORDINATION.md`.

ABC defines company relationships and commitments. MAKE owns its questions, frozen Dispatches, research returns, digest reviews and Join decisions. The optional Workwarrior operational backend records bounded assignments, independent execution attempts, heartbeats, returns, usage and inventor-named lens computations. Provider execution success cannot accept company definitions, facts, joins or publications.

## Configure explicitly, outside Git

`bin/abc` is the preferred command; `bin/abc123`, package names, existing URNs and database names remain compatible. Existing workspaces are not migrated or silently seeded.

Create a dedicated operational store using the feature Workwarrior source, separately from both the company database and MAKE records:

```sh
python3 /absolute/workwarrior/services/operations/cli.py --store /private/operations init --organization COMPANY_WORKSPACE_UUID
# Inspect the preview, then repeat with --apply --plan-sha256 EXACT_HASH.
```

Keep owner configuration in a private `connections.json` outside source control. This declaration contains no credentials and executes only explicit argv, never shell text:

```json
{
  "workwarrior": {
    "command": ["python3", "/absolute/workwarrior/services/operations/cli.py"],
    "store": "/private/operations",
    "scope": {"organization": "COMPANY_WORKSPACE_UUID", "instance": "ISSUED_PROVIDER_UUID", "profile": "company"},
    "timeout": 15
  },
  "make": {
    "command": ["/absolute/assembly-system/bin/assembly"],
    "root": "/private/assembly-records",
    "timeout": 15
  }
}
```

The organization must equal `info --json`'s workspace UUID. Instance comes from provider initialization. A profile is explicit data context, not a distinct security principal. Configuration is pinned for the lifetime of the adapter; restart the foreground process after editing it.

```sh
bin/abc --workspace /private/company --connections /private/connections.json work-status --json
bin/abc --workspace /private/company --connections /private/connections.json make-status --json
bin/abc --workspace /private/company --connections /private/connections.json serve --port 8769
```

No service or timer is installed. No global WW executable, Taskwarrior profile, journal, ledger or old stream log is changed.

## Exact assignment formation and recovery

A work request retains an exact company target version/hash, explicit provider scope, full instructions, acceptance requirements, bounded attempt policy and native input bindings. Preparing or recording it does not send it. In the browser, prepare → inspect exact plan → record → send exact recorded assignment. The owner CLI follows the same operations:

```sh
bin/abc --workspace DATA --connections CONNECTIONS prepare-work --target ACTUAL_SERVICE_ID --dispatch DP_ID --json
# Save the prepared payload as INPUT.json, then:
bin/abc --workspace DATA work-request --from INPUT.json --key UNIQUE_KEY --json
# Inspect and apply that exact plan through the shared apply command.
bin/abc --workspace DATA --connections CONNECTIONS deliver-work ACTUAL_REQUEST_ID --json
# Inspect delivery preview; repeat with --apply --plan-sha256 EXACT_HASH.
```

The native MAKE `pipeline inspect DP-ID` verifies its frozen Dispatch through its existing rules. ABC retains the native ID and hashes of the exact Dispatch and inquiry artifacts. It carries the full research obligations rather than regenerating a smaller scan. MAKE lists and inspections are read-only; they do not approve research or rewrite its records.

Provider delivery uses a stable key derived from the recorded ABC request. Retries reconcile the existing provider receipt before authorizing a new effect. A changed company target blocks a new assignment; it does not prevent recovering a previously created assignment after an interrupted local receipt write. Provider effects and local receipts are separate transactions. Timeouts mean outcome unknown, not confirmed failure.

The local `work-result` kind holds the assignment handoff receipt; it is not a research finding. Subsequent attempts and unreviewed returns remain native provider objects and are read in WORK. Actor strings are attribution; they do not grant authority. The browser cannot supply arbitrary provider commands or forge a work-result via the generic mutation form. The owner CLI remains within the single-UID local trust boundary.

## Stream and mathematical lenses

WORK displays assignments, attempts and returns, plus named lens results. Each result includes method, scope, input hash/cursor, clock, filters, exclusions and limits. Inventor names remain primary; descriptions identify their actual role. Time bounds and actor/object filters are explicit. Felt and Grant offer separate count and finite-difference methods; full UTC-hour bounds are required for differences.

Bundy separates attempt time, actor-union time and elapsed union. Dey exposes experimental event-rate/type-distribution features, and Cooper renders the same rate without result-dependent normalization. Pacioli remains event accumulation, not financial accounting. See the Workwarrior `dev/schemas/lens-mathematics-v1.md` for formulas, invariants and qualification limits. Passing arithmetic tests does not prove completeness, productivity or cognitive meaning.

## Still pending

This increment does not launch agents, run scheduled research, mirror Linear/GitHub, ingest all existing MAKE events automatically, execute joins, publish a newsletter, or complete final Mach integration. Existing preparation/review interfaces have not all been consolidated into this shell. Real operational feeds, executor binding, recovery monitoring and operator review remain explicit roadmap work.

Optional provider tests must be qualified with its actual CLI path; otherwise they report skipped:

```sh
WW_OPERATIONS_CLI=/absolute/workwarrior/services/operations/cli.py PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```
