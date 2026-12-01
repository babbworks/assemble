> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# `assembly api`: one versioned contract

`assembly api describe` lists every resource and action with its arguments and the command it equals. Every response is a `make-api/v1`
envelope: `{protocol, operation, ok, result}` or `{protocol, ok: false, error}`.

| Call | What it gives |
|---|---|
| `assembly api get state` | the whole-system snapshot (queue, backlog, store, ledger, gaps, desk, health) |
| `assembly api get feed --arg since=1d` | what changed, across every data asset and control record |
| `assembly api get desk.cards --arg status=open` | cards that need a person |
| `assembly api get desk.notes` | notes written on cards and where each was filed |
| `assembly api get gaps --arg type=relocation` | the gap register |
| `assembly api get store.entity --arg id=E0027` | one company with aliases, facilities, lineage, doubts, events, origin |
| `assembly api get store.doubts --arg state=open` | doubts and best-effort readings |
| `assembly api get assets` | every data asset with schema, integrity, size and latest backup |
| `assembly api get evidence.summary` | what we hold of every cited page |
| `assembly api get ledger.quality` | review outcomes by how each decision was made |
| `assembly api do desk.answer --from -` | record an answer (needs the paired session; the actor comes from it) |
| `assembly api do desk.consume --from -` / `desk.withdraw` | close a card (agent) |

Not offered here, on purpose: store changes (promote, merge, split, add, settle, migrate) keep their preview and plan-hash approval and run
only from `assembly store`; Dispatch freezing, execution and review decisions keep their own authenticated consoles. The API adds no second
implementation: a read calls the function its command calls, and a write goes through the same checks. A resource or action is added in
`assembly/api.py` and then appears in `describe`.
