> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# MAKE Dispatch console (LEGACY-389)

MAKE owns reviewed intent, frozen Dispatches and machine assignments. Operator
renders its native preview/apply interface. Mach owns actual run IDs, gates and
execution. The browser does not compose executor prompts or assign reviewer IDs.

## Operator workflow

1. Compose a bundle and independently review its questions and composition.
2. In Dispatches, select a bundle, then a declared execution recipe. Set reporting
   and retrieval dates, as-of cutoff, timezone, occurrence label, attempt and global
   and task budgets. Inspect/edit authored guidance where a different occurrence
   needs it. Historical source snapshots retain their original provenance.
3. Preview native finalization. MAKE reports readiness blockers and validates
   recipe/time/task contracts. Freeze only the exact preview SHA. No agent starts.
4. Choose an enrolled machine and explicit executor; preview and assign. Local
   assignments stay in the configured execution workspace. Remote assignments are
   frozen Inbox packets; Syncthing transports them.
5. On the assigned machine, adopt an incoming packet locally, preview submission,
   and submit to Mach. This creates a real before-run approval gate.
6. Inspect actual Mach status, gate, steps and notes. Preview approval or rejection,
   then confirm that exact gate. Approval runs in a detached native controller,
   because Mach can execute for longer than an HTTP request. A queued command
   receipt is not an approved/running status. Refresh to read actual Mach state.

Findings acceptance, typed arrival, digest review, Join and publication keep their
separate existing authority boundaries. Remote reported observations are identified
by timestamp and checked against the upstream route, Dispatch and executor; they
are not live RPC control or proof of research quality.

## Account enrollment and review codes

`assembly review login` issues a single-use five-minute pairing code from the local
TTY. A browser session lasts fifteen minutes. It is an intentional capability
unlock attributed to the enrolled OS account. It is not independent human identity
or network authentication: processes/people sharing that OS account share its trust.
Operator binds loopback and keeps its existing Host, Origin, header and body guards.
Secrets stay hashed in host-local private auth state and in an HttpOnly browser
cookie, never in Inbox, source, exports, URLs or command arguments.

A worker uses `assembly review login --execution`. It requires local
`executor_principals` enrollment and cannot review questions/bundles or finalize or
assign Dispatches. A writer review session can control local execution only if its
account is separately executor-enrolled. Example Host A remains sole native integration writer.

## External configuration

Extend the machine's existing private `assemble-services/v1` configuration. Keep
installed command argv outside source checkouts. The following is a structural
example, not company data or an automatic enrollment:

```json
{
  "executor_principals": ["unix:example:1000:operator"],
  "dispatch_console": {
    "workspace": "/example/home/na/runs/operator-dispatch",
    "recipes": [
      {"key":"regional", "title":"Regional inquiry", "path":"/example/home/na/authoring/recipe.json", "sha256":"EXACT_SOURCE_SHA256"}
    ],
    "machines": [
      {"key":"example", "machine":"example", "mode":"local", "tools":["codex"]},
      {"key":"worker", "machine":"worker", "mode":"handoff", "tools":["codex"], "outbox":"/example/home/inbox/dispatch/worker"}
    ],
    "existing_routes": ["/example/home/na/runs/older-run/route/route.json"]
  }
}
```

Worker configuration instead declares a **local** workspace, `worker_inbox` naming
its assigned Inbox directory, its own executor principal and installed commands.
It does not copy Example Host A's account enrollment or acquire native writer authority. Recipe
source/support bindings are owner-enrolled; browser requests cannot supply paths,
commands or replace those bindings. UI dates/budgets are compiled into a retained
recipe pack with exact source/support hashes, then validated by native finalization.
Source recipe changes require explicit enrollment-pin updates. Existing historical
routes prevent accidental duplicate assignment; already returned Dispatches need a
fresh occurrence. Historical frozen records and receipts are never rewritten.

## Native interface and recovery

- `assembly dispatch-console state`: current local projection and remote reported
  observations. Available on workers without a native writer store.
- `assembly dispatch-console preview --from -`: stdin JSON `{ "session": "...",
  "input": {"action":"finalize|assign|adopt|submit|approve|reject", "fields":{...}} }`.
- `assembly dispatch-console apply --from -`: stdin JSON with `session`, exact
  `plan` returned by preview, and matching `sha256`. Tokens must never be arguments.
- `assembly dispatch-console continue --key KEY`: internal authorized controller;
  claims the exact pending account/gate authorization once, no persistent session.

Workspace `recipes/` retains immutable compiled inputs; `dispatches/` retains frozen
native outputs; `routes/` retains local adopted/assigned packets; `assignments/`
indexes native routes; `operations/` retains exact requests, receipts, controller
state and command logs. These are unique operational records, not cache. Worker
observations go to the enrolled Inbox `receipts/`; live native stores do not sync.

A submission/decision pending marker means an outcome must be reconciled before a
retry. Inspect the operation's JSON/log and the actual `mach status ID`; do not
remove markers or start a second agent to hide uncertainty. Interrupted finalization,
assignment and submission recover only from matching native artifacts/receipts.
No automatic gate approval, recurring scheduling, lease or cancellation of a running
agent is introduced. Rejection uses Mach's existing queued/waiting-run semantics.

## Qualification

Focused native and adapter tests cover exact input/gate changes, account scopes,
assignment ownership, immutable receipts and single controller submission. Browser
qualification uses disposable stores/auth, installed Mach and a harmless invented
executor. It performs no production reviews, research, Join or publication.
