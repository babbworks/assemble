> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Operator exchange (LEGACY-388 / LEGACY-389)

`autos exchange report` writes a plain machine observation. `autos exchange refresh`
calls the installed ABC and MAKE export commands, then refreshes the report and
refresh receipt. Configuration is external at ~/.config/autos/operator-exchange.json
with contract assemble-operator-exchange/v1, machine, peer, installation_root,
repos (name to local source path), syncthing_config, machine_report, abc_workspace,
abc_export, make_root, make_export, artifact_roots and refresh_receipt. Commands
are fixed in code; configuration cannot supply shell instructions or arbitrary argv.

Machine reports contain no absolute paths, credentials or native payloads. A
Syncthing completion value describes the configured peer's reported file state;
the peer_connected and observed_at fields prevent cached completion being called
live qualification. Unavailable telemetry stays null, never zero or a false failure.

This is explicit refresh orchestration, not a timer or background watcher. Run
after tool installation/update, supported native changes, and on request. ABC's
receive-plan refreshes its own export after apply; use exchange refresh for a
complete cross-service refresh. Other direct native callers still require refresh.
Partial export failures preserve previous provider manifests, produce ok=false in
the refresh receipt and do not falsely roll back committed native work.

Multiple Operator instances may browse verified exports and prepare Inbox requests.
Example Host A alone remains the native integration writer. Each reader keeps its own local
cache/session/index outside Syncthing and uses configurable paths. No live SQLite,
WAL, Git metadata, executable or connection credential is exchanged. Installation
is independent of source branches; export never grants review/Join/publication rights.

An existing owned launcher wrapper may load external runtime defaults. During an
explicit deployment, --preserve-launcher command=SHA256 preserves that audited
regular file instead of replacing it with a symlink. The exact hash is checked
before installation and again before switching, and recorded in INSTALL.json.
Changed, group/other-writable or foreign-owned wrappers are refused. This flag
does not create, interpret or execute a wrapper; the operator audits its content.

With records_export configured, refresh also builds assemble-record-export/v1 from
the verified ABC/MAKE generations. It indexes native provider/kind/ID/version/hash,
retains native workflow state separately from evidence, identity, editorial and
visibility states, and exposes article-enrichment candidates as private/unreviewed.
Do not flatten source keys into canonical company or place IDs. Relative artifact
references require both source_base and source_locator; use hash as an exact lookup.
Question-reference gaps in historical ABC captures remain explicit.

Draft ABC contract details may declare code-owned technical_checks keys:
abc_export_integrity, make_artifact_resolution, mac_syncthing_reception and
mac_worker_qualification. Observations pin the native contract revision/hash and
report met, partially_met, unmet or not_observable with evidence. They neither
adopt a draft agreement nor evaluate human Promises. Missing telemetry is unknown.
Operator must escape source text/URLs and must never execute embedded content.

The example-region-operator manifest pins this backend increment and the already approved
2026-11-08 private checkpoint. Its plan is validated; a fresh complete installation
and actual cloud execution are not claimed. Current Operator site code on MacBook
is not silently replaced by the historical make-site references in the profile.
The Example Region adapter now requires MAKE rather than a dissolved research source organ.
