> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Glossary and one-page diagram (tracker C30)

The nouns of the pipeline, in the order a piece of research travels through
them. The stage order itself is defined once in `assembly/stage_model.py`
(`assembly stage model`); decision codes, flags and `publish_status` are in
`assembly stage legend`.

## Glossary

- **Question** — a native record (kind `question`): one thing the system
  wants to know, with a key, lenses and evidence pools. Questions live in
  the record root; a Dispatch asks a frozen set of them.
- **Bundle (Preparation Bundle)** — a frozen set of questions plus framing
  and references, composed for one Dispatch (`assembly template bundle`,
  `assembly preparation compose`). Frozen means hash-bound: the plan hash
  is what later steps check.
- **Dispatch (DP-####)** — the frozen instruction and window sent to an
  executor. One Dispatch gets one return. A Dispatch is approved before
  anything is fetched.
- **Return / arrival** — what the executor sends back: packet files plus a
  `result.json` manifest (counts, coverage, limitations). "Arrival" is the
  stage before staging: `assembly stage arrival` shows the returned files
  themselves, unverified.
- **Digest (DG-####)** — the native record of a return, created at receive
  (`assembly pipeline receive`). It carries the counts, the budget and the
  numbered limitations. A digest is accepted or rejected as a batch; that
  decision approves no record, Join or publication.
- **Packet** — the isolated review workspace built from a digest's returned
  packets (`assembly stage prepare`). Records are decided here, one by one.
- **Record decision** — one of A/E/R/D/F/H/X/N per record in the packet
  (accept, edit, reject, defer, flag, hold, exclude, needs-more). Decisions
  are append-only; the latest wins. Some decisions need a reason code and
  a basis (bulk or individual).
- **Join (JN-####)** — a proposal of exact changes to the store, built from
  decided records (`assembly stage join`). It lists whole tables: the store's
  seed rows plus the new rows. A Join is reviewed separately from the
  records and the digest; release only authorises staging a bay.
- **Bay** — an isolated staged copy built from an accepted Join
  (`assembly stage bay`). A bay is not a merge into any store.
- **Promote** — applying a Join's writes to the store
  (`assembly store promote`): preview a plan, the owner verifies the plan
  hash, apply. Promote runs against a rehearsal store clone; the live store
  needs an owner cutover.
- **Store (intel store)** — the seeded-copy SQLite store plus its exports:
  the one place facts accumulate. Joins are the only way rows enter it.
- **Edition** — drafted reviewable output (Markdown, web, email) built from
  a verified bay (`assembly stage edition`). Drafts only.
- **Publication** — prepared publish drafts from a bay and an edition
  (`assembly stage draft`). Publishing the site is a human push and is
  never automatic.
- **Evidence** — the hash-verified cache of cited originals
  (`assembly evidence`): a packet keeps only the scan's assessment of a
  page, never the page; the cache is what holds originals.
- **Desk** — the review desk: sample cards per digest, doubts, and the
  owner answering questions (`assembly desk`). Sample agreement is reported
  in `assembly ledger quality`.
- **Backpressure** — caps on the review backlog per region: digests in
  review (3), undecided records (150), oldest review days (7). Warn mode
  advises; enforce mode refuses a new Dispatch freeze unless an override
  is in force (`assembly stage backpressure`).
- **Needs-you digest** — the owner's daily note (`assembly stage digest`):
  digests waiting on the owner, stuck digests, and backpressure breaches,
  rendered as the text `mach note agenda` takes. It reads the same queue
  `assembly stage queue` shows, so the note can never disagree with it.
  Delivery (the scheduled job, `mach note agenda`) is deb-side.
- **Uncertainty reason** — the named kind of uncertainty a doubt is about
  (`cumulative_deliveries`, `shipment_dates`, `manufacturing_sites` so far):
  a typed field on doubts, from a controlled vocabulary that grows only when
  the Desk confirms a new kind. A scan proposes a kind in prose (the claim's
  free-text `uncertainty_reason`); a person recording a doubt by hand must
  name its kind, and settling a doubt may name it then
  (`assembly store settle --uncertainty-reason ...`). Doubts recorded before
  the field existed read as untyped. `assembly store doubts` shows the reason
  on each doubt; the per-sector view is `store.uncertainty_taxonomy`, which groups
  the confirmed reasons by the doubted company's sector.
- **Join receipt** — `join-receipt.json` in a `stage join` run dir: the
  idempotency key (the digest plus the exact review workspace — the
  packet-stage manifest and the review decisions), the proposal artifact
  and its hash, the counts, and the registered Join id once it exists. A
  run that dies after proposing but before registering resumes from the
  receipt (same dir, same proposal, no re-propose); a changed decision
  means a new key and a fresh proposal; `--again` always means fresh.
- **Workspace overlay** — a staged packet workspace shares its base by
  hardlink where the filesystem allows (about 500 KB stays shared per
  workspace; the inbox tables are rewritten by staging itself, so they
  detach at prepare time) and copies across devices. Safe because every
  rewrite goes through `write_rows` (temp file + rename), which detaches
  the link, so the source is never written through a shared inode.
- **Run index** — `assembly stage runs`: the run folders under the
  artifact root, each with its kind, digest, size, and whether it is safe
  to delete under the proposed retention rule (digest has a registered
  Join, not the newest of its kind, older than 30 days, and not the
  current Join's dir). `--prune` previews the deletions; `--prune
  --apply` deletes only the folders marked safe. The 30-day window is
  the proposed rule; the owner confirms it.
- **Geocode cache** — one row per normalised address (`geocodes` table,
  schema 9): the latitude and longitude Nominatim returned for it, the
  level the address was taken at (address, city, county, region), how it
  was resolved, and when. A facility resolves through its own address
  (else its city); an event through its location (else its county, else
  its jurisdiction). The coordinates are derived through the cache —
  never stored on the entity, which has an hq_city at most. A failed
  resolution is never cached. `assembly store geocode` fills the cache,
  preview then `--apply` with the plan hash.
- **Watch-list** — `assembly watch`: one entry per entity, naming the
  sources to check (its website by default, classed company-newsroom),
  the triggers (new page, new filing, mention) and a cadence — derived
  from the entity's past activity (an event in the last week means
  daily, quiet for three months means monthly, bounded 1–30 days) or
  pinned by the owner with `--cadence`. A check fetches each source and
  compares it with the evidence cache: a change becomes a `watch_hit`
  gap and a new cached copy, an unchanged source records only the
  check, a failed fetch records a `failed_fetch` gap. The check never
  interprets what changed — that is the model's job on the lead. The
  list lives in its own coverage.sqlite, not in the intel store.
  Paused watches never come due; an explicit `watch check --watch`
  still checks one.
- **Lifecycle linking** — `assembly lifecycle`: a new report about a
  project that already exists is matched to that event as a stage
  update, not a new event. The matcher ranks the entity's existing
  events by score components (type, location, descriptors, time
  order) and never links across different entities on its own. A
  person confirms the link on the EVENTS sheet (`linked_event_id`,
  `linked_stage`); the Join then writes a stage-history row for the
  existing event instead of creating a duplicate, and a refused link
  (missing event, wrong entity, bad stage) falls back to a new event.
  A recorded link is never written twice, and a re-run does not
  create the duplicate either.
- **Revisit schedule** — the stage schedule: announced or intent at
  30/60/90 days, application or approved plan at 60, award or under
  way at 90, completed or reported-only never. A due revisit becomes
  one `stale_event` gap per event; closing it advances the next due
  date to the next offset in the ladder. When every offset has
  passed the ladder is exhausted until a new stage update re-arms it.
  `assembly lifecycle revisits` lists what is due; `--apply` creates
  the gaps.
- **Join-service help** — `join-service --help` now lists every verb
  (propose, stage, packet, edition, inspect, records, warehouse);
  `packet --help` lists match and stage, and `warehouse --help`
  reaches the warehouse CLI. Help works with nothing configured — no
  artifact root, no review workspace.

## One-page diagram

```
Question ──► Bundle (frozen) ──► Dispatch ──► executor ──► arrival
   │                                                          │
   │  owner approves the bundle                               │ receive
   ▼                                                          ▼
 Digest ──► Packet (staged workspace) ──► Record decisions
   │                                            │
   │  owner accepts/rejects the digest          │ owner decides each record
   ▼                                            ▼
 Join (exact changes) ──► Bay (isolated stage) ──► Promote ──► Edition ──► Publication
   │                         │                        │             │              │
   │  owner reviews the      │  bay is not a merge    │ owner       │ drafts only  │ human push
   │  exact proposal         │                        │ verifies    │              │ publishes
   └─────────────────────────┴────────────────────────┴─────────────┴──────────────┘
```

The human gates, in order: the bundle is approved, the digest is accepted
as a batch, each record is decided, the exact Join proposal is reviewed,
the promote plan hash is verified. Nothing after a gate re-decides what
the gate decided: a Join carries the exact rows, a bay carries the exact
Join, an edition carries the exact bay.
