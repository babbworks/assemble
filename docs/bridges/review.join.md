# review.join

**Purpose.** The board owner promotes one accepted return into the board
record: the reported result becomes an enacted attestation that cites it.

**Stream compilation.** Verb ATTEST, coordinate c10 (F0 S0 M0 O1 is D0), phase
`instant`, stratum `enacted`. This is spec §6.2 promotion: reported material
crosses only by "an enacted act, with authority, same relation/class, adjust
+ reason, once". ATTEST c10 is NOTE c74 with the F bit flipped: same
relation (`is`), same O, enacted. Not JOIN c72 (enrolment, not a join
barrier). Bridge id `bridge/review-join/1`; scope pin `{board, service: review}`.

**Role sources.** `s` owner from genesis; `o` board; `k` `join`; `m` text
reason (required: promotion needs a reason); `cites` =
`[return_digest, review_digest]` bare, the return and the accept review that
justifies it. No `src`.

**Grant and ingress basis.** Owner's open grant covers `attest`; `claude`
attempting the same act is refused `702` (probed). Promotion is once: a
second identical join is `611`, and a join for an already-joined return is
refused by the service first.

**Allowed data and fields.** Request: `board`, `return_digest`,
`review_digest`, `reason`, `request_key`; required `principal`; optional `ingress`,
`topic`, `sensitivity`, `declare_kinds`, `plan`, `identity`. `bridge_envelope`:
`{assemble: {operation: "review.join", bridge: "bridge/review-join/1"}}`.

**Declared loss (partial).** Only a single return is promoted. Spec C.3's
"join co-cause citing all returns", rival-return no-supremum handling, and the
completeness Reader predicate are not built. The "board record" is the log
itself: the join is an enacted act the fold reads as `joined`; no separate
record is written, nothing is posted or created. The adjust half of "adjust +
reason" is not modelled (nothing is adjusted).

**Refusals.**
| Case | Layer | Code / rule |
|---|---|---|
| return or review digest malformed | bridge-census | 710 |
| either digest names no recorded act | kernel | 603 |
| return not a valid return / review not a valid review of it | service | svc.not-a-return, svc.not-a-review |
| return's latest review is not an accept | service | svc.not-accepted |
| return already joined | service | svc.already-joined |
| reason empty | service | svc.reason-empty |
| principal not owner | service | svc.not-owner (kernel `702` if bypassed) |
| `join` kind undeclared | kernel | 712 |
| identical join | kernel | 611 |
| same key, changed payload | writer-census | conflict |
| backend unreachable | transport | unknown |

**Evidence status.** c10 enacted with two cites accepted for the owner, 702 for
claude, 611 on repeat; probed `d737036` 2026-12-19. Proven against the real
Writer: join in the full loop, svc.not-accepted for a cited refuse, for a
stale accept superseded by a later refuse, svc.already-joined, 603 ghost
return. Partial status is a decision about what is built, not a kernel limit.
