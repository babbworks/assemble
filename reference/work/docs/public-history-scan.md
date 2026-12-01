> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Public-history marker scan

`scripts/public_history_scan.py` screens objects reachable from local Git refs,
commit/tag metadata, changed paths, and commit messages against built-in
credential/path patterns plus an external private-identifier policy. It is a repeatable review
aid for preparing a fresh public history; it never edits Git refs, rewrites
history, or creates a public copy.

Keep the policy and the full report outside the repository. Example:

```sh
python3 scripts/public_history_scan.py \
  --source /path/to/repository \
  --private-identifiers /path/to/private-identifiers.json \
  --output /path/outside/repository/history-scan.json
```

The policy must use `make-private-identifiers/v1` and contain at least one
rule. A rule has an opaque lowercase ID and a regular-expression pattern. The
report records matching rule IDs, counts, object IDs, paths and refs, but never
copies matched file content. Paths or ref names can themselves contain
matched text, so keep the report private. It is created with owner-only
permissions and cannot overwrite an existing file. Standard output contains
summary counts only.

Exit status is zero only when there are no marker findings and all blobs were
scanned. A text blob over the configured size limit or any non-UTF-8 blob makes
coverage incomplete and returns a nonzero status. Adjusting the limit can
rescan a large text file; binary files still need separate review.

The scan covers `HEAD` plus refs and objects available in the selected local
clone. It cannot find objects absent from that clone, detect every secret or private
meaning, classify false positives, or establish publication readiness. A clean
scan is evidence for review, not owner authorization. Public copies still need
an explicit file allowlist, binary review, exact archive inspection, and a
separately approved remote action.
