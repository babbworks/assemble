# Jobs service agreement

**Purpose:** say who is to do what, by when, for whom and where, and what came back.

| Operation | Needs | May give |
|---|---|---|
| `/api/jobs/assign` | instruction, assignee, customer, place, due | project, ack_required, by |
| `/api/jobs/ack` | job | |
| `/api/jobs/report` | kind (done, time, note), text | job, start, end, corrects, customer, place, project |
| `/api/jobs/accept`, `refuse_report` | report (refusal: reason) | by |
| `/api/jobs/rule` | review (auto, required) | self_review (allowed, refused) |
| `/api/jobs/delegate`, `undelegate` | person, rights (assign, accept) / delegation | |
| `/api/jobs/schedule`, `generate` | the job's fields, every (day, week), start / schedule, start, end | end, project |
| `/api/jobs/list`, `reports` | board | assignee, status, start, end / job |

**Guarantees:** a report counts only when accepted, or on an `auto` board when it
was entered at the station or signed by the job's assignee. A correction replaces
the earlier record only once it counts itself. What a device sends is judged as
its holder, never as the owner: it needs a signature, and `by` with a delegation
for accept, refuse and assign. Only a report may arrive unsigned. A schedule
makes each dated job once. Outcomes are `accepted`, `refused` or `unknown`
(`partial` for a generation that stopped part way).

A delegate does not review their own work unless the board allows it, and only
the owner reviews a report a second time.

**Limits:** text is 1 to 800 bytes; at most 370 jobs are generated at once.

**Time in a period.** `/api/jobs/hours` (board, on, optional device) totals the
time reports that count, by the day each began, per day, customer and person;
time waiting for review is given apart. The period is the one holding `on`, from
`/api/records/period` (days, anchor date, optional device). Without a setting it
is a week from Monday; a device's own setting comes before the board's.

**Corrections.** A report that corrects another is of the same job and kind.
Without a review it replaces the original only when entered at the station or
signed by the same person's device; otherwise it waits.
