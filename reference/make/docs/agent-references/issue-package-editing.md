> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../../docs/IMPORT-POLICY.md).

# Agent reference: adjust an issue-package item

Use for an explicitly requested, issue-local editorial edit. The native Join,
event evidence, claims, source links, and review remain unchanged.

1. Read the latest generated package and select an eligible item by its exact
   `item_key` and `source_item_sha256`. Do not edit a withheld item.
2. Prepare changes only for `headline`, `note`, and/or `details` in a compact
   JSON object. Preserve dates, amounts, sources, identities, factual claims,
   and any qualification from the source. An editorial adjustment cannot
   manufacture missing evidence or change Join acceptance.
3. Preview with `bay-log issue-item-adjustment-plan` and review the exact
   changed fields, source item hash, immutable artifact hash, and event plan.
   Apply only that saved plan hash.
4. Regenerate the issue package into a new output folder. The new package
   includes the adjustment artifact in its index and rebuilds draft formats
   using the adjusted display fields. If the source item changed, the old
   adjustment is marked stale and is not applied.
5. Review the regenerated package. Record `include`, `exclude`, or `defer`
   against the adjusted artifact hash. That decision is separate from the
   adjustment and does not publish the issue.

Reason is optional and limited to 500 characters. Keep detailed commentary
outside the event journal and link it only if a separate durable evidence
artifact is needed. Actor text is attribution, not authentication.
