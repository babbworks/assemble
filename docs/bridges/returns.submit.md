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
- `cites` = `[dispatch_digest]`, bare.

**Grant and ingress basis.** The agent holds a `note` grant from board
provisioning, which also covers its three facet NOTE acts. Reported acts need
no grant; the service rule is that the principal equals the dispatch's `for`.
The agent is not independently authenticated; the receipt says `label-only`
unless a Bonjour claim verifies.

**Allowed data and fields.** Request: `board`, `dispatch_digest`, `agent`,
`text`, `request_key`; optional `ingress`, `topic`, `sensitivity`,
`plan`, `identity`. `kernel_checked`: `{}`. `bridge_envelope`: `{assemble:
{operation: "returns.submit", bridge: "bridge/returns-submit/1"}}`.
`provenance_policy`: `{source: "assemble-return"}`. Text is stored exactly
as sent; only emptiness (whitespace-only) is refused.

**Declared loss.** Result structure (files, attachments, status codes) is
not modelled: a return is one text or one digest. No work-product digest
outside the text. A second return to the same dispatch is a rival return, not
an edit; the fold takes the latest as the dispatch's current return and keeps
the earlier ones addressable. Long text requires a CAS port (a local
workspace adapter exists; an HTTP CAS endpoint does not, see report).
Identical text from the same agent to the same dispatch is one act (`611`).

**Refusals.**
| Case | Layer | Code / rule |
|---|---|---|
| dispatch digest malformed | bridge-census | 710 |
| dispatch digest names no recorded act | kernel | 603 |
| digest is a recorded act but not a valid dispatch | service | svc.not-a-dispatch |
| agent is not the dispatch's `for` | service | svc.wrong-agent |
| empty text | service | svc.text-empty |
| long text and no CAS port | service | svc.cas-unavailable |
| CAS bytes missing at judgement | writer-census | material missing |
| `return` kind undeclared | kernel | 712 |
| identical return | kernel | 611 |
| backend refuses the caller (wrong token) | backend-access | http-403 |
| missing request_key, unknown field | service | svc.request-key-required, svc.field-undeclared |
| same key, changed payload | writer-census | conflict |
| backend unreachable | transport | unknown |

**Evidence status.** c74 reported accepted from a granted agent; ghost cite
603; wrong agent accepted by the kernel (so the service rule is load-bearing);
missing src 704; bare/uppercase typed digest value 710; all probed on
`d737036` 2026-12-19. Proven against the real Writer: return text exact
inline, 1,025+ bytes through CAS and read back verified, svc.wrong-agent
writes nothing, a forged wrong-agent return the kernel accepts is ignored by
the fold, 603 ghost dispatch, svc.not-a-dispatch, svc.cas-unavailable,
rival returns with latest predominating, lost-response reconcile.
Not proven: CAS over HTTP (no endpoint); only the local workspace adapter ran.
