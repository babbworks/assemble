# Assemble part 1: single code base

**Your two questions**
- **Stream:** nothing to ask before part 1. The join branch's main failure (`private reveal refused`) is ours: it reads the log without the signed viewer envelope that `main` sends. Its other failures look like knock-ons, not yet proven.
- **Stream, later:** reading from a given position, Bonjour for people and devices, and carrying device signatures belong to parts 2 and 4.
- **Workpads:** don't hold part 1 for it; it moves code and adds no job or record shapes. I'd study it right after, before the id and dispatch designs (earlier than "before records code"). It has job records and an agreements spec.

**Goal:** one branch of `babbworks/assemble` whose tests all pass against Stream `e3bdc6e`.
**Spec:** `docs/superpowers/specs/2026-12-30-foundation-design.md`, section 1. Python standard library only.
**Where:** worktree `~/work/assemble--na-0-decisions`. Local commits, no push. niagaraassembly code untouched.
**Every task ends with** (Stream path in `STREAM_REPO`, temporary `HOME`): both `unittest discover` runs (`provider/tests`, `tests`), `python3 -B tools/check_repository.py`, then a commit.

## Tasks
- [x] **1. Baseline.** Commit the approved design and decision rows, branch `feat/one-code-base`, record the Stream revision and current results in `docs/VALIDATION.md`.
- [x] **2. Stale test.** In `tests/test_tracking.py`, a caller's `viewer_is_owner: true` must leave the private title hidden. Change the test, not `provider/tracking.py`.
- [x] **3. Shared module.** Create `core/` (`outcomes.py`, `journal.py`); move the outcome helpers and `load_board(call, op, board, viewer_envelope=None)` out of `provider/service.py`. New test: the envelope reaches the Writer unchanged. Id code waits for part 3.
- [x] **4. Join grammar.** Port `provider/cocause.py` and its 12 tests from `claude/co-cause-join`: `validate`, `count`, `evaluate`, `satisfy`, `render`. It is pure logic, so it goes first.
- [x] **5. Join in the fold.** Bring the branch's `cocause/1` changes into `fold.py`, `registry.py` and `declarations.json` by hand, keeping `main`'s routing, publishing and tracking.
- [x] **6. Join in the service.** Add its operations (including `review.list`) to `service.py`, every log read passing the viewer envelope. Port the 23 real-Writer tests.
- [x] **7. The branch's other work.** Compare its large-text transport and identity test changes with `main`; port what `main` lacks and list anything left out.
- [x] **8. Design documents.** Copy the capability map and service contract draft from `codex/assemble-repin-f43a4b4`, renamed "service agreement", marked proposed. No code from that branch.
- [x] **9. Agreements.** One page per service (provider, publishing, tracking, genero): operations, inputs, outcomes, retry rule, what it leaves out.
- [x] **10. Close.** Run everything from a clean checkout; record counts, skips and the Stream revision; list unmerged branches as superseded without deleting them.

## Review focus
- A private board read without a valid envelope is refused, never shown.
- A join that is "n of m" ignores refused and repeated returns.
- Retrying an operation with the same request key writes nothing twice.
- Records written by today's `main` still read the same afterwards.
- Real-Writer tests that skip because Stream is missing do not count as passes.

**Done when:** all three checks pass with no real-Writer test skipped.
**If Stream itself turns out to block a test,** I stop and bring you the request instead of changing Stream.
**How I'd run it:** myself, in this session, then one fresh reviewer over the whole branch. The tasks share the same files, so splitting them across agents gains little.
