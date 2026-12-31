# Register service agreement

**Purpose:** show what waits for review, and put joined results into CSV registers.

| Operation | Needs | May give |
|---|---|---|
| `/api/register/digest` | board | |
| `/api/register/apply` | register, join, changes | |
| `/api/register/rows`, `export` | register | |

A change is `{"id": …, "set": {column: text}}` or `{"id": …, "remove": true}`.

**Guarantees:** only the board owner applies changes, and only from a join the
board holds; a join enters a register once. The log is the authority: the CSV in
`ASSEMBLE_REGISTER_DIR/<board>/<register>.csv` is rebuilt whole from it and
replaced in one step, readable by its owner only. Each row names the join that
last changed it. Text that a spreadsheet would run as a formula is prefixed `'`, also after `;` or
`,`. Ids and values are one printable line. An act in the log that breaks these
rules changes nothing.
The digest lists unreviewed returns, accepted returns not joined, joins not yet
applied and job reports waiting, with a fingerprint of that list.

**Outcomes:** `accepted`, `refused`, `unknown`; `partial` when the change is
recorded but the file could not be written (`export` rebuilds it).

**Limits:** 100 changes at once; values 800 bytes. One station writes the files.
Changes are stated by the owner at apply time; they are not parsed from a return.
