> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# MAKE isolated Bay and edition qualification

Date: 2026-11-20

## Result

The existing MAKE `BayEditionTests.test_released_join_stages_to_a_verified_bay_and_builds_an_edition`
passed once when run with its review workspace replaced by fully synthetic data.
The run exercised the real pipeline through synthetic Dispatch, return, digest,
Join review, release, isolated stage, stage verification, replay, and edition
build. The edition correctly selected zero items and withheld the fixture event
as ineligible; the generated edition passed its native check.

The test was isolated from repository research data by replacing
`BayEditionTests._workspace` with a scratch builder that writes only
`tests.test_smoke.SEED_FILES` (invented entity IDs and `.example` URLs) and
empty CSV headers for the news inputs. Empty disposable inbox and reviewed
directories were used. The synthetic event stayed ineligible, so the rendered
edition had zero selected items. Regional configuration used by the existing
eligibility path was read from the checkout; no research records or historical
test corpus were copied into the workspace. No MAKE files or services changed.

The scratch harness is
`/example/home/main-disk-work/scratch/make-bay-join-package-qualification/synthetic_bay_edition.py`
(SHA-256 `73d9d6a72875c74fca9b02db41d18f03d408f3dfd42f2297ffb10f019856e16b`);
its compact result is `run.log` (SHA-256
`1074ca634a1278eda76e927e0b7093465ce27d65e17300133ffeb53006ddba80`). The
run used MAKE commit `55f6a3d305e61fdd0d3d3ffe01ea8480ce7d0a58`. In a separate
run at the same source revision, five pure synthetic tests passed across
`tests.test_bay_events` and `tests.test_issue_package_projection`.

## What this establishes

- The legacy isolated-Bay staging path verifies the Join receipt, replays a
  repeated stage request without creating a second staged Bay, and builds a
  verifiable edition from only synthetic fixture records.
- The current event and projection tests separately cover event hash-chain
  integrity, idempotent replay, failed-operation/retry telemetry, issue-item
  decision validation, duplicate candidate handling, and narrative authority
  wording.

## Limits and next work

This does **not** qualify a common shared Bay containing both accepted and
pending Joins, membership and review-observation events, hash-bound issue-item
decisions through package generation and rebuild, successful-operation timing,
proposal adjustment or rerun lineage, or cross-Join editorial composition.
The isolated-stage test predates shared-Bay membership and does not exercise
the issue-package service. The projection tests stub candidate selection and
rendering. A separate synthetic integration harness is still needed to join
these contracts without copying or reading historical research records.

No UI, publication, store promotion, live service, push, or deployment was
involved.
