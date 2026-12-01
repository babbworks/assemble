> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# MAKE shared-Bay proposal-hash binding defect

Date: 2026-11-20

## Reproduction

At MAKE source commit `55f6a3d305e61fdd0d3d3ffe01ea8480ce7d0a58`, a scratch
integration run created a normal synthetic accepted Join through the current
question → Dispatch → return → digest → Join proposal/review/release APIs,
then called `bay_events.membership_plan` to attach it to a native synthetic
Bay. The call fails before it can produce a membership event:

```text
ValueError: Join proposal hash does not match its verified manifest
```

The exact scratch harness is `shared_bay_package.py` (SHA-256
`b558b1c91336e566ab26d3d877d25ebff4af3b163815165ccea01677d2e65c5b`); its
failure trace is `shared_bay_run.log` (SHA-256
`003551032b6a758e39c8c4888241d79e257406b885d5abe189a432f46ba3d209`).

The harness used invented values from `tests.test_smoke.SEED_FILES`, empty
synthetic research tables, `.example` URLs and a disposable temporary root.
It did not copy or inspect historical research rows. The scratch harness and
trace are under
`/example/home/main-disk-work/scratch/make-bay-join-package-qualification/`.

## Cause

`assembly.pipeline.bound` returns `(record, checked_manifest)`. The `checked`
call verifies the bytes at `record.fields.manifest` against
`record.fields.sha256`, then returns the JSON object stored in those bytes.
`pipeline.propose_join` stores the SHA-256 in the native Join record, not as a
self-referential top-level property inside that manifest. The observed
synthetic manifest therefore has no `sha256` property.

`assembly.bay_events._join_context` nevertheless compares the native field to
`proposal.get('sha256')` at lines 48–50. Since normal manifests do not carry
that property, initial attachment fails. The same context helper is used by
membership/review observation and the issue-package path, so this prevents the
shared-Bay lifecycle from operating on ordinary pipeline-created Joins.

Source file hashes at the reproduction commit:

- `assembly/bay_events.py`: `a1862a7bcb99d676b33d9930a92b72c689075b881224eb8d3905b339a033f5e5`
- `assembly/pipeline.py`: `3e485f3746b5208417ad527dff8e5fe83793ff0eb6cd786a7c50dda9c8dd6701`

## Narrow candidate repair

The already successful `pipeline.bound` check establishes that the manifest
bytes match the native `fields.sha256`. The Bay helper should rely on that
verified binding rather than require a digest inside the manifest. Before
editing, review whether the redundant comparison should be removed or replaced
with an explicit recomputation from the exact manifest bytes, then add a
synthetic regression that creates a native proposal and attaches it through
the public Bay membership API.

**Historical checkpoint, superseded by the owner tracking decision of
2026-11-21:** this was treated as MAKE runtime work gated by an NA Research
Systems Linear issue. No MAKE source or test file was edited at that checkpoint.
The technical work is now tracked through WORK/Tasktivity and repo-owned
registers; Linear availability and issue quota are not prerequisites. The
qualification boundary recorded here remains relevant: isolated-Bay edition
evidence does not establish shared-Bay functionality.

## Resolution — 2026-11-20

At the time, the tracked issue was [LEGACY-357](https://example.invalid/private-tracker); this link is historical context, not an active gate.
MAKE commit `49dd71d` removes the invalid assumption that the proposal JSON
contains its own hash. `pipeline.bound()` already verifies the manifest bytes
against the native Join record; Bay plans now carry that verified native hash.
The regression creates a normal synthetic accepted Join and Bay, plans and
applies `join.attached`, then plans `join.review-observed` with that same exact
proposal hash. MAKE commit `0bd09c0` fixes the downstream issue-package path to
consume the same verified hash and imports its record loader. A further
synthetic integration stages an accepted Join, generates the issue package,
records one exact item `include` decision, and rebuilds the package; the second
package carries the decision and includes the item in `newsletter.md`. Commit
`c6e9b5b` also applies pending membership and verifies the Bay projection still
marks that Join pending.

The Bay-specific set (`test_bay_edition`, `test_bay_events`, and
`test_issue_package_projection`) passes in scratch: 9 tests in 11.388 seconds.
The new integration uses invented test fixture values and a disposable store.

At the time of the first full scratch run, 128 tests ran and two other checks
failed: the digest-age expectation (10 vs 16 days) and the module-ownership
inventory (13 missing entries). The ownership manifest was completed in MAKE
commit `3b37898`; explicit date propagation in the digest was fixed in
`d33b8d3` under the existing LEGACY-180 digest issue. A combined scratch run of the
Bay edition/event/package projection, module ownership and complete digest
modules now passes all 14 tests. The full MAKE suite has not been rerun after
these fixes, so no full-suite pass is claimed.

Accepted and pending membership, native review observation, issue-package
generation, and item-decision rebuild now have synthetic evidence. Remaining
LEGACY-357 qualification is successful-operation timing, proposal adjustment/rerun
lineage and cross-Join composition. No live Bay, research record, service,
install, or publication was used.
