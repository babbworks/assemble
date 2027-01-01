# Question bank service

Code: `bank/`. Reusable questions and named groups of them.

| Operation | Needs | May give |
|---|---|---|
| `/api/bank/add` | text | answer, choices, thing_kind, sensitivity |
| `/api/bank/answer_kind` | question, answer | choices, thing_kind |
| `/api/bank/revise` | question, text | |
| `/api/bank/retire` | question, reason | |
| `/api/bank/group` | name, questions | |
| `/api/bank/regroup` | group, questions | |
| `/api/bank/list` | board | all |
| `/api/bank/get`, `/groups`, `/duplicates` | board (get: question) | |

**Kinds of answer:** text, number, datetime, choice, thing, file. A question
without one is a draft.

**Guarantees:** wording never changes; a revision is a new question linked to
the old one. A group keeps its order and reports members since retired or
replaced. Duplicates are reported, never merged. A current question can be
dispatched or bundled directly; a retired or replaced one is refused.

**Retry:** the same request_key writes once.

**Limits:** wording 1 to 800 bytes; 40 choices of 200 bytes; 40 questions a
group. Wording is stored in the log itself, also when private. Defaults and
pre-given answers belong to services and contracts, not to the bank.
