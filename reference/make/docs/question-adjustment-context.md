> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Question adjustment context

Status: local first slice with synthetic contract coverage, 2026-11-21. This
small MAKE module stores concise reasoning or guidance attached to an exact
native question revision. It does not change the question, create a proposal,
review or accept wording, or alter a Preparation Bundle.

## Record shape and limits

Each event lives in
`<MAKE_DATA_ROOT>/question-adjustment-context/<Q-ID>/events.jsonl`. The JSONL
chain is append-only, hash-linked, serialized with a per-question lock and
rebuildable by `question-context state`. Reads and writes reject a symlink at
the journal, question folder or shared context folder. Each record pins the question
revision and profile hash, context type, compact text and text hash, actor,
sequence, prior event hash and event hash. Context text is limited to 500
characters to keep high-volume capture cheap. Use kinds `observation`,
`intent`, `constraint`, `owner-guidance`, `agent-rationale`, and
`rewrite-request`.

An unterminated final row is reported in state and plan output by its line and
byte count, without returning its contents. A planned append binds the tail's
hash and a recovery ID. Apply preserves the exact tail in an owner-only
`events.jsonl.partial-*` sidecar, syncs that file and its directory, then
truncates the incomplete row and appends the new event. If preserving the tail
fails, the journal is not truncated. A malformed newline-terminated row still
fails chain validation. Review a preserved sidecar manually; the system does
not infer that an incomplete row was an accepted context event.

This is an audit/context stream, not an AI transcript store. Record only the
small reusable signal needed by the next worker: what to clarify, what
constraint to preserve, or why a wording proposal was made. Keep long source
material and detailed candidate wording in their existing source artifacts or
native question records. Do not include hidden reasoning or repeat prompt and
response transcripts.

## Commands

```sh
assembly --root "$MAKE_DATA_ROOT" question-context state Q-ID --limit 10
assembly --root "$MAKE_DATA_ROOT" question-context state Q-ID \
  --before-sequence 31 --limit 10
assembly --root "$MAKE_DATA_ROOT" question-context plan Q-ID --revision REV \
  --kind rewrite-request --text "Clarify the measurement period; retain the adopted region boundary." \
  --actor agent:codex --key stable-context-key > CONTEXT_PLAN.json
assembly --root "$MAKE_DATA_ROOT" question-context apply CONTEXT_PLAN.json --plan-sha256 PLAN_HASH
```

The plan checks the current native question revision and hash. Apply rechecks
both and the event-chain head; stale questions or concurrent context writes
require a fresh plan. The key is idempotent. Actor text is attribution, not
authentication. The module is intentionally separate from the native question
profile and any future Operator review surface.

State validates the complete hash chain but returns at most ten events by
default. Use `--limit` (maximum 100) and the returned `next_before_sequence`
with `--before-sequence` to page older context. The response always includes
the exact count of complete events and current chain head, so a short page
cannot be mistaken for the complete history. State, plan and apply validate
the journal as a stream; plan/apply retain only the set of idempotency keys
and the matching replay event, not every event body or the complete raw file
in memory. State
retains only its requested page plus the key set needed to detect duplicate
keys. This bounds page output and event-body memory, but validation still reads
the full journal and has no index, so time and key-set memory grow linearly with
the complete per-question history.

## Wording proposals and review

To propose wording, use the existing Preparation Bundle operation to create a
new linked question record, leaving the source question intact. Then include
`--candidate-question CANDIDATE_Q_ID` in the context plan. The plan verifies
that the candidate names this source question and binds its exact profile
hash. The new question record is the full candidate artifact; the context
stream stores only compact rationale and adjustment constraints. Keep review
on the native proposed question and its exact content hash. Acceptance,
rejection, retirement or supersession remains in MAKE's native review
workflow.

The bank hygiene report remains a derived report; it is not changed by context
events. Company/product bank ownership is a follow-up contract. Operator UI for
question edits/review remains parked until system work is complete.
