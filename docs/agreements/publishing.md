# Publishing and filing

Code: `provider/publishing.py`.

| Operation | Body |
|---|---|
| `/api/publishing/publish` | source_digest, destination, title, request_key, principal |
| `/api/publishing/retract` | publication_digest, reason, request_key, principal |
| `/api/filing/file` | source_digest, collection, request_key, principal |
| `/api/filing/move` | filing_digest, to_collection, request_key, principal |
| `/api/publishing/list`, `/api/filing/list` | board |

**Outcomes:** `accepted`, `refused`, `unknown`. The two lists answer a bare list.

**Rules:** private material never publishes; internal material never goes to a
public destination; a caller may raise sensitivity, never lower it.

**Order:** the log records a publication or retraction before the destination is
touched. A destination failure answers `unknown` with the recorded act; repeating
the same request finishes it. Repeating a publish never restores a retracted copy.
Retracting again removes a copy an earlier attempt left; until then it lists as
`retraction-pending`. A file shared with another live publication stays
(`kept-shared`). A retraction racing a publish is checked again after writing,
which narrows the gap but is not a lock: one station publishes at a time.
Each board has its own folder under `ASSEMBLE_PUBLISHING_DIR`; retraction takes
the text and its receipt, including a copy left at the top level by an earlier
version when its receipt names a source this board published as that file. One
that names another source stays (`kept-shared`); one whose receipt cannot be read
answers `unknown` for the operator to remove. A log entry counts only through its own bridge.

**Retry:** same request_key, at any later time; across processes it rests on the
Writer's request key and the recorded act.

**Leaves out:**
- No signed preview: `plan` or `identity` on any write is refused
  (`plan-sign-unavailable`).
- The only real adapter is a local folder (`ASSEMBLE_PUBLISHING_DIR`).
