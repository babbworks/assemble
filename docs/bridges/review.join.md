# review.join

**Purpose.** The board owner promotes a dispatch's **co-cause set** into the
board record: the returns that together satisfy the dispatch's predicate
(code + audit + witness, two reviewers, either sensor, a sign-off role set).
The join is one enacted act that cites the dispatch and every return in the
set (and, when the predicate counts accepted returns, each return's accept
review). Supersedes the single-return join of the first slice.

**Stream compilation.** Verb ATTEST, coordinate c10 (F0 S0 M0 O1 is D0), phase
`instant`, stratum `enacted`: spec §6.2 promotion ("an enacted act, with
authority, same relation/class, adjust + reason, once"); ATTEST c10 is NOTE
c74 with the F bit flipped. Not JOIN c72 (enrolment). No new verb, no kernel
rule: the kernel sees an enacted attestation that cites acts; that those acts
satisfy a predicate is judged by the service and re-judged by the fold.
Bridge id `bridge/review-join/2`; scope pin `{board, service: review}`.

**Role sources.** `s` owner (request `principal`, required, checked against
genesis); `o` board; `k` `join`; `m` text reason (required: promotion needs a
reason); no `src`. `cites` (bare) = `[dispatch, return_1..return_n]` followed,
when the predicate's `counts` is `accepted`, by the accept review of each
return in the same order. `data.kernel` = `{}`.

**Grant and ingress basis.** The recorder is the owner; the owner's open
grant covers `attest`; ingress caller is `ingress` (default `local`) in the
Writer request key.

**Decision: acceptance is a predicate input, not a gate.**
Whether a return counts is a per-return property the owner sets by review, and
"two reviewers" means two *accepted* ones, so `counts: accepted` (default)
makes acceptance part of counting and `counts: returned` drops it. A separate
gate would need its own all/any semantics and would duplicate the grammar.
The owner's open grant covers `attest`; an agent signing it is refused `702`
by the kernel (proven in the first slice).

**Allowed data and fields.** Request: `board`, `return_digests` (list),
`reason`, `principal`, `request_key`; `review_digests` (list, one per return,
same order) required iff the dispatch counts accepted; optional `ingress`,
`topic`, `sensitivity`, `declare_kinds`, `plan`, `identity`. `dispatch_digest`
is not asked: it is read from the returns, which must all name one dispatch.
Single-return form: `return_digest` + `review_digest` are accepted as the
one-element lists, never mixed with the list form.

**Join rules (service, re-judged by the fold at the join's log position).**
1. The cited set has no duplicates and every member is a recognised return of
   one dispatch.
2. Per (role, agent) at most one member, and it is that pair's **latest**
   return (so a duplicate is never counted twice and a superseded return
   cannot be cited).
3. Under `counts: accepted`, each member's latest review is accept and the
   cited review is that review.
4. The set satisfies the predicate. Otherwise refuse, naming the shortfall
   (see the grammar record).
5. The dispatch is not already joined. The first valid join by log position
   stands; a later one is a **rival join**: the fold lists it under
   `rival_joins` instead of letting it win silently (spec §7.2: rival acts
   never silently win), and state stays `joined` on the first.
A return arriving after the join is recorded as `late`, never re-promotes, and
changes no state. Reviews of late returns are allowed and recorded.

**Predicate change after returns arrive: a new dispatch, not an amendment.**
The predicate is in the dispatch act's canonical bytes, so it is part of that
act's identity; a weaker predicate is a different dispatch with a different
digest. Returns cite their dispatch, so returns to the old dispatch do not
count toward the new one, and the old dispatch keeps its own predicate. An
amendment act would need a kernel verb that does not exist for this purpose
(inventing one is forbidden) and would make "which predicate applied when"
depend on order. Cost: returns must be collected again under the new
dispatch. Nothing weakens silently, and a forged amendment is just another
act the fold does not recognise.

**Declared loss.** The "board record" is the log: the join is an enacted act
the fold reads as `joined`; nothing is posted, created or adjusted (the
"adjust" half of §6.2 is not modelled). Predicate satisfaction is judged by
the service and fold, not the kernel: the kernel would accept a raw join that
cites anything resolvable, and a raw non-owner or unsatisfied join is ignored
by the fold (listed with its reason). Once-only promotion rests on the single
Writer log order, not on kernel law (see Fuse evidence). Time, order,
weights, negation and cross-dispatch conditions are not in the grammar.

**Refusals.**
| Case | Layer | Code / rule |
|---|---|---|
| a digest malformed | bridge-census | 710 |
| a cited digest names no recorded act | kernel | 603 (whole join; service evaluation skipped) |
| cited act is not a return / is ignored (wrong role, wrong agent) | service | svc.not-a-return (reason from the fold) |
| returns from different dispatches | service | svc.mixed-dispatch |
| a digest listed twice | service | svc.duplicate-cocause |
| two members for one (role, agent) | service | svc.duplicate-counted |
| member is superseded or not the counting return | service | svc.not-counted |
| review missing, not that return's latest accept, or lists differ in length | service | svc.review-required |
| predicate unsatisfied | service | svc.predicate-unsatisfied + `missing` |
| dispatch already joined | service | svc.already-joined |
| reason empty; principal missing or not owner | service | svc.reason-empty, svc.field-missing, svc.not-owner |
| `join` kind undeclared | kernel | 712 |
| identical join act | kernel | 611 |
| same request key, same payload | idempotent | earlier receipt, `replayed: true` |
| same request key, changed payload | writer-census | conflict, nothing written |
| new request key after joined | service | svc.already-joined (even for an identical set) |
| backend unreachable | transport | unknown |

**Partial → available.** Declared `available` only because the cases in the
grammar record run end to end on the real Writer (see tests). Facet acts stay
label-only and declaration acts likewise.

**Fuse C010 evidence (either-suffices), recorded not patched.** For: the
service plus single-writer log order give a stable outcome: the first valid
join stands, a late sufficient return is recorded and harmless, no double
promotion, and rivals are shown. Against: the kernel gives no protection. A
second join citing a different sufficient return is a distinct act the kernel
accepts (only an identical act refuses 611), so either-suffices fits no §7.2
form; "first" is the Writer's arrival order, and a replay in canonical order
of independent acts is not guaranteed to pick the same winner. No spec text
or kernel verb was changed.

**Evidence status.** Single-return join probed in the first slice
(c10 enacted accepted for owner, 702 for an agent, 611 on repeat, Stream
`d737036`); recognised still as bridge `review-join/1`. Co-cause joins proven
against the real Writer (Stream `50b9bec`) in
`provider/tests/test_cocause_real.py`:
(a) code+audit+witness all-of: early join refused naming `witness 0/1`, then
accepted, dispatch `joined`, join cites `[dispatch, returns..., reviews...]`;
(b) 2-of-3 reviewers: early refused with `need 2, met 1, unmet rev1, rev3`,
accepted, a third return after the join recorded `late`, a second service
join refused `svc.already-joined`, and a raw rival join the kernel accepts
is shown under `rival_joins` with state unchanged;
(c) either sensor, `counts: returned`, members `s1`/`s2` (not the named
agents): either suffices, late second recorded, no double promotion;
(d) factory sign-off all[sup min 2, qa, any[safety, plant]]: `sup 1/2`
refusal, duplicate counted once, superseded return not citable, joined.
Each case: receipts and log positions agree and the Writer chain verifies.
Negatives: malformed/undeclared predicates, role spoofing through data
fields, weakening, ghost 603, duplicate co-cause, re-join idempotent vs new
key, mixed dispatches, review required, raw unsatisfied join ignored by the
fold, agent join 702.
