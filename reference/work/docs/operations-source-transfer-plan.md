> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Operations source ownership transfer plan

Status: complete on local source branches, 2026-11-22. WORK owns the filtered
history and package; Workwarrior retains only its compatibility forwarder; the
Autos recipe and source pins are updated locally. Nothing has been installed,
pushed or published. See the [transfer receipt](operations-transfer-receipt.md).

WORK owns the Operations Service contract, implementation and lifecycle.
Workwarrior retains only a compatibility forwarder; its full tool and future
projection adapter remain optional and separate. There is one maintained
Operations implementation.

## Audited source boundary

The approved transfer source is Workwarrior commit
`b6cee77dd3ff4917a7ec2c7bf2e8136fc7dc2e7e`, tree
`45a2a025a9db9c0c9c312b67362e0db594622149`, at HEAD of its clean local
main-disk checkout on `codex/na-367-abc-operations`, inspected 2026-11-22.
The owner approved the local, history-preserving transfer on 2026-11-22. Recent
commits add Mach process/turn/tool interval
projection, run-relative MAKE fetch monotonic boundaries, diagnostics for
unmatched finishes and clock regressions, and focused regression coverage.
Scratch qualification passed for Operations' store suite (23), Mach intake
recovery (4), source interval projection (3), source telemetry (6), and MAKE
fetch timing intake/projection (2). The full Workwarrior and BATS suites have
not been run at this exact revision; no provider or live fetch ran. The
maintained implementation is under:

- `services/operations/cli.py`
- `services/operations/ww_ops/`
- `bin/operations-service`
- package declaration in `services/packages.json`

Its Python service and BATS qualifications live in `dev/tests/test_operations.py`
and `dev/tests/test-operations.bats`; the service contract and adoption card
live under `dev/schemas/` and `dev/tasks/`. The implementation history includes
the pre-package integration at `9251819`, standalone package commit `682fb8f`,
validation fixes through `c8239cd`, source-conflict/Mach intake changes, and
current interval/fetch timing commits through `b6cee77`. Both
`services/operations/ww_ops/activity_ingest.py` and
`services/operations/ww_ops/fetch_activity_ingest.py` must be included in the
selected path manifest. The Mach and MAKE importers are synthetically
qualified at intake and projection boundaries; external provider/fetch capture,
live delivery and full-suite behavior remain unqualified. The exact current
service boundary also includes
`services/operations/ww_ops/source_observations.py` and
`services/operations/ww_ops/temporal.py`. Existing Workwarrior operations and
telemetry history also predates the standalone package, so copying current
files would discard relevant provenance.

The frozen implementation path set is exactly `bin/operations-service`,
`services/operations/cli.py`, `services/operations/operations.sh`, and all
tracked files under `services/operations/ww_ops/`. The service implementation
imports only Python standard-library modules and sibling `ww_ops` modules; it
does not import Workwarrior task, profile, or stream code. The transfer support
set includes `dev/tests/test_operations.py`,
`dev/tests/test_activity_ingest_recovery.py`,
`dev/tests/test_source_activity_projection.py`,
`dev/tests/test_source_telemetry.py`,
`dev/tests/test_fetch_activity_timing.py`, `dev/tests/test_lens_mathematics.py`,
`dev/tests/test-operations.bats`, `dev/schemas/operations-v1.md`, and
`dev/tasks/cards/TASK-OPS-002.md`, each mapped into WORK's own test/docs/task
layout rather than copied into the Workwarrior tree. `services/packages.json`
is intentionally excluded from the
filtered service history and must be reconciled in WORK against the pinned
package file list. The old Workwarrior `ww operations` command and any adapter
remain a separate follow-up path; they must call the installed Operations
contract and may not keep this implementation as a second service.

## Transfer sequence

1. Freeze the source checkpoint at an explicitly reviewed Workwarrior commit.
   Record its commit ID, tree hash, exact selected paths, and the latest
   qualification report. Do not run or alter a live Operations store.
2. Create a disposable local clone/branch under the main disk and extract only
   the approved service paths with a history-preserving Git path filter. Keep
   the code layout `services/operations/cli.py` and
   `services/operations/ww_ops/` unchanged; WORK has no conflicting Operations
   source path. Map all selected support tests and the service contract into
   WORK's test/docs/task layout as part of the reviewed path manifest. Reconcile
   `services/packages.json`
   separately because it is a shared component manifest, not an Operations-only
   file. Keep unrelated Workwarrior task, stream, profile and user-state
   histories out of the transfer.
3. Review the extracted commit graph and compare the final filtered tree against
   the frozen source tree. Check that `operations-service` entry points,
   package inventory, schemas, tests and source pins are complete. Record any
   path-mapping or commit-rewrite limitation in the transfer receipt.
4. Merge the extracted history into a dedicated WORK branch as one reviewed
   ownership-transfer change. Preserve IDs, protocol strings, SQLite schema,
   receipt keys, event hashes and external store paths. Run only synthetic
   qualification in scratch before accepting the transfer.
5. Remove the maintained Operations implementation from Workwarrior in the
   same coordinated source checkpoint. Keep only an optional adapter that
   consumes the installed `operations-service` contract and independently
   projects into Workwarrior. `ww operations` may remain as a compatibility
   command that forwards to that adapter; it must not own an alternate service
   store or duplicate core implementation.
6. Update `services/packages.json`, the WORK integration lock, Autos' source
   pin and the adoption docs only after both repositories agree on the exact
   transfer checkpoint. Do not install, enable schedules, migrate real stores,
   create a public repository, or push during the transfer.

## Acceptance receipt

The receipt records source and destination commit IDs, selected-path manifest
and hashes, parent/rewritten history mapping, per-commit selected-tree equality,
package/test inventory, store/schema compatibility, synthetic qualification,
local source pins and removal of the old maintained implementation. Existing
stores remain external and unchanged.

Q-OP-01 is closed by the owner's approval of this local transfer. The next
external step is a separately authorized source-repository copy/push after the
public scrub and review work. No public repository, remote branch, install,
schedule, live store or service was changed here.
