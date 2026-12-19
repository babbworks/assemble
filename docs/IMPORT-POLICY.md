# Import scope, provenance and privacy review

The owner authorized consolidating Assemble records into `babbworks/assemble`, including relevant machine-flows records. The import is additive: original repositories, files and working changes are preserved. The new repository is private by default; a private repository still receives reviewed, generalized material.

## Included

Selected architecture documents, contracts, JSON schemas, eight-resource specification bundles, planning registers, design proposals, historical qualification accounts and local assessments. The source library includes the independent foundation; WORK; MAKE and its earlier specification branch; ABC; Autos and its later repair branch; Publish; selected Workwarrior responsibility accounts; three relevant Sitesical design documents; and selected machine-flows plans/local assessment files.

Committed source snapshots are read with `git show HEAD:path`. Explicitly identified assessment/draft/plan files are captured from the working filesystem. No source Git history is imported. Original and transformed SHA-256 digests are retained per file in [imports.json](../provenance/imports.json), with exact source revisions where available. A local private source map retains original filesystem locations outside this repository.

## Excluded

| Scope | Treatment |
|---|---|
| Stream | No standard, kernel, implementation or source-tree import. Assemble-specific analyses that discuss it remain. |
| Mach | No source collection or implementation import. Existing architecture references retain its boundary. |
| Sitesical | No application/runtime import. Only relevant projection, profile-group and predecessor projection design records, plus local assessments needed for Assemble planning. |
| Operator-site | No source collection or implementation import. Historical consumer/interface descriptions remain. |
| Service-data | No payloads, datasets, exports, native stores or checkpoints. No unique data artifact was needed for this documentation consolidation. |
| Machine bindings and organization profiles | No machine binding JSON, observations directory, organization-specific generated profile or real deployment configuration. Generic architecture descriptions may discuss those concepts. |
| Secrets and personal state | No credential files, environment files, raw conversation transcript, account store, native database, private key or actual runtime event logs. |
| Implementation code | No service implementation or installed executable copied. Only the new repository validator is executable code. |
| Other reference material | Unrelated Workwarrior extension catalogues, duplicate website docs and administrative recovery notes excluded. |

## Transformations

Private home/storage paths, known personal/organization identifiers, private tracker and source-host URLs, named machine/profile examples, private IP examples and UUID values are generalized. Legacy ticket labels are mapped to `LEGACY-<number>` for historical cross-reference, not active task IDs. Zeroed UUIDs are deliberately nonfunctional placeholders; distinct original native identities may collapse, so the sanitized material must not be used as a runtime fixture. Public product names, standards references, and some geographic/domain examples remain where they explain a design. The target organization name is retained because the owner selected it explicitly.

Every Markdown reference receives a dated snapshot notice. Included relative links are relocated. References to absent source files become labeled source references and are listed in [unresolved-source-references.json](../provenance/unresolved-source-references.json). Generalized `example.invalid` links are intentional placeholders, not working source URLs. Source CLI examples and machine paths are illustrative, not installation instructions for this repository.

JSON/schema structure is checked after transformation. Embedded original file hashes, generated counts, historical paths and test claims are not recomputed as if this were the original aggregate. `imports.json` identifies the actual exported bytes. No original collector, complete provider registry or source bundle build pipeline is imported; the original generated specification is a dated reference, not a reproducible build of this filtered tree.

## Review and limitations

Validation checks import hashes, JSON parsing, active register integrity, local Markdown links and common secret/identifier patterns. Additional review checks source selection, URLs, named profile examples and historical authority conflicts. These checks reduce risk; they do not constitute an exhaustive forensic disclosure audit or a qualification of the source implementations. Public release would require a separate audience/license review. No new license is imposed on imported material.

## Later original implementation — 18 December 2026

The owner subsequently selected Assemble as the framework and codebase home and authorized a new experimental local service foundation. That original implementation is distinct from the earlier documentation import: no excluded source tree, native business record or Stream kernel has been imported into this repository. The prior provenance and privacy restrictions continue to apply to historical imports and any future transfer. See [the lab service foundation](LAB-SERVICE-FOUNDATION.md) for scope and limitations.
