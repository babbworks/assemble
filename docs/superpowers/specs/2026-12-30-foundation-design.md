# Assemble foundation: design

2026-12-30. Status: **approved by the owner on 2026-12-30.**
Lines marked *(call)* are Claude's choices, not owner decisions.

## Intent

Assemble is to be completed before the babb-app operator tool depends on it
(ADR-010). The foundation comes first (ADR-016): one code base, stable ids, saved
views and signed identity. Everything later (dispatch to people and devices, the
records service, Join into external stores) builds on these four.

## Goals

- One line of provider code whose tests pass against a named Stream revision.
- Reading current state costs in proportion to what is new, not to the log's length.
- Every named thing has an id that survives renaming, offline creation and merging.
- A record says, verifiably, which device and person it came from.

## Not in this design

Dispatch to people and devices, the records service, contracts, device sync methods,
screens, money. No Stream law is changed here; needs of Stream are listed as requests.

## Constraints

- The Stream log is the authority; anything derived can be deleted and rebuilt.
- Python standard library only.
- One station, one writer. A day is the default limit on lost work, adjustable.
- Existing niagaraassembly code keeps running untouched.

## 1. One code base

Approaches: (a) merge every branch; (b) start again from the second service design;
(c) **continue from `main`, port what is wanted** (pick: it is what passes today).

- Fix the failing `tests/test_tracking.py` case so it matches the fail-closed rule.
- Rewrite co-cause join onto `main`, using `claude/co-cause-join`'s design and tests
  as the guide.
- Bring in the second design's capability map and service contract draft as
  documents, renaming "service contract" to "service agreement". Leave its code.
- *(call)* Keep `provider/` where it is for now. Add `core/` for what every service
  shares: journal reading, recognition rules, ids, outcomes. Move services into
  their own folders only once tests pass on the shared module.
- Each service states its agreement: operations, inputs, outcomes, retry rule,
  what it leaves out.
- Name the Stream revision the tests were run against, and record it.

## 2. Saved views

Approaches: (a) read everything each time, as now; (b) **keep the folded state in
SQLite and read only newer records** (pick); (c) a separate always-running reader
service (more to operate, no need yet).

- A view stores the position and the hash of the last journal frame it applied.
- On read, fetch frames after that position. The first must name that hash as its
  `previous_frame`; otherwise drop the view and rebuild from the start.
- A view records the version of the rules that built it; a new version rebuilds.
- A view is never written to except by applying frames.
- **Test:** a view built step by step equals one built from scratch, including
  refused, ignored and superseding records. Measure both before and after.

## 3. Stable ids

Decided: a thing's id is the fingerprint of the record that created it (ADR-015).

- *(call)* The creating record includes the creating device's key id and that
  device's own counter, so two identical entries made offline still differ.
- *(call)* For a thing created on a device, the fingerprint is taken over the
  device's original record and kept unchanged when the station translates it.
  Otherwise the id would change on arrival.
- Names and nicknames are later records about the id. Renaming changes no id.
- Duplicates are joined by a "same as" record that names which id is used from then
  on. Nothing is rewritten; the join can be withdrawn by a later record.
- Short codes on a device are local and map to ids for that device and period.

## 4. Signed identity

Decided: the station acts as Bonjour; each device gets its own key at pairing and
signs what it sends; the station verifies it and issues the claim the writer checks.
Unsigned records stay reports until signed or accepted.

- Pairing records the device's public key, its holder and the period, under the
  owner's authority. Revocation is a later record.
- The device signs its records; the station keeps that signature with the
  translated record, so the proof can be checked again later.
- The station issues the Bonjour claim at submission time, so a short session limit
  does not matter for work done offline.
- **Unproven:** that the small device can sign fast enough. Trial before building.
- *(call)* Keys live outside the repository, with permissions limited to the owner.

## Requests to Stream

1. Export a board's journal from a given position.
2. Bonjour claims for people and devices, not only the named agents.
3. Carry a device signature alongside the claim.
4. Confirm the text on a board's profile being fixed once opened.

## Done when

- `main`'s two test sets pass, plus co-cause join, against the named Stream revision.
- Views match a full rebuild in the test above, and the timings are recorded.
- Two devices creating the same name offline produce two ids, which a "same as"
  record joins.
- A record signed by a paired device verifies; an unsigned or revoked one is kept
  as a report and has no effect.

## Order

1. One code base. 2. Saved views. 3. Ids. 4. Identity, after the device signing
trial. Each gets its own implementation plan.
