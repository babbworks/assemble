# Preparation service agreement

**Purpose:** settle what is being asked before anyone is sent to answer it.
Stream captures a question and keeps its text; this service records the rest.

| Operation | Needs | May give |
|---|---|---|
| `/api/preparation/revise` | question, revision (both captured) | |
| `/api/preparation/review_question` | question, decision (accept, rework, reject) | |
| `/api/preparation/bundle` | purpose, outcomes, questions (question, framing) | revises |
| `/api/preparation/review_bundle` | bundle, decision | |
| `/api/preparation/dispatch` | bundle, agent | |
| `/api/preparation/list` | board | |

**Guarantees:** a revision is a new capture linked to the original, which stays.
A review is of one exact wording or one exact composition. Accepting questions
does not accept a bundle. A bundle is `ready` only when it and every question in
it are accepted, none has been revised since and it has not been replaced. Only
a ready bundle is dispatched, and repeating the request assigns nothing twice.
`dispatch.assign` can still be called directly on a single question.

**Limits:** 40 questions a bundle; purpose, outcomes and framing are 1 to 800
bytes. Outcomes are `accepted`, `refused`, `partial` or `unknown`.

The rules of review follow MAKE's preparation bundles (`assembly/preparation.py`,
`docs/preparation-bundles.md`); no code is shared.
