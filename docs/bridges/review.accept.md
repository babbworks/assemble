# review.accept

**Purpose.** The board owner judges one return acceptable, with a reason.

**Stream compilation.** Verb GRADE, coordinate c42 (F0 S1 M0 O1 is D0), phase
`instant`, stratum `enacted`. GRADE is the spec's own recording form for a
quality judgement (`deep-analysis.md` C.3: "review GRADE c42/ATTEST c10
enacted"). Enacted, so it needs authority: the owner's open grant covers it,
and `claude` signing the sibling ATTEST is refused `702` (no grant), probed.
Not ACCEPT c6 (a book act, not consent). Bridge id `bridge/review-accept/1`;
scope pin `{board, service: review}`.

**Role sources.** `s` = board owner from genesis (request `principal` must
match); `o` = `board`; `k` = `review`; `m` = `{type: text, value: <reason>}`;
`cites` = `[return_digest]`, bare. No `src` (enacted; the kernel accepts the
act without one and `src` is not invented for it).

**Grant and ingress basis.** The owner's genesis grant (`actions: OPEN`,
scope boundary = board). Agents hold no `grade` grant and cannot review.
Reviewing your own work is therefore impossible for agents by authority, not
by a rule here.

**Allowed data and fields.** Request: `board`, `return_digest`, `reason`,
`request_key`; required `principal`; optional `ingress`, `topic`, `sensitivity`,
`declare_kinds`, `plan`, `identity`. `kernel_checked`: `{}`. `bridge_envelope`:
`{assemble: {operation: "review.accept", bridge: "bridge/review-accept/1",
verdict: "accept"}}`. `provenance_policy`: `{source: "assemble-review"}`.

**Declared loss.** GRADE has no accept/refuse content of its own: "accepted"
is carried by the coordinate plus the owner as reviewer, and the `bridge`
bucket's `verdict` is a reader hint the fold does not trust. No scoring,
rubric, or partial acceptance. No effect on books, grants or members.

**Refusals.**
| Case | Layer | Code / rule |
|---|---|---|
| return digest malformed | bridge-census | 710 |
| return digest names no recorded act | kernel | 603 |
| digest names a dispatch that has no return | service | svc.dispatch-unreturned |
| digest names another recorded act that is not a valid return | service | svc.not-a-return |
| return is in the joined co-cause set | service | svc.already-joined (a late return of a joined dispatch may still be reviewed) |
| reason empty | service | svc.reason-empty |
| principal not the owner | service | svc.not-owner (kernel `702` if bypassed) |
| `review` kind undeclared | kernel | 712 |
| identical review (same return, same reason) | kernel | 611 |
| same key, changed payload | writer-census | conflict |
| backend unreachable | transport | unknown |

**Evidence status.** c42 enacted by owner accepted; duplicate 611; GRADE
aimed at a dispatch accepted by the kernel (so `svc.dispatch-unreturned` is
load-bearing); an agent signing a review is refused 702 by the kernel; all
probed `d737036` 2026-12-19. Proven against the real Writer: accept in the
full loop, svc.dispatch-unreturned writes nothing, 603 ghost return,
svc.not-a-return, svc.already-joined, agent review refused 702 when sent
raw, svc.not-owner.

Late-return review allowed after a join, joined co-cause member refused `svc.already-joined`: co-cause suite.
