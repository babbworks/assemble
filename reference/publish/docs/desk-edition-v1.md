> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# desk-edition/v1 (LEGACY-366)

Implemented draft-only contract. `products/desk/contract.py` is the projection and validator; `adapters/make/prepare.py` is the provider boundary. Production publication is not implemented here.

## Provider verification

The adapter runs the existing MAKE exporter as a subprocess. It previews and regenerates the native edition in disposable storage, requiring the exact same input fingerprint and all output hashes as the supplied edition. MAKE validates digest/record/Join lineage and staged CSV/SQLite/source hashes. No cross-repository Python imports, private review notes, or mutations of the bay occur. The adapter refuses to overwrite an existing manifest or store an unpublished manifest in this repository.

## Public projection

- Identity: schema, edition ID, title, issue, state=`unpublished`.
- Time and scope: reporting period, exact offset-bearing research cutoff, canonical region ID, core/edge county membership.
- Lineage: native Dispatch/digest/Join IDs, exact proposal hash, scope hash, and native edition fingerprint. No local machine paths.
- Membership: explicit ordered IDs; no duplicates. All items have A/E/D evidence review and eligible/drafted/approved/published editorial status. Editorial statuses are retained, never rewritten to satisfy a renderer.
- Story: explicit public headline/note, canonical company binding, type/lane/stage, current review label, separate publication and occurrence dates, stated monetary fields and currency, reported job figures, original flags, safe source citations, and stage history.
- Indexes: only associated company fields and accepted event-linked people; empty information stays empty. Unreviewed people and proposed capability observations are not pulled into the edition.

The global summary is a fixed draft description, not a new regional interpretation. Review provenance remains in MAKE. Original flags remain in the manifest for traceability; this renderer does not translate broad inherited flags into new assertions that every claim is unconfirmed. Public notes preserve the owner-reviewed qualifications.

## Presentation semantics

Job figures never render as measured hires or a net total. Money is shown individually by stated type, without mixed totals. Unknown currency remains unknown. Public next steps are not synthesized from internal operator tasks. Geographic positions use the pinned approximate gazetteer; missing positions remain explicitly unplotted. County counts are selected-story counts. Archived Issue One retains its historical scope; the new edition uses the reviewed current scope.

All four channels consume the same explicit membership and public notes: web, Reader, email and print HTML. Email flattens evidence details and contains no scripts or SVG. Print opens evidence details. PDF generation uses the print view; browser render checks do not certify every email client.

The first geographic channel profile is WNY. Other regions require their own assets and layout configuration rather than inheriting WNY graphics.

## Still prospective

Materializing structured milestone dates, complete scoped quantity records, new people, district projections, incentives and capability indexes requires the corresponding reviewed inputs and presentation adapters. Those additions must use new reviewed deltas; JN-0001 remains immutable. Source article kinds are labels, not a claim that eighteen sources are independent. Later derived metrics need populations, denominators and methods.

Publication registration, correction/release versions, automatic distribution and deployment remain separate work. The source baseline is reproducible; this increment does not declare the final public business-line interface complete.
