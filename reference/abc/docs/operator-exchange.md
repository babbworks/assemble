> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Operator file exchange (LEGACY-388 / LEGACY-389)

`abc export --out DIR --json` reads records, architecture and audit in one native
SQLite read transaction, writes immutable generation files, stable convenience
files and finally `manifest.json` (`abc-export/v1`). No live database is copied.
Clients must resolve `files[name].path` relative to the export, check size/hash,
and reread the unchanged manifest before switching views. Keep the previous
verified generation while Syncthing is incomplete. `read_verified` implements it.
Retain `observed_at`; a valid older generation is not necessarily current.

`abc receive-plan --plan-file PLAN --note-file NOTE --plan-sha256 HASH` previews
the complete capture plan and owner intent. After human review, repeat with
`--apply --receipt-file RECEIPT --export-dir DIR`. It delegates to the native
transactional plan/apply service; unchanged keys replay without duplication,
stale dependencies/catalogs/workspaces/hashes refuse. Only capture drafts are
accepted here; local owner permissions and every later adoption gate remain.
The receipt is the exact retained `abc receipt KEY` output, including primary URN.
Refusals have an error code/message. A failed post-commit export is reported as
export_pending with the successful receipt, never a false application failure.

Incoming plans: `~/inbox/projects/operator-site/abc-plans/`.
Outgoing receipts: `~/inbox/handoffs/example-host-b/abc-plans/`.
Export: `~/na/shared/abc/export/`. These are external runtime paths, not defaults
that give another host native write permission. This command creates no watcher,
timer, remote writer, provider connection, adoption or publication authority.
Captures create new records at revision 1; they do not revise an existing record.
Refresh after exchanged applies and on request; other native changes require an
explicit export until all callers adopt a common post-apply orchestration path.
