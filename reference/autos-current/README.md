> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../docs/IMPORT-POLICY.md).

# Autos

Autos integrates systems made of versioned repository **organs**. A system manifest maps each organ's role, exact Git commit, installation prerequisites and runtime relationships. Autos previews an installation, clones pinned sources, restores the declared data, generates host-local connections and checks the resulting workspace. Native services keep ownership of their records and approvals.

The first packaged system is **Example Organization**: ABC, MAKE, WORK, the Style B operator site, Workwarrior Operations, Publish, Mach and the private service-data snapshot. Style B is the only operator-site organ in the default system; MAKE's News Researcher and Join ship with MAKE, and older interface variants remain outside this install. Python 3.11+ and Git are sufficient for core installation; credentials and toolchain installs are not copied from another computer. GitHub authentication must already permit the listed private repositories.

## Muse pickup

Clone the default branch after the approved foundation merge:

```sh
git clone https://example.invalid/source/autos.git
cd autos
python3 bin/autos systems
python3 bin/autos map example-region-assembly
python3 bin/autos plan example-region-assembly --destination "$HOME/example-region-assembly" --out /tmp/assembly-install.json
```

Inspect the printed organ list and copy the returned `plan_sha256`:

```sh
python3 bin/autos install --plan /tmp/assembly-install.json --plan-sha256 HASH --apply
python3 bin/autos doctor --workspace "$HOME/example-region-assembly" --native
python3 bin/autos run --workspace "$HOME/example-region-assembly" abc -- --json architecture
python3 bin/autos run --workspace "$HOME/example-region-assembly" make -- list question
python3 bin/autos run --workspace "$HOME/example-region-assembly" operations -- audit
```

HTTPS is the default. Pass `--transport ssh` during planning when GitHub access uses SSH. Every source is checked out at an exact detached commit. Re-running the same approved plan resumes a partial installation; changed or unrecognized checkouts are retained and refused, never reset. Installation does not start services or scans.

The operator site is write-capable, so explicitly acknowledge isolated use:

```sh
python3 bin/autos run --workspace "$HOME/example-region-assembly" --allow-writes site -- --port 8772
```

Then open http://127.0.0.1:8772. The native owner rules and exact review gates still apply. Prefer read-only replica inspection until a single-writer transition or a separate organization instance is arranged. Restoring IDs does not make concurrent native issuers safe.

## Data and runtime

`organs/` contains pinned Git sources. `runtime/data/` restores the private snapshot. `config/` contains generated connections, and `runtime/config/path-map.json` resolves historic absolute artifact references without changing sealed JSON or its hashes. Readable company intel also lives in the data organ's `views/` folder. Production and the approved isolated Join bay remain separate.

A derived `runtime/ww` profile relocates task/time/journal paths while retaining the original profile in the snapshot. Its tools need bash, Taskwarrior, Timewarrior and jrnl installed separately. `config/operations.json` is prepared for **new** run enrollment, not replay of historical config-bound telemetry. The current harness still attributes source observations to `agent:codex`; generalizing that producer attribution is a required follow-up before enrolling Muse's live research. Historical timers are never fabricated or replayed.

This snapshot is a checkpoint, not continuous multi-host synchronization. New reviewed checkpoints update data and manifest pins. Autos does not merge SQLite databases, grant research approval, send newsletters, or replace service CLIs. `--allow-writes` only acknowledges isolated local use.

## Universal manifests

Pass a manifest file instead of a packaged system name. Source-only systems need `contract`, `id`, and `organs`; each organ requires `id`, GitHub `repository`, and exact `commit`. Optional `requires` forms an acyclic install graph. `connections` describes runtime flows and may contain cycles. The versioned Example Region adapter adds native data restoration and generated commands. New domain adapters should be explicit and separately tested. No arbitrary install hooks or shell fragments are executed from manifests.

```sh
python3 -m unittest discover -s tests
```

Development: LEGACY-367. Never commit credentials or runtime user data into this source repo.

## Verified checkpoint

On 2026-11-05 a fresh GitHub installation restored 7,314 files and passed 20 bounded current-workflow checks while original source/data roots were hidden from reads and filesystem metadata calls. The approved JN-0001 receipt, 160-entity/18-development isolated bay, all four current digest/Dispatch pairs and four sealed harness reports verified. Derived WW exports contained 29 task records and 25 completed timing intervals. Style B served `/` and `/healthz` with HTTP 200 under the same isolation. See `docs/qualification-2026-11-05.json`.

To repeat that bounded original-root isolation probe against a restored installation:

```sh
python3 scripts/qualify.py --workspace "$HOME/example-region-assembly"
```

This proves the named workflow, not every legacy artifact, external service or unrelated Example Organization project. The qualification guard is a test fixture, not a security sandbox for arbitrary code.

For parallel machines, read [distributed scan boundaries](docs/distributed-scan-boundary.md): use distinct centrally issued Dispatches, unique worker output paths/branches and one native integration writer. Independent bays do not automatically merge native IDs, databases or stale Join proposals.

For a ready-to-paste agent assignment, see Muse pickup (`source reference: docs/muse-handoff.md`). Foundation source/data PRs were merged with merge commits, preserving the exact pinned source commits and reference branches.

## Independent installed tools

`autos deploy` previews and installs exact source code releases outside Git checkouts.
See installed tools (`source reference: docs/installed-tools.md`). News Researcher and Join are independently
packaged; installation does not enroll a native writer, executor or WW profile.

Current MAKE source includes News Researcher and Join; no separate research repository is required by the Example Region adapter. WORK/Tasktivity and repository-owned registers are the authoritative task and decision records for Example Organization. Linear is optional integration only and is not required for planning, prioritization, coding, installation or operation. GitHub hosts repositories and is not the task-tracking authority. Historical verification applies only to its recorded revisions; no tests were run for the 2026-11-08 dissolution.
## Dispatch to another worker

Autos 0.2 automates the assignment handoff:

```sh
autos dispatch send JOB --to muse
# Review one preview and confirm; Autos prints the receiver's exact command.
```

The receiver runs that command to verify the complete assignment and initialize its harness. See [Dispatch transfer](docs/dispatch-transfer.md) for one-time central setup, named jobs, retries and the remaining manual return-collection boundary. Jobs retain MAKE's semantic preparation/review requirements; Autos handles the mechanics.

Operational commands use the independent installed Autos package. Development worktrees do not supply active launchers.
