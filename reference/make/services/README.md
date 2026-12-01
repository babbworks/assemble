> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# MAKE services

MAKE is a top-level Assemble service. Its microservices include News Researcher,
Join, preparation, Dispatch and review. ABC owns service identities and relationships.

- domains/regional_news: news methods, planning, taxonomy and reference resources.
- services/news_researcher: bounded news execution, journals and sealed arrivals.
- services/join: proposal, review tools, authorized bays and edition export.
- services/operations: MAKE-owned adapter that translates native harness
  events into the Operations Service contract and optionally projects selected
  resources into Workwarrior.
- domains/sector_research: reusable sector maintenance; originals are external.

The Operations Service itself is owned by WORK and has its own command,
contract, store and record authority. This directory does not implement a
second Operations service or own its store. MAKE retains the source-to-service
mapping and its per-dispatch delivery receipts; Workwarrior projections are a
separate optional destination with independent state and retry markers. The
MAKE harness remains authoritative for its Dispatch, run journal, report and
native research decisions. An Operations attempt or observation does not
approve a digest, Join, fact or publication.

News Researcher and Join have independent installed packages from this MAKE repo.
No active source or installation requires na-research. Native IDs, sealed report
contracts and review decisions retain their existing meaning. Runtime/configuration
remain external. Source reference CSVs are immutable snapshots, not enrolled stores.
No tests were run for the owner-authorized dissolution.
