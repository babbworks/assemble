> **Imported reference — working-file-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../docs/IMPORT-POLICY.md).

# Workwarrior services ↔ standalone core tools

**Status:** Review draft 0.1 · **Prepared:** 2026-11-21  
**Purpose:** Map Workwarrior service surfaces to the standalone tools they call, configure, or project. This is an operator-facing architecture index, not a second version authority. `config/dependencies.yaml` remains the source for supported versions and install strategy.

## 1. Reading this index

- **Core tool** means an independent application whose data/behavior Workwarrior
  coordinates: Taskwarrior, Timewarrior, JRNL, hledger, Bugwarrior, and GitHub
  CLI (`gh`). Python 3 and `jq` are runtime utilities, not task/accounting
  systems.
- **Calls** means the Workwarrior service invokes the command or API.
- **Configures** means Workwarrior prepares per-profile config or environment
  for the tool; it does not own the tool's underlying record semantics.
- **Projects** means a UI/API reads the tool's data; it should not be mistaken
  for a replacement store.
- **Observed** identifies code/docs found in the Workwarrior review branch
  `agent/builder/sync-bugwarrior-audit`. The branch remains uncommitted and
  unpublished. The source worktree is writable in this continuation; edits
  remain review-branch work and do not qualify an installed release.

## 2. Service-to-tool matrix

| Workwarrior service | Standalone tool(s) | Relationship / direction | Profile and authority boundary | Evidence / gaps |
|---|---|---|---|---|
| Task command surface (`ww task`, task service) | Taskwarrior (`task`) | Calls the native CLI for task CRUD, reports and exports | Taskwarrior owns tasks and its task data; Workwarrior selects the active profile's `TASKRC`/`TASKDATA` | `bin/ww`, task handlers, profile setup |
| Time command surface (`ww time` / `timew`) | Timewarrior (`timew`) | Calls native time tracking commands | TimeWarrior owns intervals and its profile-selected database | `bin/ww`, profile hooks, TimeWarrior config |
| Journals (`ww journal`) | JRNL (`jrnl`) | Calls JRNL for capture, search, export and journal configuration | JRNL owns journal entries; Workwarrior selects the profile config/data file | Journal handlers, `jrnl.yaml`, exports |
| Ledgers (`ww ledger`) | hledger | Calls hledger for journal validation, reports, balance/register, valuation and attention computations | hledger owns ledger semantics; Workwarrior selects named journal files and passes `-f`; do not treat `ledgers.yaml` as an hledger-native config | `config/dependencies.yaml`; ledger handler; `services/stream/attention.py`; floor guard |
| Issues import (`ww issues pull`) | Bugwarrior + Taskwarrior | External issue services → Taskwarrior, one-way | Bugwarrior config is profile-specific; Taskwarrior receives imported tasks. No write-back is implied. | Bugwarrior 2.1.0 is installed; current profile configs name `my_tasks` but do not define a provider target, so live import remains unverified. |
| GitHub two-way issue links (`ww issues enable-sync/pull/push/sync`) | GitHub CLI (`gh`), `jq`, Taskwarrior | Explicitly linked issue ↔ task; user-invoked sync operations | GitHub owns issue; Taskwarrior owns task; Workwarrior owns the link and profile-local sync baseline. Bugwarrior import does not itself enable this link. | Review-branch `services/custom/github-sync.sh`, `lib/github-api.sh`, `lib/taskwarrior-api.sh`; `gh`/`jq` are not in the current core dependency manifest. |
| Profile setup and resource selection | Taskwarrior, Timewarrior, JRNL, hledger; optional Bugwarrior | Creates/selects per-profile config and data paths; installs UDAs and hooks | Workwarrior owns profile configuration and selection; standalone tools own their records | `services/profile/`, `config/dependencies.yaml`; enumerate every generated default against each tool's documented config |
| Questions / capture handlers | Taskwarrior, Timewarrior, JRNL, hledger | Typed answers are routed to a tool-specific handler; some handlers create/update native records | Handler must preserve active-profile paths; a questionnaire is not the record authority | `services/questions/handlers/` |
| Find / cross-profile search | Taskwarrior, Timewarrior, JRNL, hledger | Reads native search/export formats; optional native search per type | Search result is a projection; each tool retains source authority | `services/find/README.md`, `services/find/find.py`; detail each tool's fallback and freshness behavior |
| Export | Taskwarrior, Timewarrior, JRNL, hledger | Reads tool data and emits interchange/report formats | Export is a derived artifact, not a second editable source | `services/README.md` describes all four; verify exact live paths/flags in `services/export/export.sh` |
| Browser service | Taskwarrior, Timewarrior, JRNL, hledger, plus Python 3 | Local HTTP API reads resources and issues bounded `ww` commands; UI projects tasks, time, journal and ledger | The browser is an interface; native tools/profile stores remain authoritative. Review authentication/loopback exposure separately. | `services/browser/README.md`, `server.py`; read/actions for issue sync need explicit operator-scope review |
| Stream | Taskwarrior, Timewarrior, JRNL, hledger, plus Python 3 | Adapters read native exports/events; hledger attention ranks ledger-backed values; journal sync is a separate adapter | Stream observations do not own or approve source records | `services/stream/lib/adapters.sh`, `attention.py`, `sync-to-journal.py`; verify whether any write adapter changes JRNL and records receipts |
| Taskwarrior server/sync (`ww servers`) | Taskwarrior (`task`, `task sync`); taskd server where configured | Runs Taskwarrior's native sync client against an explicitly selected server | Server endpoint/certificates and sync authority are separate from local Workwarrior profile state | `services/servers/servers.sh`; inventory remote taskd as an external service, not an embedded Workwarrior database |
| Extensions registry | Taskwarrior and Timewarrior extension ecosystem | Discovers/catalogues extensions; may install only via a separate explicit action | Registry metadata does not mean an extension is installed or trusted | `services/extensions/` |
| Operations | Python 3 + SQLite (Python standard library); may reference source-service IDs | Records assignments, attempts, events, receipts and source observations; it is not itself a Taskwarrior/TimeWarrior execution wrapper | Workwarrior Operations store/contract owns its records; service capability docs say it records execution evidence but does not execute commands | `services/operations/ww_ops/`; reconcile its relationship to company-wide Assemble Operations before claiming shared ownership |
| Community, groups, models, projects, network, visualization, custom | Mixed/internal; some invoke core tools | Internal registries and tools can call the above core services | These categories are not each a separate standalone record engine | Keep the detailed command-to-tool map in repo docs; this index focuses on cross-service core dependencies |

## 3. Core tool catalog and version authority

The current review-branch `config/dependencies.yaml` declares these tools:

| Tool | Manifest status | Version/install policy | Primary Workwarrior service(s) |
|---|---|---|---|
| Taskwarrior (`task`) | Required core tool | Minimum `2.6.0`, advisory, platform package | Task, profile, questions, find/export, browser, stream, servers |
| Timewarrior (`timew`) | Required core tool | Minimum `1.4.0`, advisory, platform package | Time, profile hook, questions, find/export, browser, stream |
| JRNL (`jrnl`) | Required core tool | Minimum `4.0`, advisory, pipx | Journal, profile, questions, find/export, browser, stream |
| hledger | Required core tool | Minimum `1.52`, hard floor; pinned static release `1.52.1` to `~/.local/bin`; apt/dnf/pacman are marked unsupported for this floor | Ledger, questions, find/export, browser, stream attention |
| Bugwarrior | Optional adapter | Minimum `1.8.0`, advisory, pipx | Issues inbound import only |
| Python 3 | Runtime | Minimum `3.9`, advisory, platform package | Browser, Operations, find, stream and other Python services |
| GitHub CLI (`gh`) | **Used but absent from manifest** | No version floor recorded in this manifest | Optional GitHub two-way issue adapter |
| `jq` | **Used but absent from manifest** | No version floor recorded in this manifest | GitHub two-way issue adapter and JSON processing |

The updater/install helpers also use platform utilities such as `curl`,
`sha256sum`, `tar`, `install`, and `mktemp`. Record availability or explicitly
declare these as host prerequisites where required; do not mistake them for
Workwarrior domain services.

## 4. Current host observations (2026-11-21)

| Item | Observation | Implication |
|---|---|---|
| Before update | `/usr/local/bin/hledger`, version `1.50.2`; no `~/.local/bin/hledger` | Below the Workwarrior hard floor of `1.52`; do not trust valuation/unit-conversion outputs from the old command. |
| After update | `/example/home/.local/bin/hledger`, version `1.52.1`; shell resolves this path before `/usr/local/bin` | The active command now meets the hard floor. The older `/usr/local/bin/hledger` remains installed but is shadowed in this shell's PATH. |
| PATH order | `/example/home/.local/bin` precedes `/usr/local/bin` | After an authorized install to the declared target, shell resolution should select it; verify explicitly. |
| Workwarrior installation | `~/.local/bin/ww` delegates to `~/.local/opt/workwarrior/current/bin/ww`; current release link is `releases/683e5c439fb7` | Do tool installation through the installed, versioned service, not a development checkout. |
| Tool install implementation | Installed Workwarrior's `ww deps install hledger` used the manifest-driven static installer; it selected Linux x64, verified the pinned archive SHA-256, installed the binary, verified the installed version and refreshed dependency state. The manifest hash matched the review branch and installed release (`10ee6072…`). | The supported update path ran successfully. Tool state at `~/ww/.state/deps.json` now records hledger `1.52.1`, min `1.52`, status `ok`, path `/example/home/.local/bin/hledger`. |
| Installed binary digest | `sha256 93ca480e5c6dc2abd7521518564a429aecce483f174172e917c1f2c1d7b3274f` | Records the installed executable bytes for this host; the upstream archive is separately pinned by the manifest SHA-256. |
| Focused compatibility checks | Review-branch `test-hledger-floor.bats`: 17/17 passed. Review-branch `run-valuation-tests.sh` against `/example/home/.local/bin/hledger`: 12/12 passed. | Confirms version-floor wiring and the tested valuation/attention behaviors against the installed binary. It is not a full project regression run. |
| Storage | `/example/workspace/work` is writable in this continuation; `/example/home` is writable | Review-branch source edits and docs integration are now possible. The branch remains uncommitted. |
| Other runtime tools | `gh 2.23.0`; Taskwarrior `3.4.1`; Bugwarrior `2.1.0` | Capture as local observations, not supported-version policy. Bugwarrior is installed, but all three profile configs only name `my_tasks` and lack its provider section. The local `gh` token is invalid, preventing live GitHub verification until reauthentication. |

## 5. Required reconciliation before adoption

1. Decide whether `gh` and `jq` become first-class entries in
   `config/dependencies.yaml` (minimum versions, install strategies, optional
   feature relation), or remain separately documented host prerequisites.
2. Confirm whether Taskwarrior, Timewarrior, JRNL and hledger are all truly
   required at install time or only required when their corresponding services
   are used; the manifest currently calls each a core dependency.
3. Reconcile docs and runtime: enumerate each service command, exact binary,
   version check, config path, data path, profile isolation, read/write scope,
   failure behavior and optionality.
4. Mark external providers separately from local executables: GitHub account,
   repository permissions, GitLab/Jira/etc., taskd, model providers and secret
   references each have their own identity and policy.
5. Preserve standalone-tool ownership: Workwarrior coordinates them; it should
   not silently duplicate Taskwarrior, TimeWarrior, JRNL, or hledger semantics.

## 6. Deferred verification plan

Completed on this host after the user resumed the deferred work:

1. `ww deps install hledger` installed the manifest-pinned Linux x64 `1.52.1`
   build after network access was approved; apt was not used.
2. `command -v hledger` resolves to `/example/home/.local/bin/hledger`; version is
   `1.52.1`; the Workwarrior dependency stamp reports `ok`.
3. The review-branch valuation harness passed `12/12`; the review-branch
   hledger-floor Bats suite passed `17/17`.

Still outstanding:

4. Finish the broader Workwarrior project regression run under this corrected
   dependency baseline, and keep unrelated/flaky failures distinct from
   hledger compatibility.
5. Review the new project-side service-tool index and its docs navigation;
   they are now present in the review branch at `docs/overviews/core-tool-index.md`,
   linked from `docs/overviews/INDEX.md` and the technical reference site.

This file remains a draft index, not a merged Workwarrior repository artifact.
The earlier host/test snapshots above are historical; section 7 records the
latest continuation evidence and remaining verification gaps.

## 7. Sync verification update (2026-11-21)

Focused review-branch checks passed **140/140** assertions across GitHub sync,
sync state, Bugwarrior routing, integration-runner safety, dependency state,
ledger CLI and hledger-floor suites against hledger 1.52.1. An additional
runner-isolation test and fail-closed strategy checks are included. The
unrestricted full regression gate reported **57 failures, matching the 57-name
baseline exactly** with no new failures.

An independent review led to fixes for several issues and identified remaining
verification/design work:

- Mapped-UDA projections, closure-reason change detection, timestamp parse
  errors and stable comment-ID tracking now have branch-local fixes and mocked
  regression coverage. The installed `gh 2.23.0` rejects `stateReason` in
  `gh issue view --json`; the branch now obtains it through `gh api` and needs
  a post-change live run.
- The sync engine implements last-write-wins only. A prior config validator
  accepted `github_wins`, `task_wins` and `manual` even though the engine ignored
  them; the review branch now rejects unsupported strategies instead of silently
  using last-write-wins, even when broad config validation is disabled. The docs
  describe that this chooses one whole direction and can discard independent
  edits on the other side.
- Legacy comment migration has a synthetic 102-comment, two-page fixture. Live
  ordering against an old count-only baseline remains unverified. The baseline
  also does not fingerprint mapping configuration; changing mappings can
  reinterpret prior state, and body/label UDA overlap needs a defined rule.
- Bugwarrior 2.1.0 is installed. Its live provider field mapping and import
  behavior remain unverified because no source-specific profile config was
  found. The owner must select an external relation/source and credentials
  before a live one-way import can be representative.
- The branch's sync failure handling preserves baselines on failed operations,
  but an Operator-facing durable review queue is not established by this code.
  Console diagnostics and `errors.log` are not yet a complete per-effect,
  retryable operation ledger.

The full regression gate and live integration are separate checks. The
repository integration and navigation changes are now in the review branch.

### Regression-gate diagnostic

The prior baseline-aware run completed under the restricted sandbox with 82
failing test names versus 57 in the checked-in baseline (25 additional names).
Those 25 split into:

- **17 browser tests** requiring a local socket bind. They failed with
  `Operation not permitted`; they need an elevated rerun to determine the real
  application result.
- **8 ledger/hledger CLI tests** whose dependency-state guard wrote into source
  `WW_BASE` rather than instance `WORKWARRIOR_BASE`. The review branch now
  prefers instance state and has a regression test; rerun the broader gate to
  confirm whether these failures are resolved.

The prior full gate was not green overall. Its 57 baseline failures remained;
the 25 additional names were attributed to sandbox socket limits and source
state placement. No baseline entries were changed to hide them.

### Bugwarrior installation and live-test readiness

The official Bugwarrior docs describe a Python/Taskwarrior client configured
with one or more named targets. The GitHub target requires explicit account,
repository/user and authentication settings; the configuration documentation
also describes secret management, with keyring support as an optional extra.
The current host has Bugwarrior 2.1.0 installed (`ww deps check` confirms it),
but the three installed profile configs only declare `[general] targets=my_tasks`
and do not define the corresponding provider section. Install alone does not
establish operator-specific source scope, field mapping or credential handling.

Safe live-test prerequisites are therefore: use Workwarrior's isolated
dependency installer; create a dedicated disposable Taskwarrior profile; make
the GitHub source read-only and scope it to the known disposable repository;
store credentials via the supported secret mechanism; then verify only
Taskwarrior-local imported records were created and that no write-back occurred.
No live import has been performed in this continuation: the current profile
config is incomplete, source/relation scope and credential policy are
operator-specific, and the current GitHub CLI token is invalid.

Reference: [Bugwarrior installation](https://bugwarrior.readthedocs.io/en/stable/getting.html),
[configuration](https://bugwarrior.readthedocs.io/en/stable/common_configuration.html),
and [GitHub service settings](https://bugwarrior.readthedocs.io/en/latest/services/github.html).
