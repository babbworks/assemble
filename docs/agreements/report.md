# Report service agreement

**Purpose:** give the owner a private account of a day, week or other period.

| Operation | Needs |
|---|---|
| `/api/report/make` | start, end (YYYY-MM-DD) |

**Guarantees:** only the board owner makes one. It totals accepted time by
customer, using corrections once they count, lists time still waiting for review
and jobs due in the period. It is written to
`ASSEMBLE_REPORT_DIR/<board>/<start>_<end>.md`, readable by its owner only, and
is never a publication. The log records the period and the text's fingerprint
before the file is written. Repeating a request adds no second record; if what it
would say has changed since, use a new request key.

**Outcomes:** `accepted`, `refused`, `unknown`; `partial` when recorded but the
file could not be written.

**Leaves out:** notes and finished questions carry no date yet, so they are not
in the report.
