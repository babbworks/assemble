# Tracking

Code: `provider/tracking.py`. A derived view over Genero routes, publishing and filing
records.

| Operation | Body |
|---|---|
| `/api/tracking/list` | board, optional state |
| `/api/tracking/item`, `/export` | subject_digest |
| `/api/tracking/awaiting` | board |
| `/api/tracking/decide` | subject_digest, verdict, request_key, principal |

**Outcomes:** `accepted`, `refused`, `unknown`. Reads are marked `derived`.

**Privacy:** private titles are always hidden; a caller's `viewer_is_owner` is
ignored. Export returns public items only.

**Retry:** same request_key; a changed decision under it is refused.

**Leaves out:** no way for the owner to reveal a private title; no signed preview
(`plan` or `identity` on `decide` is refused).
