# Genero, the router

Code: `genero/` (`core.py` is the rules and formats alone; `vectors.json`
holds its test examples).

**Purpose:** say where a thing goes, whether it may go there, and whether it
arrived. It does not do, review or complete the work.

| Operation | Needs | May give |
|---|---|---|
| `/api/genero/include` | thing | inside, detail, max_items, max_bytes |
| `/api/genero/exclude` | thing | |
| `/api/genero/participants` | | |
| `/api/genero/rules` | rules | |
| `/api/genero/route` | kind | item, to, detail, public, text |
| `/api/genero/run` | | |
| `/api/genero/deliver` | to | by_hand |
| `/api/genero/sent` | route | state (sent, unknown, failed), reason |
| `/api/genero/ack` | route, state | by or on_behalf or origin and signature, reason |
| `/api/genero/withdraw` | route | reason |
| `/api/genero/list` | | to, state |
| `/api/genero/outbox` | device | |

**Participants:** a person, device, agent or outside target, named in
`records` and then included. Only those can be routed to. Each has a code made
from its record id, the same code Bonjour makes. Inside or outside must be said
for an agent, an outside target or an unpaired device.

**Kinds routed:** job, list (a profile type), return (a report), task (any
record, for an agent), note (its own text).

**Rules:** a list, first match wins: `when` (kind, and optionally assignee,
customer, place, project), `to` (a participant, a batch or `assignee`),
`detail`. `run` applies them to open jobs and returns awaiting review; lists,
tasks and notes are routed by hand. Each route cites the rules used.

**Guarantees:** a route is recorded before anything is delivered. A participant
marked outside takes only what is marked public; a refusal writes nothing. An
assignee with one paired, included device is reached on it. Only the
destination, its holder or the person it is for may answer, or the Operator
marked as on their behalf. `proven` means the device itself signed the answer.
What does not fit a device's capacity waits; nothing is cut.

**States:** routed, sent, received, accepted or refused; unknown, failed,
withdrawn.

**With sync:** once a board has rules, or a route to the device, `sync/send`
sends the jobs routed to it, at the chosen detail, with a slip for each item.
A device that is not included then gets none. Before that, sync is unchanged.

**Detail:** `code` (ids, codes, dates), `names` (and names), `full` (and text).
Unset is `full`, which is what sync sent before.

**Leaves out:** only the board owner writes, and anyone holding the Writer's
token can write around Genero. No outside connection is built; a deployment
supplies an adapter. Agents other than `claude`, `codex` and `muse` cannot be
handed tasks by dispatch and read their own list; Stream does not let them
sign. `tracking` does not yet read these records. Device answers are simulated.
