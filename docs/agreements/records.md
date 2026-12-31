# Records

Code: `records/`, ids in `core/ids.py`.

| Operation | Required | Optional |
|---|---|---|
| `/api/records/create` | kind, name | origin, identity, declare_kinds |
| `/api/records/rename`, `/alias` | thing, name | |
| `/api/records/same` | thing, into | |
| `/api/records/unsame` | same (the digest of the joining act) | |
| `/api/records/pair` | thing (device), holder (person), public_key | |
| `/api/records/unpair` | pairing | last_counter |
| `/api/records/open_board` | name, purpose (on the root board) | replaces, replaced_viewer_envelope |
| `/api/records/close_board` | successor | |
| `/api/records/include`, `exclude` | profile, thing | |
| `/api/records/period` | days, anchor | thing (a device) |
| `/api/records/screen` | width, height | fields, thing (a device) |
| `/api/records/list` | board | kind |
| `/api/records/get` | board, thing | |

**Signing:** `create` takes `signature` over the canonical `origin`.

Writes also take board, principal and request_key.

**Kinds:** company, customer, place, person, device, project.

**Ids:** the digest of the creating record. A thing made on a device carries its
`origin` (device id, counter and the device's own fields), and its id is the
fingerprint of that, so it does not change when the station records it.
Renaming and aliases keep the id. "Same as" joins two without rewriting
anything, keeps the old id answering, and can be withdrawn.

**Outcomes:** `accepted`, `refused` with a rule, `unknown`; reads answer `read`.

**Retry:** same request_key; a changed request under it is refused.

**Leaves out:** only the board owner writes. No fields beyond kind and name yet.
A device signs its record (Ed25519); the record's kind and name must match the
request. A signature that does not match a pairing in
force is refused. An unsigned record is kept as a report: `proven` is false.
After `unpair` with `last_counter`, unused counters up to it are still accepted;
without it nothing more is. A device counter is accepted once. `proven` is
checked against the log on every read. A key that may be compromised should be
unpaired without a counter.

**Boards:** a root board records its child boards. A change of setup opens a new
board that `replaces` the old: the old one is closed, stays readable and takes no
more records from this service. Other services do not yet check for closing.

A device has one key in force, and a key is paired once, ever. `unpair` withdraws it. A record in
the log that cannot be understood, or whose signature fails, changes nothing and
uses no counter.

**Profile types** are things of kind `profile` that gather other things. They
group only; they do not yet grant or limit anything.

**Bonjour:** what `bonjour send` writes to the board (new, name, same as) is read
here under Bonjour's own ids and written codes, when the board owner sent it. An
unnamed thing is known by its number. A thing may also be made here from a
`bonjour-birth/1` record, which keeps its id. Stream trusts one signing key per
operator name, so Bonjour signs with the station's key. Bonjour marks its
records private, so Genero tells nothing outside the names they carry. Kinds
made by Bonjour are taken as written; this service makes `asset` and
`agreement` too. Not read back: Bonjour does not learn of things made here.
