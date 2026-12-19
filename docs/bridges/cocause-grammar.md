# Co-cause predicate grammar `cocause/1`

Status: written 2026-12-19 before code. A predicate is **declared data**:
one JSON object bound into the dispatch act, composed from four forms. No
case gets code; thousands of variations are data. The kernel knows nothing
of it. The service evaluates it, the fold re-evaluates it, and both refuse by
naming what is missing.

## Instance

```
{ "grammar": "cocause/1",
  "roles":  { "<role>": { "agents": ["<member>", ...] }, ... },
  "rule":   <expr>,
  "counts": "accepted" | "returned",      // default "accepted"
  "separate": true | false }              // default false
```

- `roles`: each role names the admitted board members who may fill it (never
  the owner, never act digests). A return fills one role.
- `counts`: whether a return counts only when the owner's latest review of it
  is accept (`accepted`), or as soon as it exists (`returned`).
- `separate`: role agent sets must be pairwise disjoint, so one member cannot
  fill two roles (code and audit by the same hand). Checked at assign.

## Expressions

| Form | Meaning | Satisfied when |
|---|---|---|
| `{"role": r}` or `{"role": r, "min": k}` | k distinct members counted in role r (k ≥ 1, default 1) | counted(r) ≥ k |
| `{"all": [e, ...]}` | every sub-expression | all satisfied |
| `{"any": [e, ...]}` | either suffices | at least one satisfied |
| `{"n_of": {"n": n, "of": [e, ...]}}` | threshold, 1 ≤ n ≤ len(of) | at least n satisfied |

`all`/`any`/`n_of` nest. Composition keeps replay mechanical: evaluation is a
pure function of the counted returns, and a failure names its cause, so
composition is kept (not flattened).

Limits (refuse beyond): depth 4, 32 expression nodes, 16 roles, 16 agents per
role, `min` and `n` ≤ 16, predicate ≤ 4,096 canonical bytes. Role names:
`[a-z][a-z0-9_-]{0,31}`. A role must be declared and referenced; an unknown
form, unknown field, undeclared or unreferenced role, empty list or bad count
is malformed.

## Counting

A return counts toward its role when it is a recognised return of this
dispatch (see returns.submit), its role is declared, and its agent is listed
for that role. Per (role, agent) only the **latest** return counts, so a
duplicate is never counted twice and a resubmission replaces its predecessor.
With `counts: accepted`, the counting return must also have the owner's
latest review = accept; a return awaiting review is reported as `awaiting`.
A dispatch with no predicate has the **implicit predicate**: one role
`result` listing the lead agent, rule `{"role": "result"}`, counts
`accepted`; its returns carry no role.

## Shortfall (the named refusal)

Satisfied evaluates to `null`. Otherwise a tree naming what is missing:

- leaf: `{"role": r, "have": h, "need": k, "awaiting": a}`
- all: `{"all": [shortfall of each unsatisfied child]}`
- any: `{"any": [shortfall of every child]}`
- n_of: `{"n_of": {"need": n, "met": m, "unmet": [shortfall of each unsatisfied child]}}`

`awaiting` is the number of returns in the role that would count if accepted.

## What it cannot express (limits, stated)

Time (windows, deadlines, expiry of a return), order (A before B), weights,
negation (a role that must be absent), per-return content conditions, cross
dispatch conditions, and matching that lets one member fill any of several
roles under distinctness (only `separate` with disjoint sets is supported).
Authoring UX is out of scope. Adding a form is a grammar version, not a
case.

## Vectors

Machine-readable in `vectors/cocause.json` and run by the pure evaluator
tests (supporting) and, for the four named cases, by the real Writer.
Returns are in log order; `a` = accepted by the owner's latest review, `-`
= not reviewed, `r` = refused.

| Id | Predicate (abridged) | Returns | Result |
|---|---|---|---|
| V01 | all[code,audit,witness] | c:a, au:a, w:a | satisfied |
| V02 | same | c:a, au:a | all → witness 0/1 |
| V03 | same | c:a, au:a, w:- | witness 0/1 awaiting 1 |
| V04 | same, counts returned | c:-, au:-, w:- | satisfied |
| V05 | role rev (r1,r2,r3) min 2 | r1:a, r1:a | rev 1/2 (duplicate counted once) |
| V06 | n_of 2 of [rev1,rev2,rev3] | rev1:a, rev3:a | satisfied |
| V07 | same | rev2:a | n_of need 2 met 1, unmet rev1, rev3 |
| V08 | any[sensor_a, sensor_b] | sensor_b:a | satisfied |
| V09 | same | none | any → both 0/1 |
| V10 | same | sensor_a:a, sensor_b:a | satisfied (benign race) |
| V11 | all[sup min 2, qa, any[safety, plant]] | sup1,sup2,qa,plant | satisfied |
| V12 | same | sup1,qa,safety | sup 1/2 |
| V13 | rev min 2, a return by a non-listed agent | r1:a, x:a | rev 1/2 (x not listed) |
| V14 | audit, return in an undeclared role | au:a, ghostrole:a | audit counted; other ignored |
| V15 | code, resubmitted after refuse | code:r, code:a | satisfied (latest) |
| V16 | code, resubmitted after accept | code:a, code:- | code 0/1 awaiting 1 (latest predominates) |
| V17 | nested any[all[a,b], c] | a:a, b:a | satisfied |
| V18 | same | a:a | any → all → b 0/1; c 0/1 |

Malformed vectors (each refuses `svc.predicate-invalid`, naming path and
reason) are in the same file: unknown form `xor`, empty `all`, `min` 0,
`n` greater than the list, undeclared role in the rule, unreferenced declared
role, overlapping agents under `separate`, depth 5, 33 nodes, the owner
named as an agent, counts `maybe`, extra field.
