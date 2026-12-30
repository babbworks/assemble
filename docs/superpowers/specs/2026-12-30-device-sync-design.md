# Device round trip (steps 12 to 15)

Status: built under the owner's "proceed, review in batches"; the calls below await review.

## Intent
A device gets only what its holder needs for a period, records work and new
things with little typing, and clears a record only once the station shows it
is safely in the log. Hardware comes later; a simulated device stands in.

## Shape
- **Pair:** `records.pair` holds the device's public key and holder, and whether
  the device clears or keeps records after a sync.
- **Send** (`/api/sync/send`): jobs not yet done, due in the period, assigned to
  the device or its holder, with the names of only the customers, places and
  projects those jobs cite. The log records which ids were sent, not the names.
- **Receive** (`/api/sync/receive`): signed records (`create`, `ack`, `report`),
  each handled by the service that owns it, with the same rules as the station.
- **Receipt:** built by reading the log again. It lists the digests of records
  found there and is signed by the station key. The device clears only those.

## Calls made (please review)
1. Time and note reports may have no job, so unplanned work can be recorded.
2. A field-made thing's id is computed from the device record, so later records
   in the same batch can name it before the station has seen it.
3. Refused records stay on the device and are listed with the rule that refused.
4. Default after sync is `keep`; `clear` is chosen per pairing.
5. The screen preview assumes 16 characters by 8 lines, adjustable; not yet
   measured on the T-QT.
6. The station key is a file named by `ASSEMBLE_STATION_KEY`, mode 0600.
7. Names sent to a device are plain text on it. No encryption on the device yet.

## Not covered
Transport (USB, radio), the babb-pi mark adapter, encryption at rest, and
telling a device that sent jobs were cancelled.
