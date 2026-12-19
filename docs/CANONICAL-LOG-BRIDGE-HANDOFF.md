# Canonical-log and capture bridge: lab handoff

Status: experimental Priority 0 implementation, not Stream wire, profile or production conformance. The [machine-readable baseline](../baseline-manifest.json) names Assemble base, Stream revision, exact external kernel hash, serialization and history pins. No Stream files are modified or vendored. Staged HOLE-01..06 and decisions d-116..d-118 are not assumed adopted.

Assemble base: `794b96a0c071ac2dc22a5aea247a488df9bac628`. Implementation commit: `46124f222eff6808845a83d8f2d5cd7f6cc91023`. The branch tip also includes this handoff and tracking update.

## What is durable

The Writer uses one local directory beside its SQLite cache. `acts.log` is an append-only sequence of versioned Assemble lab frames. Frame zero contains the explicit synthetic GENESIS opening; subsequent frames contain the exact canonical JSON bytes emitted by the pinned reference kernel for each accepted act. Each frame includes a sequence, predecessor frame hash, act digest, pinned-kernel history digest, and a checksum-bearing `COMMIT` marker. An OS file lock serializes writers sharing that one local directory. Files are flushed with `fsync`; new directory entries are synced. A partial tail, missing required journal, broken marker, changed pin, sequence gap, invalid act schema, or replay mismatch fails closed. There is no automatic truncation or repair.

On every reading and submission, the Writer reconstructs GENESIS, re-judges the accepted acts through the exact pinned kernel, and compares act bytes, act digests and reference history digests. Rejected acts do not enter the accepted log. A separate append-only `attempts.log` retains scoped refusal receipts; a missing or damaged attempt log blocks operation. A committed accepted receipt is reconstructed from the act itself, so the accepted log remains authoritative even if SQLite is removed. If the process fails after material storage but before an act commits, the material may be an orphan. If an act commits but its response is lost, a matching retry recovers the accepted result after verifying and syncing the log. A write error returns `unknown`, not an invented verdict; a torn write requires explicit recovery and is not silently discarded. Crash tests simulate these boundaries, not a physical power failure.

This detects local corruption and inconsistent records, not an attacker who can rewrite the entire log and all hashes. Complete-frame truncation at the end and wholesale rewriting cannot be detected without an independently retained trusted checkpoint, seal or witness. Tests simulate interrupted writes and responses, not physical power loss, storage hardware faults or hostile multi-user access. SQLite is only a disposable projection: answers and retry decisions are derived from the logs. An unrecognized existing SQLite file is left untouched and the cache is labelled unavailable.

The framed format is **not** a final Stream wire format. It preserves the reference kernel's canonical JSON act bytes and records its specific history chain in `assemble/compatibility.py`. The pinned reference starts from its own empty digest and does not implement the adopted §10.1a history construction literally. Re-pin and migration must be explicit; an unknown pin fails closed. A single local filesystem lock is not a distributed-writer protocol.

## Materials and exactness

External bytes use a file-backed `sha256:<hex>` content-addressed store. The write path writes a temporary file, flushes and fsyncs it, renames it, and fsyncs its directory before proposing the act. Reads verify the digest. An orphan scanner lists unreferenced objects; it does not delete them. A digest alone does not cause the service to return material without a record in the configured local scope. The local caller label is not authentication, and the OS-level lab store is not an access-control boundary.

Inline is deliberately conservative: at most 1,024 bytes; strict UTF-8; exact UTF-8 re-encoding; NFC already satisfied; no CR, NUL or other disallowed control characters; and an explicit caller declaration of `public` sensitivity and `self` rights. The original bytes are reconstructed exactly from the typed text. Long, binary, noncanonical, private, unknown-rights or third-party content stays external without truncation. These are provisional lab rules, not an adopted Stream definition of canonical text or a privacy policy. Caller/source identifiers and metadata remain in the log; do not put secrets or real sensitive information in this lab.

The observable material states are `present-verified`, `missing`, `corrupt` and `unavailable`, each with its basis. `withheld`, `deleted` and `pending` are declared but **unmapped**: there is no authenticated policy decision, deletion receipt, or durable pending-operation evidence sufficient to report them honestly. In particular, an access error is not treated as proof of withholding or deletion.

## Bridge census

All entries below are lab design, not adopted purpose bridges. The only implemented capture uses the generic `act` kind and a reported instant. A service request is bounded and has a closed data schema; extra request, role, frame or act-data fields refuse. Application policy annotations are not consulted for Stream authority. The caller and the configured synthetic Stream principal are separately declared labels; neither is authenticated. The source claimant remains separate.

| Operation | Coordinate / phase / stratum | s, o, k, m and source | Grant and ingress | Data, loss, refusals and evidence |
|---|---|---|---|---|
| Capture: board-owner target | JOURNAL c66; instant; reported | s = explicitly configured lab Stream principal; o = tagged material reference; k omitted; m = typed text or reference-kernel digest; source and owner explicit. | Record-only kernel path; separately scoped local label, not authentication. | Closed application data binds request key/fingerprint, source policy, storage and artifact digest. The pinned kernel expects bare digest hex; algorithm is separately bound in data. Invalid inputs refuse locally; kernel verdict preserved. Targeted lab tests only. |
| Capture: other-owner target | NOTE c74; instant; reported | Same as above, with explicit `noted_owner`; F/S/M/O/relation/direction and owner derivation checked. | Same record-only and ingress limitations. | Same declared loss and evidence; English verb is not used as the mapping criterion. |
| Registered singular capture kind | **Unmapped** | `k` is omitted by the current generic is-row; it is not a many-valued list. | No implied grant. | A declared kind tree/profile and a tested bridge are still required. Do not interpret the application form annotation as an adopted kernel kind. |
| Relate / develop / review / spawn-return | **Unmapped** | Must cite the exact capture digest and specify the actual source of s/o/k/m. | Actual kernel grant, ingress and profile checks must be specified per act. | No invented verb or effect. |
| Facet assertion | **Unmapped candidate** | One facet per separate citing act, e.g. `k=topic, m=stream` or `k=service, m=questions`, only after kinds and m schema are declared. | Facets grant nothing and are not authority inputs unless a profile promotes them with vectors. | A supplied `facets` field currently refuses; retagging is not implemented. |
| Batch frame | **Unmapped candidate** | A parent may carry proposed facet submissions, expanded deterministically into separately judged acts. | Each expanded act retains its own checks and possible refusal. | No frame digest becomes act identity; expansion and partial-refusal behavior have not been implemented or verified. |

The reference kernel has a known record-only time-order discrepancy and refuses a prefixed typed digest value; this lab neither patches it nor calls these results adopted-spec conformance. `QUESTION` c83 is secondary-only and is never used as a capture verb. A failed attempt is separately labelled and is not an accepted Stream act. An unknown outcome after a torn write requires operator recovery, not automatic retry.

## Test status and S01–S14

Set `ASSEMBLE_REFERENCE_KERNEL` to the exact pinned file and run `python3 -m unittest discover -s tests -v`. At the supplied base, 18/18 tests passed. The current run passed **47/47 test methods** on Python 3.11 with the pinned kernel: 18 carried-forward cases, some adapted for the new storage boundary, and 29 additional cases. One passing case deliberately confirms the known reference/spec divergence; it is not a conformance pass. Tests skip without the kernel, and a skipped run is not an integration result.

| Scenario | Current evidence or gap |
|---|---|
| S01 capture | Generic record-only lab mapping and exact original tested; registered application kind and full adopted bridge remain unmapped. |
| S02 / S03 | Matching service retry and changed-payload conflict tested, including after SQLite deletion. |
| S04 / S05 | Reference kernel flagged no-op and unflagged 611 tested directly; service receipts are a separate mechanism. |
| S06 | Reference time-order divergence is reproduced; no conformance pass claimed. |
| S07 | Configured caller-label mismatch refuses locally; **authentication and production ingress authorization unimplemented**. |
| S08 | Missing/corrupt/unavailable material is labelled; no authenticated read policy. |
| S09 | Thread and local-process serialization for one directory tested; no network filesystem or distributed leader guarantee. |
| S10 | Lost local response after an act commit tested. External effects and their receipts are not implemented. |
| S11 | Writer preserves a controlled kernel refusal, records a durable attempt and does not append an accepted act; no external effect integration. |
| S12 | Exact original remains intact; development, relationships and review are unmapped. |
| S13 | Projection-to-authority handling is not implemented by this bridge; no claim. |
| S14 | QUESTION c83 is not used; secondary-position kernel vectors are outside this branch's service tests. |

Facet injection is rejected as an undeclared input; that is not evidence of implemented facet expansion, retag identity or profile-authority behavior. Genero routing is absent; no present-versus-absent equivalence is claimed. Power-failure durability, concurrent deletion of cache, production authentication, real data migration, multi-tenancy and external effects are out of scope.

## Re-pin checklist and decisions

1. Pin the new Stream spec, reference kernel and canonical profile bytes by immutable revision and hash; compare the adopted law, staged decisions and actual kernel behavior.
2. Specify a versioned act and history conversion or preserve old logs under their original pin. Never reinterpret old bytes under a new construction silently.
3. Resolve algorithm-tagged typed digest shape, the record-only clause order, registered kind definitions and the application-purpose bridge; obtain discriminating vectors.
4. Re-run old/new replay, refusal clause/code, split digest, cache rebuild and receipt recovery tests with denominators and explicit declared loss.
5. Decide trusted checkpoints, sensitivity/access/retention, material deletion and pending evidence, caller/principal authentication, facet ownership and board policy before production.

No profile or owner decision is adopted by this lab. The Stream repository remains untouched.
