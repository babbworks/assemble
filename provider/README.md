# Assemble provider

Bonjour subprocess provider: `bonjour connect assemble
--provider-kind subprocess --provider-command "python3 provider.py"`.
One JSON `{path, body}` on stdin, one JSON receipt on stdout.

Backend env: `ASSEMBLE_BACKEND_URL`, `ASSEMBLE_BACKEND_TOKEN` (Stream's local
Writer app). Returns over 1,024 bytes go through Stream's CAS HTTP
(`/api/writer/cas/put|read`) on the same backend and token, digest checked
both ways; no workspace access is needed. Text over 512 KiB refuses.

## Paths

Forwarded unchanged to the Writer: `/api/writer/{submit,receipt,provision,
status}`, `/api/{questions,logger}/{list,read}`, `/api/registry/{list,
describe,verify}`. A definite HTTP refusal from the backend is reported as
`refused` (layer `backend-access`); an unreachable backend is `unknown`.

Dispatch / Returns / Review (service layer, `service.py`): `/api/dispatch/
{assign,list}`, `/api/returns/{submit,list}`, `/api/review/{accept,refuse,
join,list}`. Each write compiles into separately judged Stream acts plus three
facet acts; lists are folds of the Writer's `export-assemble` journal. A dispatch may declare a
`cocause/1` completeness predicate (`cocause.py`, grammar in
`docs/bridges/cocause-grammar.md`) and a join cites the whole co-cause set. The
contract for each is in `docs/bridges/`. Any other path refuses.

Outcomes are `accepted`, `refused`, `partial` or `unknown`, never flattened.
`unknown` is never retried by the service: retry with the same
`request_key` and the log is consulted before anything is submitted again.

## Tests

    python3 -m unittest discover -s provider/tests          # synthetic + registry
    STREAM_REPO=/path/to/stream python3 -m unittest discover -s provider/tests

`STREAM_REPO` is a Stream checkout (expected at `d737036` or later). With it,
the suite launches Stream's real app server on a disposable workspace and
runs the loop against the real Writer and gen-spec-2 kernel. Without it those
tests skip and say so; they are the proof, the synthetic ones are support.

`python3 provider/registry.py verify` checks the declarations in
`provider/registry/declarations.json` against what is built.
