> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Regional news routing

MAKE routes native frozen Dispatches through independently installed worker,
Join, Publish and Mach commands. `assembly route` is a process adapter; it does
not grant record approval or replace native IDs.

## Enroll this machine

Install exact reviewed source revisions through Autos first. Configure external
worker and Join artifact roots. Then preview and apply the connection file:

```sh
assembly route configure --machine MACHINE --out "$HOME/.config/assembly/services.json"
assembly route configure --machine MACHINE --out "$HOME/.config/assembly/services.json" --apply
```

Only audited Example Host A enrollment adds `--native-writer`. Other machines execute
assigned packets and return artifacts. Do not synchronize live native stores or
journals between writers. Native record-root selection stays external.

## Dispatch and execution

Create/finalize the Preparation Bundle with native MAKE commands; use the
regional-news inquiry compiler to supply domain questions, recipe and time plan.
Inspect the frozen Dispatch before routing. Substitute its actual native ID:

```sh
assembly route prepare DP-ID --tool codex --machine MACHINE --out ARTIFACTS/route
assembly route prepare DP-ID --tool codex --machine MACHINE --out ARTIFACTS/route --apply
```

Transport the frozen assignment through Inbox. On its assigned machine adopt
it into a separate local working directory, rebinding installed command paths:

```sh
assembly route adopt INBOX/assignment --out ARTIFACTS/local-route
assembly route adopt INBOX/assignment --out ARTIFACTS/local-route --apply
assembly route start ARTIFACTS/local-route
assembly route start ARTIFACTS/local-route --apply
```

The applied start creates an actual Mach run and stops at its native before-run
approval. Inspect/approve that actual Mach ID through Mach. The generated brief
is written by MAKE's native handoff writer; it instructs the selected executor
to reserve before actions, checkpoint honest coverage, seal the harness report
and create a worker arrival. No approval is inferred from an assignment.
An ambiguous Mach submission must be reconciled before retrying.

## Current native execution approval

`mach-receipt.json` is an immutable submission receipt. Its initial
`waiting-approval` status remains historical after Mach approves and starts the
run. Never rewrite it manually or use that cached status as current authority.

Newly generated worker briefs first run `assembly route approval LOCAL_WORK_FOLDER`.
This read-only check calls the configured Mach status interface for the actual
receipt ID, verifies the route/executor/machine/work-folder/brief bindings, and
requires an active running native record with a recorded before-run approval.
Use its exact returned `approval_text` for harness initialization. The command
refuses waiting, terminal and mismatched runs; it grants no review or Join authority.

A completed run that performed no research must be preserved. After installing
the corrected MAKE, adopt the original frozen packet into a fresh local folder,
start a new actual Mach run and honor that run's own before-run gate. Existing
frozen assignments and native IDs are not rewritten. This is a current native
observation, not a distributed execution lease or cancellation protocol.

## Return, review and Join on Example Host A

Transfer the sealed arrival folder back through Inbox. Keep its files and paths
intact. Example Host A receives it against the original local routing packet:

```sh
assembly route receive ARTIFACTS/original-route --return-from INBOX/arrival/result.json
assembly route receive ARTIFACTS/original-route --return-from INBOX/arrival/result.json --apply
```

Native Dispatch identity, input hashes and typed sealed-return validation run
before the returned bytes are copied. Inspect and review the resulting digest
with native MAKE commands. Stage packet candidates with `join-service packet
stage`; complete granular record/evidence reviews in that isolated workspace.
Digest acceptance and record decisions are separate human actions.

```sh
assembly route propose ARTIFACTS/original-route --digest DG-ID --review-root REVIEW
assembly route propose ARTIFACTS/original-route --digest DG-ID --review-root REVIEW --apply
```

Inspect the resulting native Join and record an explicit exact-proposal review.
Only then use `assembly route stage ... --join JN-ID`, preview then `--apply`.
This creates an isolated authorized bay; production promotion is separate.

```sh
assembly route edition ARTIFACTS/original-route --region REGION-ID --issue 2
assembly route edition ARTIFACTS/original-route --region REGION-ID --issue 2 --apply
```

Join verifies/exports the bay; Publish renders unpublished drafts. No sending,
public hosting or release is implied. An empty, honestly limited edition is
valid and proves no research completeness.

Optional `route observe --operations-connections FILE` imports returned
observations into an explicitly scoped WW installation as reconstructed data
with the actual selected actor. It creates no historical timers. Historical
config-bound runs and personal profiles are not re-enrolled.

The current MAKE executable remains `assembly` pending an owner-selected name.
GNU Make is unaffected. Worker/Join currently share source repository provenance
but have separate releases, entrypoints and runtime configurations.
