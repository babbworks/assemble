> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# General specification and organization profiles

The general Assemble specification contains the reusable system, service responsibilities, contract approach, approval boundaries, provenance, identity, data/work lifecycle and extension method. Example Organization's profile explains what it uses the system for: regional intelligence, products, selected methods/providers, machines and explicit optional components.

`build/general.spec.json` and `build/GENERAL-SPEC.md` are generated from component-owned architecture/terms/interfaces and exact pinned reference metadata. No one edits those generated files independently. The general draft is not a published release.

`organizations/example-region-assembly/profile.json` is the editable local profile. It binds the exact base version and content SHA-256, then declares dictionary-path additions/replacements with reasons, decision basis and implementation state. Replacements include the exact expected prior value. Profile compilation refuses a changed base or a conflicting edit. The source baseline remains unchanged; the effective output carries a full difference ledger.

`build/example-region-assembly.spec.json` and `build/EXAMPLE-ORGANIZATION.md` are the resolved machine/human views. A declaration in either profile or extension manifest grants no runtime permissions. Company/private operating context is not automatically approved public documentation.

Run `python3 tools/spec.py collect`, `python3 tools/spec.py build`, and `python3 tools/spec.py plan` from the working checkout. Build includes architecture/profile/extension generation. When an intentional base change invalidates the profile, inspect it and explicitly run `python3 tools/architecture.py pin-profile` before rebuilding. Pinning is an acknowledgement of a reviewed base version, not an automatic conflict resolution or adoption decision.

The code supports explicit add/replace over named dictionary paths, not a general executable patch language. It does not merge native stores, apply code changes, run migrations or activate adapters. The baseline hash uses this project's sorted-key compact UTF-8 JSON serialization with finite values; it is not a claim of cross-language canonical JSON compatibility.

Each change carries `change_type`: `binding` selects existing providers/locations, `use_case` explains company purposes/products, `extension` adds a capability/domain adapter, and `deviation` explicitly changes a baseline rule or behavior. Add/replace is a separate mechanical distinction. The current profile declares no baseline-rule deviations.
