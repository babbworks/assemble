> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# `assembly doctor`

Read-only health check of this machine's MAKE installation. Run it first in any new session (human or agent): `assembly doctor` (or `--brief` for warnings and failures only, `--json` for the same result as data).

It checks, and reports ok, warn or fail for each:

- **records**: the record root reads, with counts of questions, bundles, Dispatches, digests and Joins; the record backups folder exists.
- **connections**: `services.json` parses, each configured command is executable, this machine is the native writer, the Join artifact root exists.
- **installed**: the installed `make` and `join` releases exist and match the commit recorded in the Autos service map (`~/.config/autos/deb-services.json`). A mismatch is a warning: the map is edited by hand after a deploy and goes stale.
- **store, ledger, gaps**: integrity, cross-checks, validation, export drift, any promotion waiting for its export; the store's authority and whether it is still a seeded copy awaiting cutover.
- **machine**: free space on `/fast`, no stray test backups in the real intel-store backups folder, git available.

Exit status is 1 only when something fails; warnings do not fail it. It never changes anything.
