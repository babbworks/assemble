> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../docs/IMPORT-POLICY.md).

# Assemble Specs

The independent, maintained specification of **Assemble**: its named services, terminology, relationships, interfaces, command surfaces, folder roles and reconstruction requirements. It lives outside WORK. WORK coordinates; ABC owns company identities; Autos owns installation; native providers retain their data and decisions.

Each service keeps its editable eight-resource bundle in its own repository/folder. This repository collects exact committed copies, builds each parent with its descendants, and aggregates the whole system. Collection is metadata, never a copy of implementation code or company data.

Begin with [the website narrative and system map](docs/STORY-BRIEF.md) for the reader-facing explanation and a complete worked journey.

For reference, start with [the full general architecture](build/GENERAL-SPEC.md), Example Organization's profile (`source reference: build/EXAMPLE-ORGANIZATION.md`), [Assemble Extension v1](docs/ASSEMBLE-EXTENSION-V1.md), and the [Spatial Work example](build/SPATIAL-WORK-EXTENSION.md). The general specification owns universal contracts and approval boundaries; the company profile explains uses, products and local choices.

Also available: [the generated component reference](build/REFERENCE.md), [glossary](build/GLOSSARY.md), master JSON (`source reference: build/assemble.json`), reconstruction plan (`source reference: build/reconstruction-plan.json`), [coverage](docs/COVERAGE.md) and [maintenance](docs/MAINTENANCE.md). The registry (`source reference: registry.json`) identifies every editable bundle home; collection lock (`source reference: collection-lock.json`) records provider commits and file hashes.

## The common bundle

| Resource | Responsibility |
| --- | --- |
| component.json | Identity as descriptive vocabulary, purpose, kind, owner, containment and implementation state |
| terms.json | Definitions this component owns, with aliases and adoption state |
| interfaces.json | Directed relationships, contracts, endpoints and authority boundaries |
| commands.json | Command entrypoints and their inventory basis |
| layout.json | Source, installed code, configuration, native state and transport roles |
| reconstruction.json | Source/installation requirements, dependencies and qualification limits |
| evidence.json | Dated references, observed source revision and known gaps |
| README.md | Human pickup guide for the same component |

The same resources apply to a system, service, microservice, application or provider boundary. Empty lists mean no owned items are catalogued yet, not that discovery is complete. An application or external provider without an audited local implementation has a clearly marked interim named folder here; its bundle moves alongside that implementation when identified. Do not pretend an unlocated UI has already been updated.

## Maintain and rebuild

Run from this repository's working checkout. Python 3.11+ standard library; no dependency installation:

```sh
python3 tools/spec.py collect --bindings bindings.deb.json
python3 tools/spec.py build
python3 tools/spec.py plan
```

`collect` reads only the committed bundle paths pinned in registry.json. Bindings supply machine-local clone/worktree paths. `build` validates the resource identities, hashes, glossary ownership, endpoints and containment/installation graphs, then generates the master and every component subtree. `plan` writes an informational setup plan; it does not execute its steps. Optional `survey` records installed receipt metadata and guarded parser construction, plus static Mach/GIS syntax. It does not run native workflows.

Keep development in a feature worktree. The primary repository stays on main. Initial foundation work is on `codex/na-388-system-spec`; provider bundles are on `codex/na-388-specs`. This new repository has no GitHub remote yet. No automatic publication, merge, installer activation or schedule is introduced.

## Naming and authority

**Operator Index** is the private company/work index. **Records** means substantive industrial, company, geographic, news and evidence information. **Explore** is the application intended to investigate Records. Legacy `records` export paths and contract identifiers remain unchanged until a coordinated migration with MacBook.

Catalogue keys never allocate ABC/MAKE IDs. Source presence, an installation receipt, a valid schema, successful transport and actual workflow qualification are distinct evidence. The initial reconstruction scope excludes business data and credentials. Example Host A remains the existing sole native integration writer; a reconstructed machine receives no such authority.

## General baseline, profiles and extensions

See [composition and maintenance](docs/GENERAL-AND-PROFILES.md). `build/general.spec.json` is the machine-readable baseline; `organizations/example-region-assembly/profile.json` is the editable base-bound company overlay; `build/example-region-assembly.spec.json` is the generated effective view and difference ledger. The Spatial Work extension is a design-only example; it installs no workers or adapters.
