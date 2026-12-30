# dispatch.assign

**Purpose.** The board owner assigns an already-captured question or log note
to one named agent (claude, codex or muse) on one board. The capture is the
instruction; assignment adds who is expected to answer it.

**Stream compilation.** Verb ASSIGN, coordinate c124 (F1 S1 M1 O1 may D0),
phase `instant`, stratum `reported`. Reported on purpose: the spec marks
ASSIGN as conferring no authority, and an enacted ASSIGN refuses `500`
(F stratum mismatch, probed). The act is a record that the owner assigned;
it grants, delegates and births nothing (grants fold unchanged, probed).
Bridge id `bridge/dispatch-assign/1`; scope pin `{board, service: dispatch}`
(grants nothing).

**Role sources.**
- `s` = the board owner. The request must state `principal`; it is checked
  against the owner folded from genesis (`data.owner`), never defaulted, and
  refuses `svc.not-owner` on mismatch.
- `o` = `board` from the request.
- `k` = `dispatch`, a declared kind.
- `for` = `agent` from the request, one of claude/codex/muse, admitted on the
  board (ADMIT in the log).
- `m` = `{type: void}` (the may-limit is open; no limit is invented).
- `src` = `assemble-dispatch` (required for reported acts, `704` if absent).
- `cites` = `[capture_digest]`, bare.
- Identity: optional `identity` claim passed through to the envelope.

**Grant and ingress basis.** The recorder is the owner. Reported acts need no
grant, so authority for who may assign is the service rule that `s` is the
owner (probed: the kernel accepts a reported ASSIGN from claude). Facet acts
are NOTE c74 by the owner under the owner's open grant. Ingress caller is the
request's `ingress` (default `local`) and is part of the Writer request key.

**Predicate (optional).** `predicate` is a `cocause/1` object, specified in
[cocause-grammar.md](cocause-grammar.md), declared by the dispatcher and bound
into the act as `data.kernel.predicate`, so it is part of the dispatch's
identity and cannot change after returns arrive (a change is a new dispatch;
see review.join). Absent means the implicit single-return predicate and
`data.kernel` stays `{}`, so the bridge id stays `/1`. With a predicate,
`agent` is the lead and must be one of the role agents; every role agent must
be an admitted non-owner member (not limited to the three named agents:
sensors and witnesses may be members). The kernel tolerates and canonically
binds the field but does not interpret it (as for `facet_assertion`); service
and fold interpret it. `data.kernel` is exactly `{predicate}` or `{}`;
anything else makes the fold ignore the act.

**Allowed data and fields.** Request: `board`, `capture_digest`, `agent`,
`request_key`; optional `predicate`; required `principal`; optional `ingress`, `topic`, `sensitivity`,
`declare_kinds`, `plan`, `identity`. Anything else refuses `svc.field-undeclared`.
`kernel_checked`: `{}`. `bridge_envelope`: `{assemble: {operation:
"dispatch.assign", bridge: "bridge/dispatch-assign/1"}}`. `provenance_policy`:
`{source: "assemble-dispatch"}`.

**Declared loss.** There is no instruction text in the act; the instruction
is whatever the cited capture says (folded, not copied). No due date,
priority, or acceptance-by-agent exists in this compilation. An identical
re-dispatch (same owner, capture, agent) is the same canonical act and refuses
`611`; a deliberate re-dispatch needs a distinguishing field the kernel allows,
which this slice does not add. ASSIGN's `m` limit slot is unused.

**Refusals.**
| Case | Layer | Code / rule |
|---|---|---|
| capture digest not `sha256:<64 lowercase hex>` | bridge-census | 710 |
| capture digest names no recorded act | kernel | 603 |
| digest names a recorded act that is not a question/log-note capture | service | svc.not-a-capture |
| agent not claude/codex/muse (no predicate) | service | svc.agent-unnamed |
| predicate malformed, undeclared role/form, over limit | service | svc.predicate-invalid + `problems` [{path, reason}] |
| lead agent not among the role agents | service | svc.predicate-lead-not-in-roles |
| agent not admitted on the board | service | svc.agent-not-member |
| principal missing | service | svc.field-missing |
| principal is not the board owner | service | svc.not-owner |
| `dispatch` kind undeclared on the board | kernel | 712 |
| identical re-dispatch | kernel | 611 |
| missing request_key, unknown field | service | svc.request-key-required, svc.field-undeclared |
| same request key, changed payload | writer-census | conflict, nothing written |
| backend unreachable | transport | unknown |

**Evidence status.** Kernel verdicts for c124 reported (accepted, grants
unchanged), enacted (500), ghost cite (603), duplicate (611), missing src
(704), undeclared kind (712) observed on Stream `d737036` 2026-12-19; the
kernel tolerates and canonically binds extra `data.kernel` fields
(`predicate`), probed 2026-12-19, and refuses an envelope `bridge` object
that carries more than an id (so the predicate cannot live there). Proven
against the real Writer: the first slice's cases (updated for Stream
`50b9bec`, which now pre-declares our kinds, so 712 is shown on a board whose
opening declares only capture and facet-assertion), and predicate
declaration: bound into the act and listed back, malformed or undeclared
predicates refused naming path and reason with nothing written, weakening is
a new dispatch and nothing transfers, an identical predicate re-dispatch is
611, a forged amendment is ignored by the fold.
Authentication: `test_identity_real.py` (plan then signed call gives
`verified` for the main act, `label-only` for facets).
