# Bridge: genero.github_event / return / review / join
Purpose: record external GitHub events and lane returns as claims citing route; review/join via Dispatch vertical coordinates.
github_event NOTE c74 reported kind `external-event` src github. Trap ATTEST c10 overclaims external truth.
return NOTE c74 kind return; review GRADE c42/DISPUTE c11 kind review; join ATTEST c10 kind join. Traps RETURN c41, JOIN c72, ACCEPT c6.
Kinds route/external-event/return/review/join/acceptance define_kind c18 if absent 712.
Join completeness: declared predicate data on route body or matched rule (body wins), bound normalized into route act — {"mode":"all"|"any"|"n-of-m"|"roles","n":int,"m":int,"expect":[name|{name/role/lane/principal/id}]}; undeclared defaults any one return. Each return satisfies at most one expect entry (no double-counting a co-cause). Early join refuses rule join-incomplete naming present/missing, not idempotency-stored, retryable same request_key. First satisfying join is producer (binds present + return_digests); benign late duplicate return / repeat join stable — original join digest, no second join act, state stays joined; Writer exact-duplicate refusal on a late return folds to the existing act.
Late event after join recorded, fold state stable. Ghost route refuses.
Vectors tests as route bridge.
