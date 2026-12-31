# Genero v1: Assemble's router

2026-12-30. Draft for the owner's approval. "Owner" marks what the owner said
or agreed; "call" marks a choice made by Claude, to check while reading.

## Intent

Owner: Genero stays its own microservice, Assemble's router, strong and simple,
working within and for any Assemble deployment, and meeting babb-app's current
goals. It answers one question: where should this go, may it go there, and did
it arrive?

## Goals and non-goals

Goals: get a job or a list to the right person or device; put a return in front
of its reviewer; hand an agent its task; control what leaves the station; show
the station Operator what is waiting, delivered or failed.

Not goals: doing, reviewing or completing work (jobs, review and dispatch own
that); Packs, Lenses, Views; a real GitHub or other outside connection; radio or
device-to-device routing; firmware.

Failure, even if it works: a second copy of another service's rules; a route
that claims delivery nobody confirmed.

## Approaches

- **A. Router (owner picked).** Decides, checks, records, delivers, tracks.
- B. Whole lifecycle: also accept, return, review, join. Duplicates working
  services.
- C. Front door for every call. One fault stops everything.

## Two parts (owner)

1. **Core**, `genero/core.py`: rules and formats as pure functions. Standard
   library only; no files, network, clock or imports from Assemble. A device or
   another program can copy it or match its test vectors.
2. **Genero for Assemble**, `genero/service.py`, `genero/fold.py`: the core plus
   records, signing, delivery and the Operator's views. It reads other services'
   records and calls them only through their public operations.

Own folder, record bridges (`bridge/genero-*`), agreement, registry entry and
tests. No built-in board or person names. It replaces `provider/genero.py`,
`genero_routes.py`, the `/api/genero/*` operations and their tests; history
keeps the old code.

## Things it routes

| Kind | What it is | Owner of its meaning |
|---|---|---|
| job | a job record | jobs |
| list | a profile type: its members (customers, places, assets...) | records |
| return | a report or return awaiting review | jobs, dispatch |
| task | work for an agent | dispatch |
| note | a short text | Genero |

## Participants (owner: built in from the start)

There will be many agents and devices. Anything that takes part in routing is
named and then included, and only included participants can be routed to.

- **Kinds:** person, device, agent, outside target. `records` already names the
  first two and gains `agent` and `outside`, so naming, renaming, aliases and
  "same as" work the same for all. Genero holds only participation.
- **Code:** every participant shows a written code such as `T0RXS-3R3VA`, made
  from its record id by the same rule Bonjour uses, so no extra assignment is
  needed. Names may repeat; the code tells them apart. Routed items show codes
  the same way. Bonjour's short numbers come when that work joins Assemble.
- **Including:** `include` sets inside or outside the station, detail level and,
  for a device, capacity. Inside or outside must be chosen for an agent or
  outside target; a person or paired device is inside (call).
- **Excluding:** nothing new is routed to it; what is waiting is held and shown.
- **No limit** on how many. A batch is a profile type of participants.

## Destinations

A **participant**, by record id, or a **batch**, which becomes one route for
each member, so each arrives on its own.

A route to a person with one paired device goes to that device. With none, it
waits in the Operator's view to be passed on by hand. With several, the rules
must name one, or it waits (call).

## Rules

Plain data adopted by the board owner as a record: match (kind, profile type,
person, place or project) to destination, detail and reviewer. First match
wins. No match leaves the item waiting and says so. Each route cites the rules
record it was made under, so an old decision can still be explained.

## How much is sent (owner)

The station Operator decides, for each device or batch. No fixed limit to
codes. Set on a rule or a single route:

- `code`: ids, codes and dates only.
- `names`: plus names of the things cited.
- `full`: plus instruction text and list member details.

Default `names`, which is what sync sends today (call). The level is kept on the
participant and can be changed for one route. A device also declares
how many items and bytes it can hold. What does not fit stays waiting and is
listed as such; nothing is silently cut.

## May it go

A participant marked outside takes only what is marked public. Unmarked means
private. Each agent is marked when included, so one run by an outside company
can be marked outside.

## States

`routed` → `sent` → `received` → `accepted` or `refused`. Also `unknown`
(delivery uncertain), `failed` and `withdrawn`.

- The route is recorded before anything is delivered.
- `sent` is the station's statement. `received` must come from the destination.
  `accepted` and `refused` come from the person, or someone allowed to act for
  them, and are marked as such.
- `unknown` is checked before any retry.
- A withdrawn route stops being sent. It cannot unsend: a device that already
  has it is told in its next send.

## Delivery

- **Device:** waiting items join the next `sync/send` for that device. Genero
  decides; sync carries and signs. Sync's own job selection stays until a board
  has Genero rules (call).
- **Agent:** `dispatch.assign` when dispatch knows the agent; sent when it
  accepts. Any other agent reads its own waiting list, and the route is sent
  once it reports received.
- **Person without a device:** the Operator marks it passed on.
- **Outside:** an adapter seam and a test adapter only.

## Operations

| Operation | Does |
|---|---|
| `/api/genero/include`, `exclude` | a participant and its settings |
| `/api/genero/participants` | list them: code, name, kind, settings |
| `/api/genero/rules` | adopt the rules |
| `/api/genero/route` | route one item |
| `/api/genero/run` | apply the rules to everything not yet routed; safe to repeat |
| `/api/genero/deliver` | send what is waiting for a destination |
| `/api/genero/ack` | received, accepted or refused |
| `/api/genero/withdraw` | stop a route |
| `/api/genero/list` | waiting, delivered, failed; by destination |
| `/api/genero/outbox` | one device's slips, fitted to its capacity |

Retry and outcomes follow the other services: a request key, and `accepted`,
`partial`, `refused` or `unknown`.

## Screens and commands (owner)

In babb-app, a **Participants** screen: add and name, include and exclude, set
inside or outside, detail and capacity, and group into batches. A **Routing**
screen: waiting, delivered and failed, by participant, and the rules. The same
actions exist as `babb-app` commands. The device shows its own code and name.

## Device format

`genero-slip/1`: route id, kind, code, due, sender, and by detail level a name
and text. `genero-ack/1`: route id, state, device, counter, time, and a
signature when devices can sign. Canonical form and fingerprint are the same as
Bonjour's and Assemble's. `genero/vectors.json` holds examples that any other
implementation must pass.

The device project's decision D-36 (codes only, never customer or job names) is
lifted by the owner, 2026-12-30. Its registers belong to that project and are
not changed here. Demo data only in these repositories, as before.

## Limits to state in the agreement

Only the board owner writes; a device's signature is inside its ack. An agent
cannot sign as itself beyond `claude`, `codex` and `muse`: Stream's signed
claims accept only those, so for others the station records what they report
and marks it as reported. Dispatch has the same list today; widening it is a
small Assemble change, widening Stream's is a Stream change. Anyone
holding the Writer's token can write around Genero. Device behaviour is
simulated until firmware exists.

## Done when

- A rule routes a job to a person's device; it is in the next send; a simulated
  device answers received and accepted; the list shows each step.
- A batch route shows each device's own state.
- A new agent and device are added, named and included from babb-app, show their
  codes, and can be routed to; an excluded one cannot.
- The core's codes match Bonjour's test examples.
- A private item to an outside target is refused before the adapter is touched.
- A lost reply and a repeated run create no second route or delivery.
- A wrong sender's ack is refused.
- Core tests run with no Writer; service tests run against Stream's Writer.
- babb-app shows waiting, delivered and failed, and can set detail by device.

## Left to the builder

Module layout inside `genero/`, how the outbox is ordered when it does not fit
(earliest due first is expected), and exact field names beyond those above.
