# Question bank Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [x]`) syntax for tracking.

**Goal:** A bank of reusable questions on the Stream log, usable from the command line and dispatchable.

**Architecture:** A new `bank` service on `core.service.Service`, like `records`; state is folded from the board's records, nothing is stored. It is not named `questions`, because `/api/questions/*` is forwarded to Stream.

**Tech Stack:** Python standard library only.

**Spec:** `docs/superpowers/specs/2026-12-31-services-contracts-questions-design.md`

## Global Constraints

- Wording never changes; new wording is a new question linked to the old one.
- A draft needs only its wording.
- Wording is 1 to 800 bytes, answer choices at most 40 of 200 bytes each.
- Answer kinds: `text`, `number`, `datetime`, `choice`, `thing`, `file`.
- Sensitivity is private unless said otherwise.
- Defaults and pre-answers belong to services and contracts, not to the bank.
- Demo data only.

## Review Focus

- The same wording added twice: two questions, and `duplicates` reports them.
- A retired or replaced question put in a group or dispatched: refused.
- A record on a `bank` bridge written by anyone but the owner: ignored by the fold.
- A malformed record on a `bank` bridge: ignored, the board still loads.
- A retry with the same request key: one question, not two.

Each of these is tested in the task that owns the code.

## Tasks

Each task: write the test in `provider/tests/test_bank_real.py`, run it and see it fail, implement, run it and see it pass, commit. Run with `STREAM_REPO` set, from `provider/tests`: `python3 -B -m unittest test_bank_real`.

### Task 1: add, list and get

**Files:** create `bank/__init__.py`, `bank/fold.py`, `bank/service.py`, `provider/tests/test_bank_real.py`; modify `provider/provider.py`.

**Produces:** `POST /api/bank/add {text, sensitivity?}` returns `question` (the act digest); `/list` returns `items[{id, text, answer, state, replaces, replaced_by}]`; `/get {question}` returns `item`. `state` is `draft`, `ready` or `retired`. `bank.fold.Bank(records).questions: dict[id, item]`.

- [x] Tests: an added question lists as `draft` with exact text; 801 bytes refused `bank.text`; a member's forged add is not listed; a malformed one is ignored; a retry adds one.
- [x] Implement, pass, commit `feat(bank): add, list and get questions`.

### Task 2: kinds of answer

**Consumes:** Task 1. **Produces:** `add` also takes `answer`, `choices`, `thing_kind`; `/describe {question, answer, choices?, thing_kind?}` sets them; a question with an answer kind is `ready`.

- [x] Tests: each of the six kinds accepted; `choice` without choices refused `bank.choices`; one choice allowed; `thing` requires a kind from `records.service.KINDS`; unknown kind refused `bank.answer`.
- [x] Implement, pass, commit `feat(bank): kinds of answer`.

### Task 3: revise and retire

**Produces:** `/revise {question, text}` returns a new `question`, linking `replaces` and `replaced_by`, carrying the answer kind across; `/retire {question, reason}`. `list` hides retired and replaced unless `all` is true.

- [x] Tests: the old wording is unchanged after revise; revising a retired or replaced question is refused `bank.not-current`.
- [x] Implement, pass, commit `feat(bank): revise and retire`.

### Task 4: groups

**Produces:** `/group {name, questions}` returns `group`; `/regroup {group, questions}`; `/groups` returns `items[{id, name, questions, stale}]`, where `stale` lists members since retired or replaced.

- [x] Tests: order is kept; an unknown, retired or repeated member is refused `bank.member`; a later revise marks the group stale without changing it.
- [x] Implement, pass, commit `feat(bank): named groups of questions`.

### Task 5: near duplicates

**Produces:** `/duplicates` returns `items[{a, b, level, ratio}]`, level `same` (normalised text equal), `near` (0.90 and above) or `weak` (0.70 and above), by `difflib`, current questions only. Nothing is merged.

- [x] Tests: one case of each level; a retired question is left out.
- [x] Implement, pass, commit `feat(bank): report near duplicates`.

### Task 6: dispatch a bank question

**Files:** modify `provider/fold.py`, `preparation/fold.py`.

**Consumes:** the `bank-add` and `bank-revise` bridges count as question captures.

- [x] Tests: `dispatch.assign` and `preparation/bundle` accept a bank question; a retired one is refused `svc.not-a-capture`.
- [x] Implement, pass, run `test_preparation_real` too, commit `feat(dispatch): bank questions can be dispatched`.

### Task 7: command line

**Files:** in babb-app, modify `app/babb_app/cli.py`, `app/tests/test_app.py`, `app/README.md`.

**Produces:** `babb-app question add|list|show|answer|revise|retire|group|duplicates`; questions are named by short code or id.

- [x] Test: add, give an answer kind, revise, group and list through the command line.
- [x] Implement, pass, run the app tests, commit `feat(app): question bank commands`.

### Task 8: finish

- [x] Write `docs/services/bank.md` and link it from `docs/services/README.md`.
- [x] Update `tracking/services.csv` and `tracking/insights.csv` (INS-001 to INS-005).
- [x] Run all Assemble tests and `python3 -B tools/check_repository.py`; commit.
