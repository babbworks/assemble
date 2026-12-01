> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Assemble Extension v1

Allow alternate kinds of work through Assemble while preserving common service meaning, tools, local websites, data ownership and product interfaces.

v1 design specification; runtime extension registration is not implemented by these tools

## Universal boundaries

- Preserve native issuers and identities, frozen lineage and explicit revision/hash meanings.
- Keep preparation, execution, digest, granular, exact integration, production and publication decisions distinct.
- Retain domain-specific output and storage semantics behind common work and reference envelopes.
- Keep declared, observed and qualified support distinguishable for every affected provider/consumer.
- Treat the manifest and organization profile as descriptions; neither grants executable or native authority.

## Touchpoint map

| Touchpoint | Base owner | Required account |
| --- | --- | --- |
| identity | abc | Declare native issuers, reference kinds and namespace/version rules. Preserve IDs and distinguish descriptive keys from canonical identities. |
| preparation | make.preparation | Declare original-intention development, reusable recipes, context blocks, domain vocabularies and acceptance criteria. |
| dispatch | make.dispatch | Declare the frozen domain selector, work package, task/dependency model, resources, output contract and occurrence bindings. |
| execution | mach | Declare executor requirements, supported worker roles, actual run attribution, journal/checkpoint contract and execution gates. |
| outputs | make.dispatch | Declare output artifact classes, required manifests, complete artifact closure, lineage and return-envelope compatibility. |
| validation | make.review | Declare deterministic checks and explicit unknown/not-applicable results, separately from semantic or human acceptance. |
| review | make.review | Declare package, record/evidence, identity and domain-specific decisions with their exact targets and actors. |
| join | make.join | Declare target baselines, exact change proposals, staged state, replay behavior and separate production promotion. |
| storage | target native service | Declare its state writer, placement, reference resolution and retention. Service Data supports selected export/checkpoint packaging; replication preserves the native owner's authority. |
| operator-index | operator-index | Declare the private work/index projection and native links, preserving independent states and visibility. |
| web-views | operator | Declare supported consumers, summary/detail schemas, actions and visibility; specify unavailable/unknown behavior. |
| publishing | publish | Declare selected product/channel contracts and reviewed lineage; leave rendering, release and delivery separate. |
| operations | workwarrior.operations | Declare scoped requests, observations, usage basis, actual actors and technical agreement checks. |
| reconstruction | autos | Reference owned package manifests, source pins, configuration templates, capability/data requirements and setup evidence. |
| compatibility | assemble-specs | Declare producer/consumer version support, migration/deprecation rules, coexistence with existing domains and qualification state. |

Every touchpoint states its disposition, behavior, versioned contracts, producer, consumers, authority, implementation state and acceptance conditions. A not-applicable entry needs an explanation; it does not silently waive a common approval.

## Define the domain and contribution

Start with a concrete question or required outcome. Identify the common lifecycle already sufficient and the genuinely different inputs, methods, outputs, checks and users. Name each contribution and its owner; do not create a new service merely because a folder is useful.

## Write the component and extension resources

Maintain the common eight-resource bundle in the owning extension folder. Add extension.json using assemble-extension/v1, with every touchpoint inheriting, extending or explaining non-applicability. Contract schemas and examples belong beside their owning implementation; references replace copied definitions.

## Declare producers and consumers

For every new artifact and interface, name its producer, versions, required consumers, read projection and allowed actions. Existing tools and websites must declare their supported types. Unsupported types remain visible as unsupported/not-configured; a proposed generic metadata view still needs implementation evidence.

## Plan source, configuration, storage and adapters

Reference existing package manifests and exact source pins. Identify external runtime/configuration/data roles and needed native/store/view/publishing adapters. Produce a reviewable setup plan; do not execute prose, run arbitrary declared shell hooks or enable a second writer.

## Qualify a bounded end-to-end fixture

Exercise one bounded representative case across preparation, frozen Dispatch, actual worker return, native intake/review, exact proposal and isolated staging. Check the selected local-view and publishing contracts and a retained existing-domain case. Preserve actual observations and gaps; document checks do not become runtime proof.

## Enable through the native owners

Enable only the capabilities their owners have actually implemented and qualified. Resolve required unsupported contracts before execution. Record migrations and permissions through native providers. Do not enable a runtime by changing this specification's status label.

## Evolve and retire compatibly

Version incompatible contracts and keep frozen historical work interpretable. Deprecation can stop new assignments while retaining old schemas, evidence and read paths. Account for callers and data before removing compatibility resources; no automatic rewriting of sealed artifacts.

## Common consumer handshake

A required unknown result/consumer contract prevents a claimed ready execution path.

Use only a declared supported projection. Do not infer news fields, execute untrusted assets or silently manufacture success.

Select an explicit domain/product projection; retain common lineage and approval requirements. Existing news contracts remain versioned and unchanged.

## Organization use

The extension defines a reusable domain capability. An organization profile records its selection, use cases, products, providers and explicit deviations. Most contracts and approval boundaries remain universal.

## First worked example

[Spatial Work design](../build/SPATIAL-WORK-EXTENSION.md) · [extension manifest](../extensions/spatial-work/extension.json) · [JSON schema](../schemas/extension.schema.json)

## Current limits

This v1 codifies the approach and metadata. Generic non-news native returns, real spatial workers/Join adapters and website/rendering adapters remain implementation work.
