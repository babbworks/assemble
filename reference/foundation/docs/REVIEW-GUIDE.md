> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Reviewing the architecture and extension draft

Start with docs/STORY-BRIEF.md for the website narrative, system diagram, worked example and dated capability summary. Then use build/GENERAL-SPEC.md for the complete prose view and build/general.spec.json for the structured baseline. Review the architecture chapters and detailed component accounts before treating glossary size as completeness. Review documentary/implementation gaps in docs/COVERAGE.md.

Then read docs/ASSEMBLE-EXTENSION-V1.md and build/SPATIAL-WORK-EXTENSION.md. Check whether each touchpoint has the correct owner, output/consumer contract and independent approval boundary. New domain capabilities remain proposals until their actual native and product adapters are implemented and qualified.

Finally read build/EXAMPLE-ORGANIZATION.md and organizations/example-region-assembly/profile.json. Confirm that each local addition/replacement is really a company use, provider/product choice or explicit deviation, rather than a universal contract rule accidentally moved into the company layer. The resolved build/example-region-assembly.spec.json includes both the effective view and difference ledger.

The component bundles remain the canonical edit points. Universal system-level chapters live in components/assemble/component.json; service operating accounts in each owner's component.json; definitions in each owner's terms.json; the universal extension protocol in components/assemble-extension/component.json. Derived files are rebuilt through tools/spec.py build. See docs/GENERAL-AND-PROFILES.md for deliberate baseline/profile rebinding.

Potential future skill: spec-maintenance could wrap this author → provider checkpoint → explicit registry pin → collect → build → inspect profile differences → handoff routine. No skill or automation is installed here.
