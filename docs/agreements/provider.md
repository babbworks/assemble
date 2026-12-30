# Dispatch, returns and review

Code: `provider/service.py`, `fold.py`, `cocause.py`. Request shapes: `docs/bridges/`.

| Operation | Required | Optional |
|---|---|---|
| `/api/dispatch/assign` | capture_digest, agent, principal | declare_kinds, predicate |
| `/api/returns/submit` | dispatch_digest, agent, text | role |
| `/api/review/accept`, `/refuse` | return_digest, reason, principal | declare_kinds |
| `/api/review/join` | reason, principal | return_digests, review_digests (or the singular forms), declare_kinds |
| `/api/dispatch/list`, `/returns/list`, `/review/list` | board | filters, viewer_envelope |

Writes also take board and request_key (required), and ingress, identity, topic,
sensitivity (default private), plan and viewer_envelope.

**Outcomes:** `accepted`, `refused` (with the refusing layer and rule), `partial`
(main act landed, a follow-on did not), `unknown` (nothing confirmed). Lists
answer `read`. `plan: true` answers `planned` and writes nothing.

**Retry:** same request_key. A repeat replays the receipt; a changed request
under the same key is refused as a conflict.

**Joins:** a dispatch may declare a `cocause/1` predicate (roles; all, any or n of
m). See [the grammar](../bridges/cocause-grammar.md).

**Leaves out:**
- Agents are fixed to claude, codex and muse. No people or devices yet.
- A dispatch has no due date, instruction, acknowledgement or priority.
- Text over 1024 bytes is stored by digest. It is read back only when
  `ASSEMBLE_WRITER_WORKSPACE` names the station's workspace. Otherwise Stream
  reveals private material to the signed-in owner only, per item, and this
  service does not send that request, so it shows `refused`.
