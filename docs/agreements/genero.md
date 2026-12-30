# Genero routing

Code: `provider/genero.py`, `genero_routes.py`.

Operations under `/api/genero/`: `route`, `accept`, `github_event`, `return`,
`review`, `join`, `reconcile`, and `list`. Writes need a request_key.

**Outcomes:** `accepted`, `refused`, `unknown`. `plan: true` answers `plan`,
echoes the body and writes nothing.

**Rules:** routing rules are declared data (`ASSEMBLE_GENERO_RULES`). Sensitivity
is read from the log; only a verified, authorised assertor can lower it. A join
must meet the route's completeness rule.

**Retry:** same request_key; repeats are found from the log, and a changed request
under a used key is refused.

**Leaves out:** the GitHub lane adapter is a recorded dry run with no external
writes. Its joins and completeness rules are separate from `cocause/1`.
