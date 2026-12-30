# dispatch.list

**Purpose.** Show what has been dispatched on a board and where each
dispatch stands, with latest-predominates folds and no stored status.

**Stream compilation.** None. Not an act, not authorization. Fold of the
Writer's `export-assemble` journal for the board. Coordinate, phase and
stratum: not applicable.

**Role sources.** Not applicable (no act). Fold inputs: ASSIGN c124 acts from
`bridge/dispatch-assign/1` whose principal is the board owner and whose
`for` names an admitted agent; returns and reviews folded onto them (see
returns.list); facet assertions (owner or target principal only).

**Grant and ingress basis.** Reading grants nothing and checks nothing; the
operation reveals what the backend token already reveals. Sensitivity is a
facet shown, not a filter on who may read (no read authority is built).

**Allowed data and fields.** Request: `board`; optional `digest` (one
dispatch), `agent`, `status`, `topic`, `sensitivity`. Output item: `digest`,
`position`, `board`, `agent`, `capture` {digest, kind, text|material},
`status` (assigned | returned | satisfied | joined; changed from the first slice, where one return gave accepted/refused), `predicate`, `satisfied`, `shortfall`, `counted` (return digests that count), `join`, `rival_joins`, `returns`
count, `latest_return` digest, `facets`, `principal`, `request_key`,
`authentication`. Plus `ignored` (well-formed-looking acts the fold rejected,
each with a reason) and `fold` {source, acts, head}.

**Declared loss.** Status is derived: the status of the latest return's
lifecycle, or `assigned`. Earlier returns and reviews stay visible under
returns.list only. Capture text over 1,024 bytes is a CAS digest;
its text is shown only when a CAS port is configured and the bytes verify.
Authentication shows `label-only` or `claimed-unverified`; `verified` exists
only on the act receipt, because the export does not carry verification.

**Refusals.**
| Case | Layer | Code / rule |
|---|---|---|
| unknown request field | service | svc.field-undeclared |
| digest filter malformed | bridge-census | 710 |
| backend unreachable or journal fails verification | transport | unknown (no items) |

**Evidence status.** Fold input form (canonical bytes, envelope context,
COMMIT markers) inspected on `d737036` 2026-12-19. Proven against the real
Writer: fold state after every step of the loop, filters (agent, status,
sensitivity), `ignored` for forged acts, owner's facet value not overridable by
an agent, third-party facets ignored. Synthetic: backend down is unknown,
damaged journal is unknown, poisoned entries ignored.

Predicate, shortfall, counted set, join and rival joins proven in the co-cause suite; CAS states as for returns.submit.
