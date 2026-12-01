> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Assemble profiles: stage and type navigation

**Status:** working design recommendation, 2026-11-22. This is a design note only; no Sitesical runtime behavior is implemented by it.

## Keep records separate from navigation

Sitesical types should continue to represent projected record families, such as a MAKE Goal, Question, Dispatch, Decision, Join, or Bay record. A subtype relationship should be profile-owned presentation metadata that groups existing types. It should not create a second record kind, copy a MAKE schema into Sitesical, or change the source identity.

The profile can keep its current ordered `types = [...]` membership and gain an explicit grouping declaration, for example:

```toml
[[type_group]]
parent = "decision"
children = ["make-decision", "abc-decision"]
```

The names above are illustrative. Both parent and children must be members of that profile. Keep the relation in the profile and materialize it into the site's editable manifest when scaffolding, just as the existing type list is resolved into a self-contained site. Validate unknown members, duplicate/cyclic parentage, and ordering. If the same child needs to appear in more than one context, represent the additional appearances as cross-links/facets rather than creating ambiguous tree parentage.

## Treat stage as a different axis

MAKE stage and type answer different questions. Stage is where an active item is in an operating lifecycle; type identifies what record it is. Stage-first navigation should therefore group active work by a source-provided stage, while type-first navigation groups record collections through profile `type_group` declarations. Do not infer stage from type, or claim an item's active stage from a static type hierarchy.

For the agreed sidebar toggle, Sitesical should receive both view models from the projection: the profile's type grouping and the owner's current stage values/labels for active items. The toggle changes only the rendered navigation and collection grouping. It must not change records, lifecycle, source ownership, or permissions. Preserve the chosen mode as a view preference and make the active mode clear to assistive technology and keyboard users.

## Compatibility and implementation boundary

- Existing profiles without grouping metadata keep their current flat ordered type navigation.
- Add profile grouping to profile parsing, resolved site manifests, profile refresh/apply preservation rules, and validation before generating navigation.
- The current `gen-nav` emits one static section per type. A dynamic toggle therefore needs a generated dual-view navigation payload plus a small client-side switch, or an equivalent two-view navigation component. The selected implementation must still build a usable default navigation without JavaScript.
- Stage grouping requires a real projection contract with active-stage values and source coverage. Until that exists, show the stage mode as unavailable or use a clearly labeled snapshot; do not synthesize “current stage” from page order.
- This feature does not settle profile-specific type names, per-type field schemas, audience permissions, or which source systems provide stages. Those remain separate owner/configuration decisions.

The current source supports the compatibility assessment: a profile is an ordered type-name list; profile resolution concatenates type definitions into a self-contained manifest; `apply` refreshes profile-managed types while preserving project-local types; `gen-nav` emits one region by iterating manifest types with landing pages. Source reviewed at Sitesical code commit `c97f2a6549810362d301bed05863a015f56a1c25`.
