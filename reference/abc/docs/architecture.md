> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

Current extension: ABC 0.3 (5 November 2026). See [operational providers](operational-providers.md) for optional native connections and authority boundaries. Historical foundation statements below remain versioned context.

# Architecture and authority decisions

Current implementation: ABC123 0.2, 4 November 2026. The foundation decisions below explain the original draft kernel. Their 0.1 capability statements are historical; current lifecycle behavior is specified in [preparation-and-lifecycle.md](preparation-and-lifecycle.md) and [implementation-status.md](implementation-status.md).

The SQLite storage schema remains version 1; 0.2 uses additional validated record kinds through the same transactional writer. No existing workspace is migrated or seeded by opening it. Original record snapshots and receipts remain readable. New local mandates and decisions are explicit records; old draft labels do not acquire authority automatically. UI/service clients share the same core and actual process UID boundary.

## Foundation decisions and boundaries

4 November 2026 · ABC123 0.1

## Ownership

ABC123 is a separate company-model core. MAKE realizes contributions across informational, software and physical business lines. WORK coordinates and maintains the undertaking through providers including GitHub and Linear. This increment provides shared local drafting operations; it does not call those providers or replace their authoritative records.

The catalog is a discovery surface, not a company's organizational chart. A menu position is temporary presentation. Entry keys are descriptive vocabulary, not company identities or compact contract codes. All 260 entries support original capture. Specialized effects such as deployment, payment, manufacturing or publication are not connected by selecting them.

## Storage authority

One dedicated workspace SQLite database is authoritative for this increment's drafts, exact versions, request plans, idempotency receipts and event chain. Each mutation uses BEGIN IMMEDIATE and commits every affected record, version, event and receipt in the same transaction. Read-only discovery and reads never initialize a workspace.

Git versions application code. It is not a second writable master of the drafts. JSON exports can be checkpointed separately. This establishes an unambiguous initial authority before future adoption and configuration versioning is implemented.

Initialization builds a complete temporary database, then publishes it through an atomic no-replace hard link. Interrupted construction cannot expose a partial final database; failed publication can be retried. A crash may leave an unreferenced temporary file. Runtime requires a local POSIX filesystem with SQLite locking, hard links and directory fsync; distributed filesystems and multi-host writes are unqualified.

## Identity

Initialization allocates an explicit workspace namespace. The sole mutating service issues identities of the form urn:abc123:WORKSPACE_UUID:OBJECT_UUID inside a transaction. A rolled-back request exposes no committed identity. Preview allocates no identities. Clones of a workspace retain its namespace and must not become independent active writers.

These are ABC123 resource identities, not existing MAKE IDs or permanent numeric/letter routing codes. Existing native identities are retained in source references. Registering typed compact addresses and choosing their migration rules remains a later increment.

## Plans and retries

A plan binds the operation, normalized input, request key, attribution, workspace namespace, catalog revision and every referenced record's exact revision/hash. The CLI requires the inspected plan hash before applying a mutation. Structured agents can call the same plan/apply service or export a plan and use the apply command.

An identical request key and payload replays the original immutable receipt. A changed payload under the same key is a conflict. Replay is checked before current dependency validation because it records an operation that already happened; it does not perform another effect. A not-yet-applied plan is revalidated inside the writer transaction. A changed record, dependency or catalog refuses stale application.

## Meaning and state

Original captures preserve exact decoded UTF-8, including CRLF and trailing spaces. Titles, references and other editable metadata have revisions. Original text is immutable; a new submission is a new capture. Source trust is a label about origin; it does not authorize execution.

Entities, contracts and proposed architectures are drafts. Contract specification maturity can be sketch, structured or formal. Formal requires explicit purpose, scope, acceptance, exceptions and evolution text, but neither structural completeness nor the label adopts an agreement. Every contract remains unadopted and inactive.

A contract has at least two distinct things and explicit participant roles. Several roles may refer to one participant; repeated identical role/ref pairs are refused. Every flow endpoint belongs to the arrangement. Artifact participation is not a claim that an artifact can accept responsibility.

Architecture proposals are atomic batches of typed objects and contracts with local @key bindings. Those keys are resolved to actual identities only in the application transaction. Their source captures and submitted proposal are retained. Interpretation and broader company principles must be proposed by the human or external reasoning agent; no embedded AI is configured.

## History and consistency

Immutable versions and request receipts accompany an append-only linked event chain. audit verifies snapshot hashes, current/historical agreement, missing records, request/plan/receipt correspondence and event linkage. It is a local consistency check, not a cryptographic signature, legal acceptance or protection from a malicious filesystem owner who rewrites the database and recomputes hashes.

Canonical bytes use a versioned Python JSON serialization contract: UTF-8, sorted string keys, finite JSON values and compact separators. This is not a claim of RFC 8785 conformance or cross-language number equivalence. A future encoding change must preserve the old version's verification behavior.

## Local authority

The initial writer is the operating-system account able to write the private data directory. The database is created mode 0600 and a new leaf workspace directory mode 0700. No multi-user authentication, delegation enforcement, adoption or external execution is claimed. The actor label is attribution only. Those features need their own effect-boundary implementation; changing an actor string must never supply them.

No code, content, private source inventory or runtime records from other company projects are copied into this repository. Existing MAKE integration, WORK provider synchronization, Mach execution and the Style B website remain separate adapters/increments.
