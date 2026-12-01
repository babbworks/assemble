> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Account-bound preparation review

MAKE owns question and composition decisions. Operator displays native content,
collects one explicit judgment and delegates its exact preview/apply contract.

## Reviewer identity and browser pairing

An enrolled native writer may declare `reviewer_principals` in its external service
connections. Values identify actual local accounts: `unix:HOST:UID:LOGIN`, derived
by native MAKE from the process UID, account database and host. Browser input cannot
assign a reviewer. Enrollment permits pairing; it does not approve any content.

Run `assembly review login` interactively in the authenticated Example Host A terminal. Enter
the one-time code in Operator's Review desk. It expires after five minutes and can
be redeemed once. The resulting review session lasts fifteen minutes, is bound to
the enrolled account and remains subject to current enrollment and writer checks.
Lock reviews to revoke it. MAC's local Operator remains a read-only review viewer.

This is local OS-account authentication plus a bearer capability. People and
processes sharing that account share its trust boundary. It does not identify
individual people behind a shared login, establish signed individual approvals or
provide remote multi-user authentication. Agent qualification must use disposable
native/auth stores; do not mint production review sessions or approve real records.

Authentication state lives at `~/.local/state/assembly/review-auth`, directory 0700
and files 0600. Only hashes of pairing/session secrets are stored. State is host
local: exclude it from Syncthing, Git, service-data checkpoints and handoffs. The
browser session uses a short-lived HttpOnly, SameSite=Strict cookie restricted to
/api/make/review. Credentials travel through native stdin, never shell arguments
or URLs. All review POST routes retain Host/Origin/header/body guards.

## Native protocol

```sh
assembly review login
assembly review context
assembly review context --from -
assembly review authorize --from -
assembly review preview --from -
assembly review apply --from -
assembly review logout --from -
```

The interactive login prints a pairing code; other operations return structured
make-request-result/v1 JSON. Authorize consumes `{code}` and returns the session
secret to its caller. Context/logout take `{session}`. Preview takes
`{session,input}`; input has kind (question/bundle), native id, rev, decision
(accept/rework/reject), content_sha256 and optional note/key. Apply takes
`{session,plan,sha256}`. Native preview supplies the account identity and binds
revision, exact content, decision and note into make-review-plan/v1. Actor fields
or arbitrary operations are rejected. Keep session values out of saved plans.

Each apply rechecks the session, enrollment, writer and exact record/content.
Changes or expired sessions refuse. Native review-receipts preserve exact intent,
actual reviewer, time and result. Replays recover the original receipt; an
interrupted native write reconciles against the expected fields/revision before
recording its receipt. Pending/intervening changes stop instead of repeating a
review. Receipts are historical, so inspect the current view before a new decision.

Review notes are native review metadata. Existing preparation review-question and
review-bundle CLI commands also accept --note. Notes are excluded from question
research-content hashes; changing a note does not silently stale frozen wording.
Existing trusted terminal APIs remain available and do not acquire a browser session
requirement. This session gate protects the new browser/structured review path.

## Inspector and independent decisions

Review desk shows native current review state, notes, exact content hashes,
question context, original bundle request, frozen selected wording, per-question
framing/reasons, references, commentary, readiness and blockers. Native bundle
views provide field differences between frozen snapshots and current questions.
Links lead to each question decision and composition editing where rework is needed.

Question review applies to the reusable question-bank record. Composition review
applies to the complete artifact. Accepting either does not accept the other.
Reviewing a composition with pending/stale question members leaves those blockers
visible. Finalization must separately validate the executable recipe, dates and
budget, followed by Mach's execution gate. Findings, Join and publication remain
later separate judgments. No bulk acceptance, automatic review or finalization is
introduced. Mac consumes shared projections without replaying review intentions.

After a confirmed native review, Operator refreshes shared exports. If refresh
fails, the decision remains committed and the UI reports that separately. Syncthing
can then carry the new native review projection to other machines.

Tracking: https://example.invalid/private-tracker
