# Assemble: a system of services

> Brought in on 2026-12-30 from `codex/assemble-repin-f43a4b4` as a **proposal**. No code from that branch is here. What it calls a service contract is now a *service agreement*; links to documents left on that branch are plain text.

Status: design draft, 2026-12-18. This document develops the owner's direction; it is not an implementation, a Stream conformance claim, or an adoption of every proposed boundary. Stream is independent. Baseline: [gen-spec-2 as amended](https://github.com/babbworks/stream/blob/c0ea5e28c2e1a70f2a4f5a25f0c54ae3daf5854e/spec/versions/gen-spec-2.md) and its [freeze and residual waivers](https://github.com/babbworks/stream/blob/ddc065509a083446414c2e104a5d0e4613fac172/design/gen-spec-2-reference-pack/FREEZE.md).

## What Assemble does

An Assembly is an authored configuration of capabilities, working relationships, definitions, Views and Lenses for a purpose. Assemble is the framework for defining and using such systems. A service is a named, versioned capability accepting defined requests and returning defined responses while taking responsibility for a clear kind of work. A service can be a function, library, short-lived process or separately deployed process. Neither a network endpoint nor a separate database or board is mandatory.

Stream is the common authority and activity-record layer for the intended initial architecture. Reader folds and provides labelled readings; the proposed Writer serializes each board's submissions and surfaces the kernel verdict; Genero supplies integration, routing and effect coordination outside the kernel; Views offer interfaces and Lenses derive readings. Bonjour is the generic organization-configurable CLI, Babb's chosen front door. A View or service cannot obtain authority merely by being installed, named, or called through Bonjour.

The Stream spec currently assigns one-writer-per-board composition to Genero; Writer is an Assemble design for realizing that responsibility at a clear boundary, not a change to the spec. Multiple clients may submit concurrently to Writer, but no design here proves distributed leader election, durable serialisation or exactly-once effects. A pure calculation may need neither a Stream act nor Genero; a routed and a direct invocation must obey the same contract at the point of authority.

## Capability map

The units below are separately trackable responsibilities, not a promise of independent services, repositories or deployment. Relationships are examples, not a mandatory pipeline.

| Capability | Responsibility and boundary | Typical consumer |
|---|---|---|
| ABC / Contracts | Preserve original intent, describe parties and proposed relationships, develop and review exact versions. External agreement is separately evidenced. | Preparation, people, agents |
| Questions | Capture questions and preserve original wording, source, versions and links. Capture does not dispatch work. | Preparation, research, Views |
| Preparation | Select exact question versions, framing, references and desired outcomes into a reviewable package. | Dispatch |
| Planning | Describe work scope, time, dependencies and resources; keep estimates separate from actuals. | Preparation, Dispatch |
| Dispatch | Bind a bounded request to recipient, exact inputs, scope, identity and applicable authority. | Worker / human |
| Execution | Perform a task using an explicit executor and report its result. The executor owns its actual effect. | Returns |
| Operations | Record or derive attempts, progress, observation, resource use and recovery status. | Lenses, operator |
| Returns | Receive and verify returned material against exact request and evidence. Receipt is not acceptance. | Digests, Review |
| Digests and coverage | Derive summaries and coverage from identified inputs and methods. A digest is not proof of truth or completeness. | Review |
| Review | Make attributable judgments about identified material, with evidence, version and scope. | Join, Publishing |
| Join | Form and review proposed changes against an identified baseline. | Staging |
| Staging and promotion | Prepare a target change and invoke its effect owner under native authority. Record receipts and uncertainty. | Publishing, Filing |
| Publishing | Select and transform reviewed material into exact draft artifacts; separate approval, delivery and correction. | Readers, channels |
| Filing and artifacts | Identify, locate and retain materials and receipts. An artifact digest is not the artifact. | All |
| Logger | Help people and agents capture and inspect activity in an explicit scope. | All |

## One record, multiple perspectives

Record business actions as valid Stream acts when the required kind, roles, profile, bridge and authority exist. Use Reader and Lenses to produce derived statuses and dashboards; do not create a second authoritative mutable status just because a View needs one. Large work products and provider-owned evidence may remain external, cited by digest and retrievable under their own access rules. A missing artifact, absent observation or stale cache must be shown, not silently converted to an affirmative fact.

A board provides purpose, horizon, scoped authority and lifecycle when those are needed; it is not an automatic synonym for a service or every activity. Board identity is a computed opening path and does not confer access. Multiple services can work on a board, and a service can work across boards under explicit authority. Each board has exactly one opening profile, unchanged through that board's life; a composed profile is authored rather than stacked. Board closure dispositions all born books and pending items. A proposed board-per-service convention requires a use case and costs, not just neat organization.

## Stream translation boundaries

The model does not assign a coordinate because an English verb sounds appropriate. Each purpose kind must have a complete bridge and exact census, roles, phase, grant and refusal cases, or it refuses. In the amended spec 96 positions are initiable and 32 secondary-reachable. Secondary positions require a prior live matching antecedent and are available only as generic act/begin/end forms; no purpose-kind bridge to one exists without another amendment. QUESTION, COMPLETE, CANCEL, UNASSIGN and BUDGET must not be treated as freely initiable application verbs.

Sample, instant, begin and end are distinct phases; a sample posts nothing. A reported or projected generic record can exit after clause 7 without the effect-bearing authority checks, and strict interval/citation checks still apply. This does not mean a public interface should accept anonymous or unauthorized traffic: admission, authentication, privacy and rate limits are separate service controls. Reported and projected records do not become enacted effects; projected material remains projected and requires a fresh enacted act. Kernel acceptance is legality, not proof that an external observation is true.

A returned refusal names the actual verdict, first clause and code from Writer; a preview cannot guarantee a later result. Flagged identical retries are accepted no-ops; unflagged identical repeats may refuse 611, and business requests need their own stable identity and payload-conflict policy. A record-only acceptance, a committed effect-bearing act, and a completed external operation are different outcomes.

## Interaction and observation

Observe first what a service was asked, what it actually did and what evidence exists, before inferring behavior or performance of a person, agent or machine. A Lens declares its inputs, version, scope, time basis, method, gaps and uncertainty. Ordinary acts can support some metrics; explicit samples, interval boundaries or metadata are needed when the event or time cannot otherwise be recovered. Do not create measurements that imply complete capture when hooks were absent, failed or filtered. Anchor-derived time and any external clock observation remain distinguishable. High-volume ambient data requires explicit collection, retention and access decisions.

## Remaining design decisions

Select the Writer hosting and durable single-writer strategy; the first concrete bridges and profile; trustworthy identity and local access control for record-only input; board granularity; the actual service manifest schema and versioning; and the operations requiring Genero. Determine strict View binding and enforcement independently from a mere recorded digest. An Assembly nested in another Assembly requires its own contract and cannot be assumed to equal a nested board.

See Stream service crosswalk, [common service agreement](SERVICE-AGREEMENT-DRAFT.md), Logger and Questions, and implementation plan.
