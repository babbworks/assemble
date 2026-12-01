> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# `assembly state`

One read-only snapshot of the whole MAKE system in a single versioned envelope (`make-state/v1`, `--json`): the seed of the state API (tracker D12). It is what an Operator view or an agent should read first.

Sections, each naming the command it comes from (nothing here is a second source of truth): `queue` (digests by stage, what is waiting on the owner, the full rows), `backpressure` (mode, passed caps), `store` (authority, schema, row counts, promotions, drift), `ledger` (runs, actions, totals with their accounting basis), `gaps` (counts by type and status), `health` (the doctor's counts). A section that cannot be read reports its error instead of being dropped, and the top-level `ok` is false if any section failed.

It runs one Join-service call per staged digest (about ten seconds), so use `assembly doctor` for a quick health check and `assembly stage queue --brief` for a quick queue.
