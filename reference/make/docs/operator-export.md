> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Operator projections (LEGACY-388 / LEGACY-389)

`assembly service export --out DIR --allow-artifact-root ROOT` exports questions,
bundle requests, preparation bundles, Dispatches, digests and Joins, plus a plain
question bank, native pipeline view and content-addressed artifact index. Repeat
the allow-root option for native preparation, regional desks and run artifacts.
Explicit roots bound private data selection. Only declared file references with
an exact hash are collected, including unfamiliar media types such as CAD or
image formats. Credential/configuration files and database files are excluded;
per-file, total-byte and reference limits bound graph traversal.

The export also writes `artifact-index.json` (`make-artifact-index/v2`) and
human-readable Markdown narratives for sealed execution reports, received
returns and native digests when their hash-bound source files are available.
Use `assembly service export --include-question-bank-hygiene` to additionally
generate `question-bank-hygiene.json` and its `question-bank-report` narrative.
This opt-in runs the current pairwise similarity scan, which can be expensive
for a large bank; ordinary exports do not run it. The result binds the exact
active question profile revisions used for the snapshot. It is refreshed only
when explicitly requested; no schedule or background writer is enabled.
The index gives each narrative a stable package key, shared or namespaced type,
`final` byte-completion status, lineage, limitations and links to arbitrary
related outputs. `final` describes the narrative file only; digest, Join, Bay
and publication decisions remain in their native records. The pre-existing
`artifacts.json` (`make-artifact-index/v1`) remains the source-file copy map.

Files remain byte-exact. `artifacts.json` maps each historical `source_locator` to
an export-relative path, hash and size; Operator resolves that index, not Example Host A paths.
Hash mismatches, missing or excluded files are visible issues, never silently repaired.
An observed-bytes binding does not claim an earlier native hash verification.
Immutable preparation revisions are included. Sealed references are never rewritten.

The manifest points to immutable generation files. Verify every file and artifact
on reading, reread the manifest, and retain the prior complete view during Syncthing
transfer. Stable filename aliases are conveniences, not a multi-file transaction.
Profile bytes are checked again before publication; this detects concurrent native
profile changes but does not claim a global transaction across mutable external files.
Refresh after supported mutations and explicitly on request; no timer is installed.

New questions and bundle-request profiles permit optional service_ref, work_type,
business_line_ref and system_ref. ABC URNs remain external references, not MAKE
unit IDs, and this service checks their syntax rather than their ABC kind/existence.
For new Dispatches, provided question routing is frozen into make-work-routing/v1
and copied into the digest. Existing frozen Dispatch bytes remain valid. Read clients
follow question/Dispatch/digest links for Join attribution; absent historical routing
is unknown. The preparation intake CLI's original inputs remain unchanged; request
profile metadata can be set through native change operations after creation.
Shared upstream work need not select a business line; downstream products link reuse.
GIS dataset discovery can use work_type=dataset_discovery without a news-specific
domain adapter. This does not qualify the regional-news executor for GIS work.

Installed MAKE now reads ~/.config/assembly/record-root.txt after explicit --root or environment overrides. It refuses native operations without an external root rather than falling back to installed source. Historical checkout redirects remain readable for restored replicas.

Arrival packaging now carries the exact closed events.jsonl beside a copied live
run manifest and preserves all diagnostic counts from the verified sealed report.
Canonical packet counts are still checked against it before packaging; no validator
or review gate is relaxed. Existing sealed returns are not rewritten.
