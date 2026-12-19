# Bridge: genero.route / list / reconcile
Purpose: route captured work to declared lane by declared rule; record routing, grant nothing.
Coordinate ASSIGN c124 reported kind `route` citing source. Traps: SEND c79 book quantity, may-relation delegate grants authority, ROUTE not a verb.
Rules declared data {match lane/topic/sensitivity, lane, completeness?}, first-match, no-match refuses naming tried, route binds rule id+version and normalized completeness predicate.
Sensitivity verified before routing: log fold authoritative (WriterLog.sensitivity_of — lowering only authorized + identity-verified assertor, raising from anyone, missing/unverified-only = private); caller sensitivity may only raise, never lower. Private/missing/unverified-lowering never external lane; refusal before adapter, layer:service, receipt names effective sensitivity + source (log-fold | synthetic-body on bare MemoryLog seam). Rule sensitivity match uses verified effective value.
Provider: /api/genero/* in provider.py dispatch table (GENERO_ROUTES) over BackendWriter/WriterLog; rules ASSEMBLE_GENERO_RULES JSON or default internal lanes + github recorded dry-run adapter (no real external writes); ASSEMBLE_GENERO_AUTHORIZED_ASSERTORS names verified lowering assertors. plan:true/list write nothing (no kind declarations); writes declare missing Genero kinds first.
Idempotency folds from log: same-key retry in a fresh one-shot provider process replays receipt, never re-dispatches/re-appends; changed payload conflicts.
Refusals undeclared lane, no rule, ghost source, sensitivity, completeness-invalid, conflict, adapter failure unknown/reconcile.
Vectors tests/test_genero.py + test_genero_qualification.py synthetic labelled, test_genero_real.py real Writer STREAM_REPO.
