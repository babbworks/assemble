> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# ZAKO records as a Sitesical projection source

**Status:** working architecture recommendation, 2026-11-22. This is a design note, not a ZAKO conformance claim, integration contract, or implementation authorization.

## Recommendation

Make Sitesical ZAKO-aware as a **decoder and projection client**, not as the ZAKO ledger, Island, or signing authority. ZAKO can become a source for event history and selected owner records. Sitesical should present its verified records beside MAKE and other owner sources while preserving each source's native identity and authority.

The target shape is:

```text
owner ledgers / source records / owner event cursors
                    ↓
source adapters and versioned decoders
                    ↓
coverage-aware, audience-filtered projection
                    ↓
Sitesical views: stage · type/subtype · ZAKO verb/domain · goal · actor · time
                    ↓
explicit owner command, where supported, with owner receipt
```

ZAKO may eventually be the sovereign event substrate for a broader set of company services, but that would be an ownership and service-architecture decision beyond a Sitesical view extension. A site, navigation profile, service page, or audience profile is not an Island. Islands define sovereign identity, storage, and access boundaries; Sitesical profiles define presentation and view composition.

## What the codebooks add

The task code, domain, quantity type, and account pair provide a compact, shared semantic classification. In Sitesical they could power consistent filters, saved views, summaries, and pictographic renderings across services. Keep the raw code and the exact codebook version with every projected record; decode to a human-readable label for the selected audience. Preserve unknown/reserved values without misclassifying them, and do not reinterpret historical codes using a different codebook version.

These four values classify an event; they do not replace its full identity, time, actor, target, lineage, signature, payload, or access control. Sitesical still needs source-qualified record IDs, frame/event hashes where present, Island/sub-entity and position context, occurred and recorded times, source cursors, references to native records/artifacts, and verification status. In particular:

- MAKE stage is not a ZAKO domain; `task_code` is an event verb, not a Sitesical record type.
- A ZAKO `QUERY`, `RESPOND`, `DEFER`, `ACT`, `INSPECT`, or `REPORT` may classify an interaction, but it does not replace MAKE's precise event type, target revision, authorization, reviewer, or result.
- `COMMIT`/State Tally is a period/state close, not automatically a human decision or approval. Conservation rules apply to the record classes and quantities ZAKO defines; they should not be imposed on every organizational decision or activity.
- A codebook label is not an authorization. Verify the signer and the relevant capability grant separately from decoding the event.

## Company, service, and group boundaries

Do not create a ZAKO Island for every Sitesical site or navigation section. First determine which legal/person entity owns a ledger, who controls its signing key, how the company delegates authority, and which records may cross an Island boundary. ZAKO's Work Island concept may be a useful owner-side grouping for projects, contracts, clients, or services where that service model fits; it is not automatically the Sitesical sidebar hierarchy.

Sitesical can then provide different admin and operational profiles over the authorized projection. Within each, stage/type remains a view toggle; ZAKO verb/domain/quantity are filters or saved lenses. This keeps the existing navigation compact and avoids confusing ownership boundaries with presentation groups.

## Privacy, identity, and channel rules

- Respect `RESTRICT_FORWARD` before serialization. A private JOURNAL frame must not appear in a Sitesical corpus, search index, cached JSON, screenshot/export feed, or cross-Island lens. Even an aggregate that reveals its existence needs an explicit owner-approved rule.
- Distinguish the ZAKO Island Sovereign and frame signature from the human currently viewing Sitesical. A signed event proves a key signed it; it does not by itself tell the UI which authenticated person acted or grant that viewer access.
- Show signature/chain verification, codebook version, provenance and projection freshness as separate status fields. A failed or unavailable verification must not silently render as verified.
- Treat pictography as a channel projection and optional UI rendering, not as a substitute for readable labels or the source record. Lossless reconstruction is only valid when the referenced payload/context and exact codebook are available; otherwise label the output as a compressed/lossy view.
- Outstack power mode can be a source health/availability signal. Do not equate device power mode with MAKE workflow stage, company priority, or an approval state.

## Integration path

1. **Vocabulary map:** build a crosswalk of ZAKO task/domain/quantity/account-pair codes to MAKE and company source event families. Mark exact matches, broad classifications, unmapped cases, and prohibited/unknown codes. Preserve the native source event type alongside the ZAKO classification.
2. **Read-only adapter:** define a versioned projection adapter that reads a verified ZAKO ledger/API, emits source-scoped event IDs and cursors, and reports chain coverage, verification, filtering, freshness, and gaps. Do not expose the raw ledger by default.
3. **Audience projection:** apply ZAKO forward restrictions and company audience policy before producing any Sitesical corpus or generated asset. Test every output path, including JSON and search, before using private data.
4. **Sitesical lenses:** add codebook-aware saved views and detail fields without changing the stage/type hierarchy. Drill-down should resolve to the authorized original frame and related owner records.
5. **Owner actions:** if interaction is later enabled, route it through the owning ZAKO/MAKE service and return its signed/native receipt. Sitesical must not write directly into a ledger or invent a signed event on behalf of another Sovereign.

Start with a read-only mapping prototype using synthetic or explicitly shareable frames. Do not assume the local ZAKO specifications or C prototypes constitute a deployed company ledger or a verified MAKE integration.

## Source specifications reviewed

The local ZAKO specification checkout was clean at `8c33c65` during review. These are design/specification sources; implementation and conformance status require separate qualification:

- `/example/home/github/babbworks/mobileos/ZAKO/CORE/ZAKO-Standard-v1.md`
- `/example/home/github/babbworks/mobileos/ZAKO/CORE/ZAKO-Codebook-Standard-v1.md`
- `/example/home/github/babbworks/mobileos/ZAKO/CORE/ZAKO-Wire-Conventions-v1.md`
- `/example/home/github/babbworks/mobileos/ZAKO/CORE/ZAKO-Pictography-Standard-v1.md`
- `/example/home/github/babbworks/mobileos/ZAKO/SERVICES/PADS-Service-Specification-v1.md`
- `/example/home/github/babbworks/mobileos/ZAKO/PROTOCOLS/Outstack-Protocol-v1.md`

The broader Sitesical–Assemble owner, privacy, and feed requirements remain in the local review draft: `/example/home/Downloads/assemble-system-index/sitesical-assemble-projection-crosswalk.md`.
