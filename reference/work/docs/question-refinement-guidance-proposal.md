> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Question refinement guidance contract proposal

**Status:** design proposal only. It defines neither bank ownership nor
permission to write guidance or question changes.

## Purpose and boundary

Question refinement needs small reusable controls that let an agent improve
clarity while preserving owner intent. Guidance is versioned input to a
proposal; it is not question wording, a review decision, or permission to
change a bank. MAKE remains the owner of execution proposals and exact
question-revision links. The owning bank service remains the owner of wording
and acceptance.

## Proposed record

```json
{
  "contract": "assemble-question-guidance/v1",
  "guidance_id": "QG-company-default",
  "revision": 3,
  "scope": {"kind": "company", "id": "company-id"},
  "state": "active",
  "applies_to": {"lenses": ["companies"], "work_types": ["regional_news"]},
  "intent": ["Make the question answerable from observable evidence."],
  "preserve": ["Keep the reporting period explicit.", "Keep adopted geography."],
  "constraints": ["Do not imply causation from correlation."],
  "rewrite_controls": {
    "clarity": "high",
    "scope_change": "propose_only",
    "examples": [
      {"kind": "good", "ref": "private-guidance://example/1", "sha256": "EXACT_HASH"},
      {"kind": "avoid", "ref": "private-guidance://example/2", "sha256": "EXACT_HASH"}
    ]
  },
  "owner": {"kind": "company", "id": "company-id"},
  "created_at": "2026-11-20T12:00:00Z"
}
```

The owner service should validate bounded strings and arrays, stable IDs,
timezone-bearing timestamps, exact example hashes, and monotonically increasing
revisions. `state` should be `draft`, `active`, or `retired`; activating a
revision is an owner decision. An agent proposal records the exact guidance ID,
revision, and canonical hash alongside the exact source question ID, revision,
and profile hash. A changed guidance or source requires a new proposal preview.

## Agent use

1. Read the bank's active guidance and exact source question snapshot.
2. Select only applicable guidance; report missing or conflicting instructions
   instead of silently resolving them.
3. Draft a linked candidate question. Preserve meaning, declared period,
   geography, evidence expectations, and uncertainty. If achieving clarity
   would change scope, mark the proposed change explicitly.
4. Append a compact `agent-rationale` or `rewrite-request` context event to the
   existing MAKE question-context stream, binding the exact source revision and
   candidate hash. Do not store private chain-of-thought or duplicate full text.
5. Submit the candidate through the existing owner-review route. No agent
   action changes active bank wording or marks the candidate accepted.

## Tuning controls

Human owners need controls for intent, preservation constraints, prohibited
changes, clarity level, and examples. Each control is plain-language and
versioned; optional structured values constrain tool behavior, but do not
pretend that subjective quality is mechanically proven. Keep a short change
note on each revision so the owner can see what tuning changed and compare
outcomes later. Do not introduce weights or an opaque quality score in v1.

## Open decisions

- Q-AB-01: whether company/product banks reference common upstream questions or
  create reviewed variants, and whether project banks enter the first release.
- Q-AB-03: which fields are company defaults and which a bank owner may narrow
  or extend. The record above supports both scopes, but inheritance and
  precedence are deliberately unspecified pending this choice.
- Current-bank mapping: identify each existing MAKE bank's real owner and the
  migration/alias for its existing IDs and review history.

Until these are answered, this remains a candidate schema for review; keep the
current MAKE question and review flow unchanged. Operator UI remains parked.
