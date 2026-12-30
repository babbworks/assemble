# returns.submit

**Purpose.** The dispatched agent records its result against one dispatch:
exact result text inline when short, a content-addressed digest when long.

**Stream compilation.** Verb NOTE, coordinate c74 (F1 S0 M0 O1 is D0), phase
`instant`, stratum `reported`. A result is the agent's report, not an
enacted fact; the board owner decides what becomes record through review and
join. NOTE is used for every agent (the owner is never the returning agent).
Not RETURN c41: the spec calls it an enclosure, not a result. Bridge id
`bridge/returns-submit/1`; scope pin `{board, service: returns}`.

**Role sources.**
- `s` = the returning agent = envelope principal = `agent` from the request.
- `o` = `board`.
- `k` = `return`, a declared kind.
- `m` = `{type: text, value: <exact result text>}` when ≤1,024 UTF-8 bytes,
  else `{type: digest, value: sha256:<hex>}` of the exact bytes placed in CAS
  first, with the digest also in the envelope `material` list.
- `src` = `assemble-return`.
- `data.kernel` = `{role: <role>}` when the dispatch has a predicate, `{}`
  otherwise. The role is request data checked against the predicate (role
  declared and agent listed for it); a role claimed in any other field is
  ignored. `data.kernel` is exactly `{role}` or `{}`, else the fold ignores the
  act (role spoofing through extra fields).
- `cites` = `[dispatch_digest]`, bare.

**Grant and ingress basis.** The agent holds a `note` grant from board
provisioning, which also covers its three facet NOTE acts. Reported acts need
no grant; the service rule is that the principal equals the dispatch's `for`.
The agent is not independently authenticated; the receipt says `label-only`
unless a Bonjour claim verifies.

**Allowed data and fields.** Request: `board`, `dispatch_digest`, `agent`,
`text`, `request_key`; `role` (required iff the dispatch has a predicate,
refused otherwise); optional `ingress`, `topic`, `sensitivity`,
`plan`, `identity`. `kernel_checked`: `{}`. `bridge_envelope`: `{assemble:
{operation: "returns.submit", bridge: "bridge/returns-submit/1"}}`.
`provenance_policy`: `{source: "assemble-return"}`. Text is stored exactly
as sent; only emptiness (whitespace-only) is refused.

**Declared loss.** Result structure (files, attachments, status codes) is
not modelled: a return is one text or one digest. No work-product digest
outside the text. A second return to the same dispatch is a rival return, not
an edit; the fold takes the latest as the dispatch's current return and keeps
the earlier ones addressable. Long text (over 1,024 UTF-8 bytes) is put through Stream's CAS HTTP
(`/api/writer/cas/put`, same token gate, Stream PR #202) before the act,
the returned digest is checked against a local sha256, and reads verify
bytes again; state is `present-verified`, `missing`, `corrupt` or
`unreadable`, never guessed. Late returns (after the dispatch joined) are
recorded, shown `late`, and change nothing.
Identical text from the same agent to the same dispatch is one act (`611`).

**Refusals.**
| Case | Layer | Code / rule |
|---|---|---|
| dispatch digest malformed | bridge-census | 710 |
| dispatch digest names no recorded act | kernel | 603 |
| digest is a recorded act but not a valid dispatch | service | svc.not-a-dispatch |
| agent is not the dispatch's `for` (implicit) / not listed for the role | service | svc.wrong-agent |
| role missing, undeclared, or given for a predicate-less dispatch | service | svc.role-invalid |
| text over 512 KiB / not valid UTF-8 | service | svc.text-too-large / svc.text-invalid |
| CAS put or read: backend unreachable | transport | unknown |
| CAS: backend refuses the caller | backend-access | http-403 |
| empty text | service | svc.text-empty |
| CAS bytes missing at judgement | writer-census | material missing |
| `return` kind undeclared | kernel | 712 |
| identical return | kernel | 611 |
| backend refuses the caller (wrong token) | backend-access | http-403 |
| missing request_key, unknown field | service | svc.request-key-required, svc.field-undeclared |
| same key, changed payload | writer-census | conflict |
| backend unreachable | transport | unknown |

**Evidence status.** Kernel facts probed on `d737036` 2026-12-19
(c74 reported from a granted agent; ghost cite 603; wrong agent accepted by
the kernel so the service rule is load-bearing; missing src 704; bare or
uppercase digest 710). Proven against the real Writer: exact inline text,
roles for predicate dispatches, role spoofing through data fields ignored by
the fold, late returns. Long text **proven end to end through Stream's CAS
HTTP** (`/api/writer/cas/put|read`, PR #202, Stream `50b9bec`): 40 KB of
mixed-script text put, digest checked against a local sha256, read back
verified both through the service and straight from Stream's endpoint,
512 KiB accepted and 512 KiB + 1 refused `svc.text-too-large`, a tampered
CAS file shows `corrupt` and a deleted one `missing` (text withheld), a wrong
token refuses `backend-access` and writes nothing, backend down is `unknown`
and the same request key reconciles to one act, a CAS refusal or outage
during a list degrades to `refused`/`unavailable` instead of raising. The
synthetic suite adds a lying backend CAS (wrong digest) which is not trusted.
