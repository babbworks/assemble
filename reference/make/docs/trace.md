> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# `assembly trace ID`

Follow any item back to where it came from and forward to what came of it. Read-only; `--json` for data.

Accepts: a question (`Q-`), bundle (`PB-`), Dispatch (`DP-`), digest (`DG-`), Join (`JN-`), gap (`G-`), or the ID of a row in the intel store (a company such as `E0027` or `E-DP0014-0155`, an event such as `IEVT-DP0013-000012`, and so on).

- A **question** lists the Dispatches that asked it, their digests and Joins.
- A **Dispatch** lists its bundle and questions, then its digest and everything after it.
- A **digest** lists its Dispatch, bundle and questions, its Joins, whether any were promoted, the gaps it left (by type and status) and what the run cost (from the ledger, with its accounting basis).
- A **Join** lists its digest and everything above it, and whether it was promoted into the store.
- A **gap** lists the digest it was first seen in, the others that showed it, and the chain above.
- A **store row** shows the row, then the promotion, Join, digest, Dispatch, bundle and questions that put it there; a row with no promotion record came from the seed.

Every link is read through a hash-verified record (the pipeline's own checks), not by path. The ledger, gap register and store are read from their usual places; override with `MAKE_LEDGER_ROOT`, `MAKE_GAPS_ROOT` and `MAKE_STORE_ROOT`.
