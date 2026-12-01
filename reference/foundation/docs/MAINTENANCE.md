> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Maintaining the federated specification

Edit each component in the owning folder listed in registry.json. Review its source evidence and affected interfaces, then commit its eight resources in that repository. Component bundles contain architectural metadata, never another component's implementation or live records.

For a provider update, explicitly set the new exact `source_revision` for its registry entries and machine bindings. Run `collect`, `build` and `plan`; inspect the change before committing the aggregate. A provider's source revision is distinct from the installed revision recorded by a dated survey. Collection refuses a different remote, missing regular files, changed pins or invalid paths. Validation detects edits to collected snapshots through their recorded hashes. Hashes provide integrity against accidental drift; they do not authenticate a malicious repository owner.

Do not edit collected/ or build/ as independent masters. Locally owned system/product definitions live in components/ and specs/assemble. Interim folders for Issues, Repos, Operator, Records, Explore and external configuration/transport boundaries preserve a complete common bundle while their implementation homes remain to be audited or established.

When a definition changes, update its single owning terms.json; other components should reference the key. When an interface changes, update its producer-owned interfaces.json, inspect consumer impact, and preserve existing runtime names until a coordinated migration is approved. Human Promises and technical agreements remain distinct. Organizational units and business lines are separate concepts; a shared MAKE workflow may serve several lines without merging their identities.

On another machine, make a bindings file using local Git paths and the exact pins in the registry. Never put credentials in it. The collector can use any clone containing those commits; Example Host A's paths are observations, not universal requirements. Inbox copies are portable handoffs, not a competing editable source.

Record qualification only after executing the bounded scenario in its named environment, with provider revision, input class, expected result, actual result and authority scope. No elapsed time, valid JSON or observed command tree substitutes for that evidence.

Future maintenance can add schema-aware migration tooling and provider CI checks when needed. This foundation adds no schedule or monitoring service. Linear refused a new initiative issue because of the workspace free issue limit; LEGACY-388 is a continuation reference only. Add a dedicated issue when that external constraint is resolved.
