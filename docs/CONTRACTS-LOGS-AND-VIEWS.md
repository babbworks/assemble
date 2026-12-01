# Contracts, events, log topology and resultant views

**Status: design synthesis and decision agenda.** The user has asked to explore these relationships. No single-log, multi-log, Reader, queue or View Pack design has been adopted by this consolidation. Stream Alpha is not yet ready for inclusion according to the owner's stated constraint.

## Contracts and events across service boundaries

A shared recording substrate can let services refer to the same identities, contract revisions, evidence and causation without requiring a shared business-state writer. ABC still owns contract adoption; MAKE owns Dispatch preparation; Join owns its review/integration decisions; Publish owns its build/release decisions.

The next interface design should specify, for each transition: the subject and scope, issuing service and actor, authority basis, contract/schema revision, exact inputs and baseline, event/request identity, causation and correlation, observation versus recording time, outcome, evidence and retry/correction semantics. This is a proposed requirements checklist, not an assertion that current Stream has these fields or semantics.

A contract revision, command request, execution attempt, observed outcome and accepted effect should remain distinguishable even if represented using common record forms. Transport receipt is not business acceptance. A projection cannot infer acceptance just because an event arrived.

## Physical topology is a separate choice

| Candidate | Benefits to evaluate | Obligations to demonstrate |
|---|---|---|
| One shared log | Common retrieval and straightforward shared ordering within that log | Tenant/scope access, writer authority, throughput, availability, retention and export isolation |
| Logs grouped by organization or domain | Some shared coordination with useful isolation boundaries | Cross-group references, authorization, ordering and reconciliation |
| One log per service | Strong local ownership and independent availability | Cross-service causality, delivery, deduplication, replay and consistent projections |
| Hybrid: service/group logs plus coordination records | Local autonomy with shared workflow visibility | Which records are authoritative; coordinator failure/recovery; no accidental second business writer |

The common model does not force one database, nor does a microservice boundary force one physical datastore. Separate semantic ownership from placement and deployment decisions.

## Separate logs with a coordinating master record

The owner's proposed model is a plausible candidate: services append to separate logs; a coordinator consumes them; resultant applications read a combined record or projection. Three different meanings of “master record” must be decided:

1. **Derived index/materialized view:** rebuildable from the authoritative source logs. It records checkpoints and provenance but cannot silently supersede source decisions.
2. **Coordination journal:** owns coordination decisions such as request routing, reservations or workflow transitions. It is authoritative for those decisions, not automatically for every service's state.
3. **Authoritative consolidated ledger:** takes over defined record ownership. This requires explicit migration, conflict, ordering, authorization and recovery rules.

Queue handling is a separate runtime capability. A Reader that renders projections does not automatically provide durable delivery, leases, acknowledgements, retries or transactional effects. If a Reader includes a coordinating runtime, that component needs its own declared authority and operational contract.

A topology experiment should cover duplicate and out-of-order delivery, a coordinator crash, unavailable services, an effect committed before acknowledgement, replay, revoked authority, schema changes and partial access. Cross-log consistency must be described precisely: a checkpoint vector or declared freshness may be more honest than an implied instantaneous global state. This document selects no transport or database product.

## Sitesical as a View Pack

Sitesical can be designed as a collection of views over Assemble's interpreted model if the Reader provides the necessary projection, navigation, authorization and command interfaces. “Merely a set of views” is still conditional: forms and actions must submit commands to owning services, and the Reader must expose errors, pending decisions, provenance and freshness.

A View Pack would likely declare compatible model/kernel versions, required projections, vocabulary, layouts and navigation, permission-dependent visibility, supported interactions and installation requirements. These are proposed design concerns; no ready package format is asserted here.

Presentation arrangements can then change without inventing another business database. Cached view state may still exist, but authoritative contracts/events and disposable presentation state must be identified separately. UI operational logging could later use Stream as another producer, with its own privacy/retention policy and without implying acceptance of business commands.

## Keep Stream independent

Stream's standard, kernels, Reader setup scripts and option-selection mechanisms continue in their own repository. Assemble should specify semantic requirements and a versioned compatibility boundary. Autos and Reader setup responsibilities need agreement so kernel installation, service installation, model activation and authority assignment are not conflated.

The next concrete deliverable is a synthetic contract-to-view trace under two candidate topologies, with failures and replay, followed by an owner decision. See [tracking](WORK-TRACKING.md) and the [source proposal](../reference/work/docs/assemble-stream-generative-design-synthesis-2026-11-29.md).
