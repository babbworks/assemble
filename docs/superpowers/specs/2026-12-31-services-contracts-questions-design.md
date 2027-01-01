# Services, contracts and questions: design

Status: approved by the owner, 31 December 2026. Nothing here is built unless it says so.

## Intent

Work is formed by answering questions. A service says which questions must be
answered and what comes back. A contract says who agreed to it. Dispatch sends
work out, and may also send plain questions with neither.

The application that uses this is not centred on dispatch alone.

## Words

| Word | Meaning |
|---|---|
| question | exact wording, with a kind of answer |
| group | a named set of questions, reused across services |
| service | what is offered or performed: groups it needs, output types it gives, terms |
| contract | who agreed to perform a service for whom, with answers already given |
| dispatch | one piece of work or one batch of questions, sent out |

## Everything asked is a question

There is no separate "field". A value that is nearly always the same is a
default answer; a question with one possible answer is a choice with one option.
An answer is taken from the nearest of:

1. the dispatch,
2. the contract,
3. the service's default.

Each answer keeps where it came from. A changed default does not alter work
already dispatched.

Kinds of answer, to start: text, number, date or time, one of a list, a thing on
record (person, place and so on), a file.

## Output types

A service names what it gives by type, as it names what it needs by question. To
start: answer, time, report, file, done-or-not. A result is checked against the
contract's or service's acceptance terms in review.

## Services and contracts

A service covers what is offered to others, what is provided to us (an agent, a
person, a supplier) and software services. Terms are purpose, scope,
acceptance, exceptions and how it changes.

A contract names its participants and their roles, the services covered, the
answers already given and any changed terms. An accepted version stays in force
while a new one is worked on.

Neither is required: a question or one-off job can be dispatched alone.

## The question bank

Wording never changes; new wording is a new question linked to the old one.
A draft needs only its wording. Questions can be retired or replaced, and near
duplicates are reported, not merged. Grouping or bundling does not accept a
question, and accepting questions does not accept a bundle.

The bank starts empty and grows as work is done.

## Approaches considered

- **Chosen:** question bank, service and contract as linked records on the
  Stream log, taking rules from the earlier MAKE and ABC code.
- One combined record: less code, but research questions would be forced into a
  contract.
- Bringing the old code across: quick, but it keeps its own stores.

## Build order

1. Question bank: questions, kinds of answer, groups, retire and replace.
2. Services: groups needed, outputs given, defaults, terms.
3. Contracts: participants, services, answers, accepted versions.
4. Drafting: show what is answered and what is missing, then dispatch.
5. Dispatch to whoever holds a contract to perform, replacing the three fixed
   agent names. Genero routes it.

Each step is usable from the command line before the application is designed
around it.

## Jobs, gaps and capacity

A job is a dispatch of a service. Work can be dispatched with questions
unanswered; the gaps are shown and filling them is part of the work. A board's
services, with how they nest and link, are the picture of what an entity can do.

## Later: recording and designing services

The command line and application will help turn what is already recorded
(inventory, resources, routines) into services. Writing a bare service directly
must stay possible without any of that.

## Open

- How one service contains or depends on another.
- How an agent actually runs a dispatch (the execution service).
- The application itself, from the Stream Reader: a separate design.
