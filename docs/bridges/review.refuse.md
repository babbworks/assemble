# review.refuse

**Purpose.** The board owner refuses one return, with a reason. The return
stays in the log; a new return from the agent can supersede it as current.

**Stream compilation.** Verb DISPUTE, coordinate c11 (F0 S0 M0 O1 is D1), phase
`instant`, stratum `enacted` (spec `deep-analysis.md` C.3: "DISPUTE reject").
Not REJECT c107: reported denial, not an enacted verdict. D1 but M0, so it is
not a secondary act and needs no secondary citation (probed accepted with an
ordinary cite). Bridge id `bridge/review-refuse/1`; scope pin
`{board, service: review}`.

**Role sources.** As review.accept except verb: `s` owner from genesis; `o`
board; `k` `review`; `m` text reason; `cites` `[return_digest]`.

**Grant and ingress basis.** Owner's open grant, as review.accept.

**Allowed data and fields.** As review.accept; `bridge_envelope` operation
`review.refuse`, verdict `refuse`, bridge `bridge/review-refuse/1`.

**Declared loss.** DISPUTE contests a cited claim; "refuse" is that dispute
plus the reviewer being the owner. It does not retract, void or supersede the
return (nothing in the kernel does). Whether the return still counts is the
fold's rule: a refused latest verdict makes the return `refused` and blocks
join until a later accept.

**Refusals.** As review.accept (svc.dispatch-unreturned, svc.not-a-return,
svc.already-joined, svc.reason-empty, svc.not-owner, 710, 603, 712, 611,
conflict, unknown).

**Evidence status.** c11 enacted by owner accepted, duplicate class as 611;
probed `d737036` 2026-12-19. Proven against the real Writer: refuse then
resubmit then accept then join (latest predominates, earlier return stays
`refused`), refuse after join refused svc.already-joined.

As review.accept.
