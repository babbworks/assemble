> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Shared Bay grouping guidance

Status: local first implementation, unqualified, 2026-11-20. This guide is
for agents and operators preparing a Bay for a regional-news issue. A Bay is a
purposeful collection of Join attempts and staged results; it is not a generic
bucket and does not accept Joins or publish an edition.

## Group by the intended issue

Open one Bay when there is a clear shared editorial purpose, such as collecting
several weekly regional scans for one named regional issue. Use a stable,
human-readable `grouping_key` that names that issue or recurring package.
Different Dispatch windows can join the same Bay when each contributes to the
declared issue period and region.

Keep work in separate Bays when it has a different region, issue period,
audience, product, or editorial purpose. Similar subject matter alone is not
enough. When the relationship is unclear, leave the Join unattached and ask the
owner to choose or clarify its destination. Do not infer a match from title
similarity or automatically attach a Join because it shares a region.

Before opening the Bay, confirm the region, issue title and issue period with
the owner or from an explicit work contract. The agent may recommend a
grouping key and explain the match in a concise rationale; the owner decides
whether to open or reuse the Bay. Once opened, the scope is immutable: a new
issue, region or period gets a new Bay.

## Scope contract

For new regional issue Bays, `bay.opened` should declare:

```json
{
  "purpose_key": "regional-news.issue:REGION:ISSUE-KEY",
  "scope": {
    "contract": "make-bay-scope/v1",
    "work_type": "regional-news.issue",
    "grouping_key": "REGION:ISSUE-KEY",
    "region": "REGION",
    "issue_title": "ISSUE TITLE",
    "issue_period": {"start": "YYYY-MM-DD", "end": "YYYY-MM-DD"}
  }
}
```

The exact group key and scope are retained in the opening event. The native
membership planner checks that an attached Dispatch has the same declared
region and that its frozen window overlaps the issue period. Package
generation must use the same region, title and period. The grouping key
captures the editorial purpose; the code does not guess it from Dispatch
titles. Older Bays without this versioned scope remain readable and retain
their previous behavior.

## Agent steps for each Join

1. Read the target Bay's opening scope and current projection.
2. Verify the candidate Join, its Dispatch and digest through the native MAKE
   records. Confirm the Dispatch region/window satisfies the Bay scope.
3. Compare the requested issue purpose to the exact `grouping_key`. If the
   match is not explicit, propose a new Bay or request owner direction instead
   of attaching it.
4. Produce the normal native Join review separately. Pending Joins may be
   attached for tracking but cannot supply issue candidates. Only active,
   accepted Joins with verified stage receipts supply candidates.
5. Report the reason for the grouping briefly in the task/attempt record, using
   IDs and hashes rather than copying large evidence or agent reasoning into
   the Bay event journal.

The Bay projection records membership and observed native review. The issue
package filters eligible candidate rows and records issue-specific
`include`/`exclude`/`defer` choices. Neither one changes the native Join
decision, factual status, store promotion or publication authority.
