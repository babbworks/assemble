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

**Retry:** same request_key. The service's own memory lasts one process; across
processes it rests on the Writer's request key, which has not been tested here.

**Leaves out:**
- **The destination is written before the log records it.** A failure between the
  two leaves a publication the log does not know about.
- No signed preview: `plan` or `identity` on any write is refused
  (`plan-sign-unavailable`).
- The only real adapter is a local folder (`ASSEMBLE_PUBLISHING_DIR`).
