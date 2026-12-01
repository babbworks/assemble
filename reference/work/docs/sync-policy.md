> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Source synchronization

**Tracking authority (owner decision 2026-11-21):** WORK/Tasktivity and
repo-owned registers own tasks, priorities and decisions. Linear is an optional
adapter only; no Linear issue, account, quota or ID is required for planning,
coding, local commits or publication preparation. Use a native WORK task ID in
a branch/commit when one exists; otherwise use the repository's normal
convention. This rule supersedes older sync guidance below.

Fetch at session start. Checkpoint after a coherent verified increment, before changing repositories or handing off, and approximately every 30 minutes in sustained work when a reviewable source increment exists. This convention installs no timer and creates no meaningless clock-driven commits.

For each repo: inspect status; fetch the declared remote; inspect diffs/filenames for secrets and runtime data; run relevant checks; stage explicit intended paths; make a reviewable local commit; push only when separately authorized; verify remote SHA. No force push, blanket staging, reset of dirty trees, automatic merge or automatic publication. Record local-only commits if offline.

Run `python3 scripts/repo_status.py --paths deb-paths.json --fetch --check` to refresh declared refs and flag missing branches, dirty paths or divergence. Omit fetch for a labeled cached audit. Publish component checkpoints first; update WORK's integration lock last. A source lock is not a release or an independent qualification.

GitHub owns source/version/PR review. WORK/Tasktivity and repo-owned registers own task priority, status, initiatives and decisions; private documentation owns operating context. A configured Linear adapter may exchange selected records without changing this authority. Cross-link identifiers rather than copying every document body. Any provider reconciliation remains optional and must follow adopted field ownership.

Personal machine-flows material goes only to peers8862/machine-flows-private. Organization/public projections flow through the existing tier manifests/exporter; no whole personal-tree copy. Credential-free source schemas and fixtures belong in their source repositories. Owner-authorized snapshots of private company data belong in example-organization/service-data: online SQLite backups for live state, exact receipt-checked bytes for sealed stores, selected task/time/journal exports and explicit source roots. Keep live stores under one native writer. Never Syncthing a Git worktree or a live multi-writer database. Private backup authorization is distinct from fact acceptance and public-export approval. The owner explicitly authorized private GitHub portability on 2026-11-05; Autos pins that snapshot. New local activity requires a new reviewed data checkpoint and updated Autos manifest; no continuous sync or database merge is installed.
