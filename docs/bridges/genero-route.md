# Bridge: genero.route / list / reconcile
Purpose: route captured work to declared lane by declared rule; record routing, grant nothing.
Coordinate ASSIGN c124 reported kind `route` citing source. Traps: SEND c79 book quantity, may-relation delegate grants authority, ROUTE not a verb.
Rules declared data {match topic/service/sensitivity/kind, lane, adapter}, first-match, no-match refuses naming tried, route binds rule id+version.
Current implementation matches lane and topic only; service, sensitivity and
kind rule fields are not evaluated. The requested sensitivity is not checked
against the source record. Do not enable real external adapters on this basis.
Sensitivity missing=private; private never external adapter; internal internal lanes only; refused before adapter layer:service.
Data kernel_checked source digest/kind/grant; envelope lane/rule/sensitivity; provenance adapter/external_id.
Refusals undeclared lane, no rule, ghost source, sensitivity, conflict, adapter failure unknown/reconcile.
Vectors tests/test_genero.py synthetic labelled, test_genero_real.py real Writer STREAM_REPO.

Facet outcome: once the route act is accepted, any refused or unknown facet
makes the route receipt `partial`; it includes the accepted route digest and
each facet outcome. A definite Writer refusal is `refused`, while a transport
or other unclassified exception is `unknown`. Repeating the request in the
same service process returns its cached receipt and does not retry facets or
the adapter. Durable receipt recovery and facet reconciliation across service
restarts are not implemented; `partial` does not mean the route was rolled back.
