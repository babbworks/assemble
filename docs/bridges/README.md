# Dispatch / Returns / Review bridge records

Status: written 2026-12-19 before any service code, from probes of the real
gen-spec-2 kernel (Stream `d737036`, reference pack kernel) on a disposable
board. Each record is the contract its implementation and tests answer to.
If code and record disagree, the record is wrong or the code is; fix one and
say which.

| Operation | Record | Compiles to | Status |
|---|---|---|---|
| dispatch.assign | [dispatch.assign.md](dispatch.assign.md) | ASSIGN c124, reported | available |
| dispatch.list | [dispatch.list.md](dispatch.list.md) | none (fold) | available |
| returns.submit | [returns.submit.md](returns.submit.md) | NOTE c74, reported | available (long text via Stream CAS HTTP) |
| returns.list | [returns.list.md](returns.list.md) | none (fold) | available |
| review.accept | [review.accept.md](review.accept.md) | GRADE c42, enacted | available |
| review.refuse | [review.refuse.md](review.refuse.md) | DISPUTE c11, enacted | available |
| review.join | [review.join.md](review.join.md) | ATTEST c10, enacted (promotion of a NOTE) | available; co-cause set under a declared predicate, grammar in [cocause-grammar.md](cocause-grammar.md) |
| review.list | [review.list.md](review.list.md) | none (fold) | available |

No operation is unmapped. Three verbs that look nearer by name were rejected
because the spec names them as traps (`design/gen-spec-2-reference-pack/
reference/deep-analysis.md` C.2): RETURN c41 is an enclosure, not a result;
JOIN c72 is enrolment, not a join barrier; ACCEPT c6 is a book act, not
consent. REJECT c107 is a reported denial, not an enacted verdict, so refusal
uses DISPUTE.

## Conventions shared by every record

**Outcomes** are never flattened: `accepted`, `refused`, `partial`,
`unknown`. A refusal carries `layer`: `kernel` (a gen-spec-2 verdict, numeric
`code`), `writer-census` (Writer envelope shape, no numeric code),
`bridge-census` (this bridge's input form; code 710 where the law names it),
`backend-access` (the Writer answered but refused the caller, for example a
wrong token: HTTP status in `rule`, nothing judged), or `service` (a rule of
this service the kernel cannot judge; `code` null and a symbolic `rule`).
Unreachable or unreadable backend is `unknown`, never one of these. Service refusals happen before any act exists, so the
Writer does not journal them; they are deterministic folds of the log and
repeat identically.

**Service rules exist because reported acts are record-only.** The kernel
accepts a reported ASSIGN from a non-owner, a return from the wrong agent, an
ASSIGN naming a non-member, and a review aimed at a dispatch (all probed).
The service refuses these before submit, and the fold ignores any such act
found in the log (listed under `ignored`, never counted).

**Principal is required, never defaulted.** Owner operations (assign,
review.*) take `principal` in the request and refuse unless it equals the
board owner folded from genesis. Absence of a principal is not the owner
(law 7). The agent on returns.submit is likewise the stated principal. Both
are claims: the receipt says `label-only` unless a Bonjour claim in
`identity` verifies at the Writer. Binding a request to a verified caller is
Bonjour's boundary, not built here.

**Each operation is several acts, each judged separately**: one main act and
three facet-assertion acts (`topic`, `service`, `sensitivity`). Facets are
separate NOTE c74 reported acts, `k=facet-assertion`, `data.kernel.
facet_assertion {target_digest, facet, value}`, citing the main act's
canonical digest. They grant, post and birth nothing. Main act refused: no
facets attempted. Main accepted and any facet refused or unknown: `partial`
and the main act stands. `service` is fixed per operation (`dispatch`,
`returns`, `review`); `sensitivity` defaults to `private`; `topic` defaults to
`dispatch` (returns) or `review`; all three must be in the Stream-declared
vocabularies. Latest facet assertion predominates in the fold, honoured only
from the board owner or the target's own principal.

**Digests**: every digest in a request is exactly `sha256:<64 lowercase
hex>`; bare or uppercase refuses `710` at `bridge-census`. The act digest in
every receipt, chain record, frame and citation is the canonical
submitted-bytes digest. Citations are written bare in `cites` (Stream's
facet convention) and tagged everywhere else.

**Idempotency**: the Writer request key is `<operation>:<ingress>:<request_key>:<subkey>`
with subkey `act` or `facet:<name>`. `request_key` is required (no generated
keys: they defeat idempotency); `ingress` defaults to `local`. A retry whose
envelope matches the earlier one returns the earlier receipt (`replayed:
true`) and resumes any facet acts that never settled. The same key with a
changed envelope is refused as `conflict` (layer `writer-census`) and writes
nothing. `unknown` is never retried by the service; the caller retries with
the same key, and the service looks the key up in the log before submitting.

**Data buckets** are closed to `kernel_checked` (`data.kernel`),
`bridge_envelope` (`data.bridge`) and `provenance_policy` (`data.provenance`).
Everything this vertical needs to fold is in kernel-visible roles (`s o k m
for src`, `cites`, `c`) because the Writer's canonical act bytes and the
Assemble export carry exactly those; `data.kernel` is `{}` and
`data.bridge` holds only `{assemble: {operation, bridge}}` for readers. A
request field outside the declared list refuses `svc.field-undeclared`.

**Kinds** (`dispatch`, `return`, `review`, `join`, plus `facet-assertion`)
are board-scoped KIND-01 declarations. An undeclared kind refuses `712` at
the kernel in every phase and stratum, including reported. The service never
declares silently: the owner may pass `declare_kinds: true` on `dispatch.assign`
or `review.*`, which submits one `define_kind` c18 act per missing kind under
the owner's grant, each with its own receipt. Returns never declare.

**Authentication** is per act, and is the Writer's own: `verified` for a
signed Bonjour claim checked against a trusted operator key, `label-only`
otherwise. Named agents (claude, codex, muse) are not independently
authenticated; the operator key signs. A Bonjour claim binds one exact
envelope, and this service builds the envelope, so signing takes two calls:
`plan: true` runs the service rules and the Writer's own `preview`, writes
nothing, and returns the exact main-act `envelope` (plus `kernel_preview`
and `missing_kinds`); the caller signs it and repeats the request with
`identity`. Only the main act can be signed this way. Facet acts carry the
main act's digest, so they cannot be pre-signed and their receipts say
`label-only`; declaration acts likewise. Folds cannot recover `verified`
from the log export, so list items say `label-only` or
`claimed-unverified` and the receipt is the authority.

**Statuses.** Dispatch: `assigned` (no return), `returned` (returns exist,
predicate not satisfied), `satisfied` (the counted returns meet the
predicate, awaiting a join), `joined`. This replaces the first slice's
`accepted`/`refused` dispatch statuses, which only made sense for one
return; a refused return now leaves the dispatch `returned` with the
shortfall naming what is missing. Return: `returned`, `accepted`, `refused`,
`joined` (in the joined co-cause set) or `late` (arrived after the join).

**Co-cause joins** are declared data, not code: a `cocause/1` predicate bound
into the dispatch act, specified in [cocause-grammar.md](cocause-grammar.md), names roles
and member classes, never act digests; the join cites the dispatch and the
returns that satisfy it, and the fold re-judges every join at its log
position, so a raw join the kernel accepted but the predicate does not
satisfy is listed under `ignored` and changes nothing.

**Source of truth**: the Stream log. List and read are folds of the Writer's
`export-assemble` journal; nothing is stored here, no second status
authority. Latest return per dispatch, latest review per return, and latest
facet assertion predominate; every earlier act stays in the log.
