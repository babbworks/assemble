# Sync service agreement

**Purpose:** give a device its work for a period, take its records, and say what
is safely in the log.

| Operation | Needs | May give |
|---|---|---|
| `/api/sync/send` | device, start, end | width, height, fields |
| `/api/sync/preview` | device, start, end | width, height, fields |
| `/api/sync/receive` | device, records (origin, signature) | |

**Guarantees:** only jobs not done, due in the period and assigned to the device
or its holder are sent, with only the names they cite. The log keeps ids, not
names. Each received record is handled by the service that owns it (`create`,
`ack`, `report`). The receipt is built by reading the log again and is signed by
the station; `verified` lists only records found there. Sending the same records
again writes nothing. A device clears only verified records, and only when its
pairing says `clear`.

**Outcomes:** `accepted` (all verified), `partial`, `refused` (none).

**Screen setup:** `/api/records/screen` (width, height, optional fields and
device) saves how jobs read. A value given on a request comes before the saved
one; a device's setup comes before the board's; unset is 16 by 8, not measured.
`preview` shows the screens and writes nothing.

**Limits:** 500 records at once. Names are plain text on the device. Transport,
the hardware adapter and encryption are not built.
