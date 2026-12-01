> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Question-bank hygiene report

`assembly questions --json` emits `make-question-bank-hygiene/v1`, a read-only
report over active native question records. It reports:

- exact and near-duplicate candidates, using normalized wording and the existing
  0.90 (`near`) and 0.70 (`possible`) similarity thresholds;
- recorded revisit cadence grouped by lens, including questions without a
  cadence;
- current question routing coverage by explicit `service_ref`,
  `business_line_ref`, `system_ref` and `work_type` values, plus records with no
  routing reference.
- native review-state counts (`pending`, `accept`, `reject`, `rework`, `stale`)
  and exact IDs whose review hash no longer matches the current question content.
- question creation ages and summary statistics, measured against an explicit
  `--as-of YYYY-MM-DD` date or the current UTC date. Missing/invalid and future
  creation dates are counted separately; age is descriptive, not a stale rule.

Routing references are evidence about current associations. They do not establish
question-bank ownership, scope inheritance, or reuse rights. Those rules need a
separate versioned WORK/MAKE contract. An unrouted question is a report finding,
not an automatic defect: shared upstream questions may intentionally lack a
single business line or system association.

The report does not edit, retire, supersede, accept, or schedule a question.
Review states come from MAKE's existing native content-hash check; a `stale`
finding says the reviewed content changed and needs renewed review, not that the
question's wording is invalid.
Duplicate rows are candidates for an owner to inspect against the exact native
records. Context events and proposed wording remain separate from this derived
report. Operator review UI remains parked while system work continues.

The duplicate scan normalizes each question once, reuses the per-text
character-count upper bound used by `SequenceMatcher.quick_ratio()`, and reuses
the second-sequence index for each comparison row before calculating the exact
ratio. It retains the same thresholds and long-substring rule, so it only skips
exact comparisons that cannot qualify. A same-process scratch comparison on
Example Host A showed a 28–31% reduction for synthetic banks of 100–300 questions;
the full pair scan remains quadratic. The 300-question scan still took about
10.7 seconds, so the report remains on demand and automatic refresh is not
enabled. See the WORK gap map for exact timings and scope.

## Current limits

The report is generated on demand; no schedule or background writer is enabled.
It does not yet report ownership conflicts, stale reusable
guidance, or high-volume proposal-queue pressure. Those depend on additional
native timestamps and the company/product bank ownership and refinement
contracts recorded in the WORK gap map.

## Export artifact

`assembly service export --include-question-bank-hygiene` writes the complete
JSON report as `question-bank-hygiene.json` and a compact Markdown
`question-bank-report` into `artifact-index.json`. The narrative links to the
full JSON and binds each active question's exact native profile hash and
revision. This remains a manually requested snapshot; do not run it as part of
every export or schedule it until Q-AB-12 settles the refresh policy and its
large-bank cost is measured.
