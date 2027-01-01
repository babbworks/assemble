# Bridge: tracking.decide / list / item / awaiting / export

Purpose: work/decision state over dispatch, Genero, Publishing and
Filing folds. Tracking stores nothing: list/item/awaiting/export are
derived folds labelled `derived: true`, every state drills to events
(op + act digest + position). Replay is truth.

Only write: tracking.decide — ATTEST c10 enacted, kind `decision`,
citing subject_digest, verdict adopt/reject/park in bridge bucket.
Trap check: ACCEPT c6 is a book act, not consent/decision; DECIDE and
APPROVE are not Verb Table verbs; GRADE c42 reviews work product, not
an owner decision; NOTE c74 reported would not cross. Decision grants
nothing; board grants govern who may submit.

Data buckets: kernel_checked subject citation/kind/grant; bridge
verdict/title/lane/sensitivity; provenance service=tracking.
Sensitivity missing = private, fold only raises, caller may raise
never lower below verified fold. Private items redacted (title
withheld) in list/item/awaiting unless owner viewer; export refuses
anything not public before material leaves.

Refusals layer:service: request-key-required, undeclared-verdict,
ghost-subject, idempotency-conflict (changed payload same key),
sensitivity (export). Writer refusals layer:writer code preserved.
Idempotency (principal, request_key) fingerprint; fresh instance
resolves via log fold in WriterLog.append.

Registry: service/tracking partial — derived fold + decision acts
proven; Bonjour commands, app tab, dispatch-service act shapes in
fold, and verified viewer session owed.
Vectors: tests/test_tracking.py synthetic labelled,
tests/test_tracking_real.py real Writer STREAM_REPO.

Genero route records fold under the routed item (a note under its route):
routed, sent, received, accepted, refused, withdrawn, unknown, failed.
