> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../../docs/IMPORT-POLICY.md).

## TASK-OPS-002: Expose Operations through an independent command

Goal:                 Make the existing scoped Operations service directly callable without routing through the Workwarrior `ww` dispatcher, while preserving `ww operations` compatibility.

Acceptance criteria:  1. `bin/operations-service capabilities` invokes the existing Operations CLI directly and succeeds without an active Workwarrior profile.
                      2. The direct command uses the same explicit `--store`, scope, plan/apply and receipt behavior as the existing CLI.
                      3. `ww operations` remains compatible by forwarding to the standalone service; it owns no alternate store or implementation.
                      4. WORK owns the service contract and implementation; Workwarrior documents its forwarding boundary and optional projections.
                      5. `services/packages.json` declares the exact code-only Operations package for independent Autos deployment.
                      6. Finish accepts `succeeded`, `partial`, `no_change`, `failed`, `interrupted`, and `returned`; returns retain the selected outcome.
                      7. Assignments may pin a Tasktivity task revision; finish may retain a disposition recommendation against that exact reference.
                      8. `link-task` adds a Tasktivity create receipt to an unlinked assignment through Operations plan/apply.
                      9. `task-create-request` and `handoff-ack` expose a separate Operations outbox and receipt record for the sync caller.
                      10. No profile data, store, running installation, remote repository or production service is changed.
                      11. Store initialization and every later open reject a resolved store root inside a Git checkout, including linked worktrees.

Write scope:          bin/operations-service
                      services/operations/cli.py
                      services/operations/ww_ops/store.py
                      services/operations/ww_ops/contracts.py
                      services/operations/ww_ops/service.py
                      services/README.md
                      dev/schemas/operations-v1.md
                      services/packages.json
                      dev/tasks/cards/TASK-OPS-002.md
                      dev/TASKS.md
                      dev/tasks/INDEX.md (generated only)

Tests required:       `bin/operations-service capabilities`
                      `python3 -m unittest discover -s dev/tests -p 'test_*operations.py'`
                      `bats dev/tests/test-operations.bats`

Rollback:             Remove `bin/operations-service`; revert only the scoped documentation edits; retain this card as a closed/rolled-back record and regenerate `dev/tasks/INDEX.md`.

Fragility:            The Operations store remains schema v1 with generic records; no schema migration is added. Cross-store delivery is eventually consistent and depends on rerunning the explicit WORK sync command. `bin/ww` remains serialized and out of scope.

Risk notes:           (Orchestrator) The existing `services/operations/operations.sh` and `cli.py` already run without the `ww` dispatcher; the stable top-level entry point and exact code-only package declaration are now maintained by WORK.
                      (Builder pre-flight) Direct execution must resolve its repository-relative source path from any current directory. Do not read ambient profile state or change the existing `ww operations` route. Rollback removes only the new entry point and documentation.
                      (Qualification) The exact transferred Operations revision passed 23 service tests and 27 ingest/timing/lens tests in a main-disk scratch export. Three direct executable/help BATS checks and two Workwarrior forwarding BATS checks passed in scratch. No live records or installed services were used.

Status:               complete (history-preserving transfer accepted locally on 2026-11-22; Workwarrior retains a compatibility forwarder; Autos source pin and recipe reconciliation are recorded in the transfer receipt)
Taskwarrior:          WORK task `operations-service-boundary` is canonical; no Workwarrior runtime task created.
