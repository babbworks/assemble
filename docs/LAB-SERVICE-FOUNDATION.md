# Local service foundation: reference-kernel lab

> **Historical baseline:** This describes the SQLite-journal experiment at
> Assemble commit `794b96a`. The subsequent [canonical-log bridge lab](CANONICAL-LOG-BRIDGE-HANDOFF.md)
> moves accepted acts and material out of SQLite; consult that handoff for the
> current implementation and remaining limitations.

Status: experimental, 2026-12-18. This code is a local, single-host laboratory, not a production Stream service, an adopted application bridge, an authentication system or a conformance claim. It implements a small observable path for Logger and Questions while preserving the gaps below. Stream remains independent; its code is not vendored here.

## What works

The stdlib-only Python package exposes a common service shape: describe, capture, list and inspect. Logger and Questions share the same reference Writer. Capture accepts explicit caller, source attribution, request key and exact nonempty bytes (up to 1 MiB). Bytes are kept in SQLite, identified by SHA-256, and returned unchanged on inspect. Questions does not initiate review or dispatch. A result separately presents the actual reference-kernel acceptance, refusal or no-op, the record citation and the service request receipt. The database stores source and recorder separately.

The database is a **local lab store**, not a claim that SQLite or this layout is the Stream wire format. The record journal, original artifact and request receipt commit in one SQLite transaction; the pinned kernel replays that journal before a new submission or reading. Identical service key and payload recover the receipt after a lost response; changed payload under that key conflicts. SQLite transactions serialize calls on one local database, including the tested local processes. Each new database gets a random synthetic board identity and a content-hashed synthetic profile persisted in its metadata; responses expose the profile hash. Copying a database or explicitly assigning the same board to independent databases can still create competing writers; this says nothing about network filesystems, distributed writers or global transactions.

The caller value is a configured local identity label, checked for equality with the configured scope and with the act's recorder. It is not authentication. Anyone who can invoke the process or access the database can supply the label; database file permissions and this local trust model are not a multi-user security boundary. Do not use for sensitive or production data.

## Experimental bridge record

| Field | Lab choice and limits |
|---|---|
| Meaning | Record an attributed application observation or original-question artifact; not assert an answer, enact a decision or perform external work. |
| Form | Existing generic purpose kind act; verb JOURNAL c66, reported stratum, instant phase; no new QUESTION purpose kind. |
| Roles | subject = supplied caller; object = sha256 artifact reference; source = supplied claimant/source; owner = synthetic board owner; m = digest value. No k is supplied. |
| Derivation | F=1, S=0, M=0, O=0, relation is, D=0; declared O=0 and board owner role explicit. No other owner configuration is implied. |
| Authority | The generic reported act is record-only in this path. It creates no grant or book posting. Access to the lab interface is separate and is only a local trust label in this prototype. |
| Data and loss | Original bytes live outside the act in the SQLite artifact table; m carries the bare 64-digit digest expected by this kernel and data carries the algorithm, application form and request key. No normalization of original bytes. Human/domain semantics are an application annotation, not a declared new Stream purpose kind. |
| Identity | The submitted Stream act digest, artifact SHA-256 and scoped service request key are distinct. The request key is bound in act data to distinguish otherwise identical submissions. |
| Known mismatch | The adopted spec requires algorithm-tagged typed digests and record-only exit after clause 7. The reference kernel accepts bare digest values and checks time before its record-only exit. A reproducible bounded-board probe advances an authorized anchor and then returns 705 for a reported act; the adopted clause-7 exit would precede that check. A tagged digest string is refused 710 by this kernel. A fixed open-horizon lab fixture does not resolve those differences. The lab genesis declares a content-hashed synthetic profile with no added rules, but that is not an adopted application profile, production persistence format or certified Reader. |
| Evidence | Targeted reference-kernel positive and malformed role/digest/stratum/O vectors; service tests for exact bytes, provenance, retries, refusal, local concurrent calls and replay. See tests. These test one mapping under a pinned lab kernel only. |

The mapping must not be advertised as a complete spec-conformant question or activity purpose bridge. Before production, reconcile typed digest representation, profile and purpose census, exact role semantics, source and caller authentication, authorization, and refusal precedence; run separately derived clause-asserting conformance vectors against a qualified Reader/Writer. The prototype intentionally does not bypass a refusal or substitute its own legality verdict.

## Running the lab

Requires Python 3.11 and the exact reference-pack kernel matching SHA-256 18900846eb96242358f68cd9145b647b7a445a7bc878bbda5b9e03e02cce1f6c. Obtain it from Stream's independently maintained reference pack at revision ddc065509a083446414c2e104a5d0e4613fac172. Set a local variable KERNEL to that file; set DB to a **new disposable local path outside the repository**. The module verifies the source hash before loading it. Loading Python source executes it; pinning is not a general sandbox or signature system.

Example request through the structured interface (original bytes are base64):

```sh
printf '%s' '{"caller":"local","request_key":"question-1","source":"person:author","original_base64":"V2h5Pw=="}' | python3 -m assemble --db "$DB" --kernel "$KERNEL" questions capture
printf '%s' '{"caller":"local"}' | python3 -m assemble --db "$DB" --kernel "$KERNEL" questions list
```

The same interface accepts logger capture/list. Inspect takes caller and a returned record digest and returns original_base64. describe accepts an empty JSON object. This interface is an initial lab client, not Bonjour's final CLI grammar.

To run tests, set ASSEMBLE_REFERENCE_KERNEL to the verified kernel path and use python3 -m unittest discover -s tests -v. Tests skip when the reference is absent; a run with skipped tests does not prove integration. The original reference-pack tests are separate and are not asserted to have passed here.

## Failure and recovery boundaries

The database commits the accepted event, retained bytes and request receipt together. SQLite transactions are expected to roll back uncommitted effects; the tests simulate an exception before commit and a lost response after commit. Repeating the exact request recovers the committed receipt. Power-loss and filesystem fault behavior have not been tested. Independent external effects are not part of this transaction. The code replays and checks the stored act and history digests for consistency, but a local attacker who can replace the database can rewrite both: these checks are not tamper-evident seals. Replay currently costs O(history) per request, no snapshots or benchmarks are claimed. The kernel's refusal clause is a human-readable field, not a reliable numeric clause API; the adapter returns exactly what it receives rather than guessing one.

No implementation exists here for production identity, multi-tenant isolation, actor attestation, board creation outside the synthetic fixture, profile inheritance, anchors or clock reversal, expiry, effect adapters, durable cross-host Writer election, Views, Lens metrics, citation-based question relationships or garbage collection. Logging actual business data, remote publication and migrations require additional design and qualification.

## Additional reference check

The four secondary-position test methods distributed in the reference pack were run against its manifest-verified kernel in a reconstructed temporary package: four passed, including the test loop over all 32 positions. This is narrower than the complete independent conformance audit and does not resolve the reference pack’s stale, contradictory statements or its named residual waivers.
