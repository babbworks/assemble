> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Agent protocol — current extension

ABC123 0.2. `describe --json` is the complete current input-schema reference. New operations: relate, annotate, bundle, refine, mandate, revoke, decide, checkpoint, report, route and retire-route. New reads: recipes, compile, operating, resolve and impact. `serve` is a foreground local HTTP adapter; `import-make` prepares a core capture from a frozen source artifact.

Use `compile` to obtain a deterministic task packet and its actual refinement schema. Retain it with `bundle`. Submit selected changes and commentary dispositions with `refine`, preview them, then apply the exact plan. This is the external-agent reasoning loop; no embedded provider call or automatic execution is implied.

Decisions require an OS-owner-issued mandate whose UID, scope and permission match the actual process. Attribution is never authority. Adoption means internal authorization of a specific version, while counterpart acceptance remains unconfirmed. Reports carry dated evidence and expiry. Definitions, commitments and observed activity are independent.

See [the preparation/lifecycle guide](preparation-and-lifecycle.md). The following **historical 0.1 protocol notes** explain the unchanged draft operations; their statements that adoption/routing/browser operations are absent have been superseded by the qualified capabilities above.

---

# Agent interface

`python3 -m abc123 describe --json` is the generated input-schema and capability reference. The same service is importable as `abc123.service.Workspace`; clients do not write SQLite rows directly.

```python
from abc123.service import Workspace

workspace = Workspace('/absolute/path/to/company-data')
plan = workspace.plan('entity', {
    'kind': 'opportunity',
    'title': 'A possible new contribution',
    'details': {'uncertainty': 'Demand remains to be investigated'},
}, key='stable-request-key')
# Inspect plan. This is still a draft operation, not business-line affirmation.
receipt = workspace.apply(plan)
identity = receipt['primary']
```

Operations: capture, entity, contract, revise, propose. Read operations: entries, describe, info, list, show, history, trace, receipt, diff, architecture, audit. Unsupported actions fail explicitly. The service provides no execution, acceptance, adoption or publication operation.

Entity kinds are declared by `describe`. Data fields accept finite JSON and string object keys. Unknown top-level fields and duplicate JSON keys are errors. Source files are read as exact UTF-8 bytes before decoding, so newline conversion is avoided.

Architecture proposals have a title, optional capture_refs/source_refs and lists of objects and contracts. Every proposed element has a unique descriptive key. Contract participants reference existing actual identities or `@local-key` bindings. Several contracts may use the same capability. Internal cyclic relationships can be modeled; all objects are allocated together and no production dependency ordering is inferred.

Contract terms can remain incomplete. `definition_maturity` is sketch, structured or formal. Formal requires explicit purpose, scope, acceptance, exceptions and evolution text. This checks expression, not substantive sufficiency or authorization. The resulting data always records unadopted/inactive.

Revision input contains id and changes. Supply expected_revision as a positive integer, or `--expect` in the CLI. Exact capture originals and immutable batch proposals cannot be overwritten. Develop an alternative through another linked proposal instead.

Plan protocol `abc123-plan/v1` binds workspace, operation, normalized request, dependency versions/hashes and catalog hash. Plans allocate no identities. Apply is atomic. A result contains its primary identity and the exact written record snapshots. `replayed: true` means this is the retained result of an already completed request, not a newly executed operation.

`trace ID` returns the record's exact change events and retained plans, including the source versions consumed before any later source metadata changes. `receipt REQUEST_KEY` reads the original operation result. Use the recorded dependency revision with `show ID --revision N` when inspecting historical meaning.

`architecture` returns actual drafted elements grouped by kind, contract participant edges, flow edges and missing-term observations. It does not infer operating readiness or business viability. Sources, unknowns and alternative interpretations should be retained in captures, contract terms and details by the proposing human or agent.

The intended compact languages remain `ABC service-number system-letter contract-number operation-letter` and `123 line-letter service-number operation-letter contract-number`. No route codes are allocated or executed in 0.1. The entry catalog's semantic keys and displayed menu numbers are separate from these future codes.

ABC 0.3 adds work-request/work-result records, prepare-work, deliver-work, work-status, make-status and work-lens. `describe --json` retains full schemas. See [operational-providers.md](operational-providers.md) for exact preview/recovery behavior and owner-only provider configuration.
