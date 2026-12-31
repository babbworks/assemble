# Initial consolidation validation

Date: 1 December 2026.

The repository validator passed for 360 imported files from 13 source groups. It checked exported content hashes, committed-source revision format, complete reference-manifest coverage, JSON parsing, local Markdown links, active CSV register shape/counts/statuses and common credential/path/IP disclosure patterns.

The import review additionally examined private source URLs, tracker links, machine/person/organization identifiers, UUIDs, profile examples and source exclusions. No common credential-token pattern was found. Known private identifiers were generalized before the initial Git history was created. Unresolved source-file references are explicitly preserved as non-link references rather than pretending the referenced code/configuration was imported.

Selection and transformations are described in IMPORT-POLICY.md. Original source digests and transformed-file digests differ intentionally. Historical test receipts, schema examples, generated counts and implementation assertions are retained as dated source accounts; no source service test suite or deployment was run by this task.

The local source collection does not certify remote freshness, other-machine completeness, semantic validity of redacted runtime examples, external URL availability or exhaustive disclosure safety. The repository is initially private and has no newly asserted license. Review publication audience and rights before making it public.

Initial publication: `babbworks/assemble` was created as a private repository and `main` was pushed successfully at `76e461d`. GitHub readback confirmed private visibility and the main default branch. Subsequent bookkeeping changes record completion without changing source imports.

## Single code base, baseline (2026-12-30)

Stream revision `e3bdc6e`. Run with `STREAM_REPO` set to a Stream checkout and a temporary `HOME`:

- `python3 -B -m unittest discover -s provider/tests`: 67 run, all passed.
- `python3 -B -m unittest discover -s tests`: 63 run, 1 failure (`test_tracking.test_private_redacted_and_export_refuses`).

## Single code base, result (2026-12-30)

`feat/one-code-base` at `49ddab7`, fresh clone, Stream `e3bdc6e`, `STREAM_REPO` set and a temporary `HOME`:

- `provider/tests`: 113 run, all passed, none skipped.
- `tests`: 66 run, all passed, none skipped.
- `tools/check_repository.py`: passed.

Without `STREAM_REPO` the real-Writer tests skip and the run still prints OK; a run with skips does not count.

`tests/test_publishing_filing_real` can fail intermittently (ASM-011). The cause is older than this branch.

### Earlier branches

Nothing was deleted.

- `claude/co-cause-join`: replaced; its task-register rows were not carried over.
- `codex/assemble-phase2-plan-sign`: replaced; the refusal of unsupported plan and signed writes is here.
- `codex/assemble-repin-f43a4b4`: the capability map and service agreement draft are here; its code and other documents stay there by decision ADR-010 to ADR-014.
- `codex/genero-completeness-evidence`: **not carried over** (ASM-013).

## 2026-12-30: one day's trace

`provider/tests/test_trace_real.py` runs the owner's software day against a real
Stream Writer (`e3bdc6e` plus `feat/export-from-sequence`, unmerged): question,
revision, review, dispatch, return, review, join, CSV register, job, device send
and receive, review, report. First replies are dropped and each step repeated.
The device is simulated and nothing is installed or running as a service.

