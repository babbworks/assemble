# Records

Code: `records/`, ids in `core/ids.py`.

| Operation | Required | Optional |
|---|---|---|
| `/api/records/create` | kind, name | origin, identity, declare_kinds |
| `/api/records/rename`, `/alias` | thing, name | |
| `/api/records/same` | thing, into | |
| `/api/records/unsame` | same (the digest of the joining act) | |
| `/api/records/list` | board | kind |
| `/api/records/get` | board, thing | |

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
Nothing is signed yet, so an `origin` is taken on the station's word.
