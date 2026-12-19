# Bridge: genero.github_event / return / review / join
Purpose: record external GitHub events and lane returns as claims citing route; review/join via Dispatch vertical coordinates.
github_event NOTE c74 reported kind `external-event` src github. Trap ATTEST c10 overclaims external truth.
return NOTE c74 kind return; review GRADE c42/DISPUTE c11 kind review; join ATTEST c10 kind join. Traps RETURN c41, JOIN c72, ACCEPT c6.
Kinds route/external-event define_kind c18 if absent 712.
Current limitation: these Genero operations use the minimal `_cite` path;
they check only that the cited digest exists, not that it is a route, and do
not invoke the Dispatch/Review co-cause implementation. Genero review and
join do not check return membership, review state, or a completeness predicate.
An event after a join is recorded and leaves the fold state stable. A digest
absent from the log refuses. Do not treat this bridge as a qualified join.
Vectors tests as route bridge.
