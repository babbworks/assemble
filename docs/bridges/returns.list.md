# returns.list

**Purpose.** Show returns, each with its review and join state, newest
predominating per dispatch.

**Stream compilation.** None (fold). Not an act, not authorization.

**Role sources.** Fold inputs: NOTE c74 acts from `bridge/returns-submit/1`
whose principal equals the cited dispatch's `for`; GRADE c42 / DISPUTE c11
from `bridge/review-accept/1` / `bridge/review-refuse/1` by the board owner
citing that return; ATTEST c10 from `bridge/review-join/1` by the board owner
citing that return and one of its accept reviews; facet assertions as in
dispatch.list.

**Grant and ingress basis.** Reading grants and checks nothing.

**Allowed data and fields.** Request: `board`; optional `digest` (one
return), `dispatch_digest`, `agent`, `status`. Item: `digest`, `position`,
`dispatch`, `agent`, `text` | `material` {digest, bytes, state},
`role`, `counted` (this is its (role, agent) latest), `late`, `status` (returned | accepted | refused | joined | late), `latest_for_dispatch`
(bool), `review` {digest, verdict, reason, position} (latest on this return),
`reviews` count, `join` {digest, position} | null, `facets`, `principal`,
`request_key`, `authentication`; plus `ignored` and `fold`.

**Declared loss.** Review verdict is read from the coordinate (c42 vs c11),
reason from `m`. A refuse after an accept shows the later verdict
(latest predominates) until a join exists; after a join no review is
accepted (service rule). The co-cause set of "all returns" and the
completeness predicate are not computed.

**Refusals.** As dispatch.list (malformed digest 710 at bridge-census,
unknown field, backend unreachable → unknown).

**Evidence status.** As dispatch.list; plus long-text state
(`present-verified`, `unreadable`, `missing`, `unchecked`) and `latest_for_dispatch`
proven in the real-Writer loop.

Role, counted, late and the CAS states proven in the co-cause suite.
