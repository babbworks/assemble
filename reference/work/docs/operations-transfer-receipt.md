> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Operations Service ownership transfer receipt

Status: complete on local source branches, 2026-11-22. The transfer is not
installed, published, or pushed.

## Source and history

- Owner-approved source: Workwarrior `b6cee77dd3ff4917a7ec2c7bf2e8136fc7dc2e7e`
  with tree `45a2a025a9db9c0c9c312b67362e0db594622149`.
- The source branch had 203 commits. A disposable path-filtered clone retained
  31 Operations-related commits and pruned 172 unrelated commits.
- Filtered tip: `025bca25cddb5c39830e38a9d28bbeac8b9f5d40`, tree
  `a303878b1d621d04b25466516015f3ef699dced7`.
- Every retained commit was mapped to its source commit by author/committer
  metadata and message; selected path modes and blobs were compared at every
  mapped revision. The mapping and parent IDs are in
  [`operations-history-map.csv`](operations-history-map.csv), SHA-256
  `4986e25a8cc19e6bfd6804f4cc9c28a83461cdd4ec23b434e39b41733869629c`.
- Source files under `bin/operations-service` and `services/operations/` kept
  their paths. The schema moved from `dev/schemas/` to `docs/`; the seven
  Python tests moved from `dev/tests/` to `tests/`; the task card moved from
  `dev/tasks/cards/` to `tasks/cards/`. The BATS coverage was adapted to the
  WORK layout. Git records these as renames where content remained equivalent.

## Destination and package

- WORK branch: `codex/na-388-operations-transfer`.
- WORK package commit: `f1b0c46816a130b10f40069cffa8d1c28fea3f26`.
- Workwarrior cleanup commit: `b70e308c1e98553fad5d3ddcc98b0dca0a7bf141`.
  The maintained Operations implementation and package declaration were
  removed there. `ww operations` now forwards to the installed
  `operations-service`; it has no alternate Operations store.
- Operations is declared as an exact 14-file package in
  `services/packages.json` (manifest SHA-256
  `08bacf1078094885d55af52536a09a6e02d591cbfd09bf74e108653efe76cb8d`).
  Each package file's SHA-256 is listed below.
- WORK's integration lock and source environment map pin Operations at the
  WORK package commit and the optional Workwarrior forwarder at its cleanup
  commit. These are local source pins; remote reachability awaits the approved
  repository-copy/push work.

## Qualification

- Operations service suite: 23 tests passed in
  `/example/home/main-disk-work/scratch/operations-transfer-qualification/`.
- Intake, fetch timing, lens math and source projection suites: 27 tests passed
  in the same scratch export.
- Three direct executable/help BATS checks passed in that scratch export.
- Two Workwarrior compatibility-forwarder BATS checks passed in
  `/example/home/main-disk-work/scratch/workwarrior-operations-forwarder-3/`.
- No live provider, real Operations store, install, service schedule, or
  production record was used. The test fixtures stayed on the main disk and
  were not committed or released.
- Autos commit `9c8818778ccb5d5cbe56fd20b3b57e845afe8fcc` changes its code-only
  deploy recipe and runtime connection to source Operations from WORK. The
  Example Region manifest no longer treats Workwarrior's full repository as an
  install package. Static syntax and system-manifest validation passed. The
  Autos test suite and a real install were not run.

## Remaining boundary

Workwarrior stays optional and separately installed. Its full repository is
not included in the default Autos system because a code-only adapter package
has not been defined. The `ww operations` forwarder works when
`operations-service` is on `PATH`; Workwarrior resource/telemetry projection
and live correlation remain later integration work. No data-store migration or
Automated sync schedule was created.

## Operations package file hashes

| SHA-256 | Path |
|---|---|
| `2dc0fca13792b3c5703066361060683e467b12a9ce1b0463736a662d25678b06` | `bin/operations-service` |
| `e7fbb9f0d34cc71acaa5aee9efc11d6c310e2e34c2fc39e479745475d9f529fb` | `services/operations/cli.py` |
| `51ea2b2d700608957c3fd059fb0d3ef99c6bf9783da020d8ceab4d00326ab720` | `services/operations/operations.sh` |
| `238e79c11d7e6c865d548baa763750fca04012fab5a8e70e076fdb6a3021ec1c` | `services/operations/ww_ops/__init__.py` |
| `94111fd81124f579de7856bbc427a58fd38107a0aef7379f44164f10329ccf5b` | `services/operations/ww_ops/activity_ingest.py` |
| `facf55cc846d370204a59d69a1a01bbbf95249f54f0730932ea9802140f5a144` | `services/operations/ww_ops/audit.py` |
| `b39aca7f381b79d038bb183a829d0eba7c3174fce6f41a4956594b7680411509` | `services/operations/ww_ops/contracts.py` |
| `6120a1d4fcf11e594f6a26f09927458bf8664ebc767c545fc178845ce11d840e` | `services/operations/ww_ops/fetch_activity_ingest.py` |
| `5f41e1835aaf2da9991d30c939efb69096dc876512bc2dc21e98d581799b2c2e` | `services/operations/ww_ops/jsonl.py` |
| `39b695016d7838dd1cbaea22c3a7246038605a09e4f42b84468037999c33a85c` | `services/operations/ww_ops/lenses.py` |
| `bad33a127c56c6d4df2fb1d3d364072059b4807d815a39e63b5c5c573266e5c1` | `services/operations/ww_ops/service.py` |
| `302da0b1e0215c9e1b1c6277b9f7399ce7714e1f9d4ef3068dcc5294b0d50cda` | `services/operations/ww_ops/source_observations.py` |
| `bfd52b9d48395ed1f9ea16a7a5cf17437863bb743bc81388a57259ccaa52a1ed` | `services/operations/ww_ops/store.py` |
| `a42074314835af32142c2d1d0cfecb95e2e4bcb6f181b2384b2e6e927f6c4c81` | `services/operations/ww_ops/temporal.py` |
