> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# MAKE fetch and harness event map

Status: MAKE implementation is in commits `666fd48`, `caf449e`, `f0966ac`,
`2b67fc1`, `d230696`, `697df2f`, `5094350`, and shared-envelope conversion
`61936e8`, with private request-to-judged-article linkage in `ba8802c` and
hash-checked carriage through Return and Join staging in `b6aed0a`, plus a
read-only native review projection in `cb670da`, expanded to associated
candidate review decisions in `b1b1de3`;
Operations intake is WORKWARRIOR commits `51978e7`, `5b478e8`, and
`9cd9c3a`, Bundy interval projection `4a1bdc3`, and request-identity guard
`63c2e8f`.
Actual response times are recorded for candidates. Neither end is qualified;
there is no automatic or scheduled transfer. Track work in WORK/MAKE-owned
records; Linear is optional and never required. Exact query-text projection
remains open under Q-AB-05, while metadata-only fetch instrumentation proceeds
independently.

## Current observation surfaces

| Source | What it records today | Timing meaning and limit |
|---|---|---|
| `services/news_researcher/scanlib/runner.py:step` | Gather, shard, merge and check phase start/end timestamps. The run record also summarizes fetch activity counts/status by event type without carrying request URLs. | Wall-clock timestamps from `now_fn`; no monotonic phase duration is emitted by `step`. |
| `scanlib/runner.py:_run_shard` | Shard start/end, attempts, status and a `seconds` value. | `seconds` uses `time.monotonic()` and spans shard preparation, waiting for a parallel slot, adapter calls, retries and rate-limit sleep. It is elapsed shard time, not provider-process time or attention. |
| `scanlib/adapters.py:Adapter.run` | A separate monotonic adapter-call duration in `AdapterResult.seconds`, plus status, usage and transcript. | `_run_shard` now records each call's attempt number, wall-clock start/finish, status, monotonic elapsed time and duration basis in `timings.shards[].adapter_calls`; the existing shard `seconds` remains the wider interval, with its own explicit basis for setup, slot wait and retries. A wrapper exception is recorded as `collector_error` with separately measured elapsed time. These fields are optional in the run schema so older records remain valid. |
| `scanlib/gather.py:gather_source` and `gather_all` | Per-source accessed/reason/found/candidate counts, flags, candidate URL, response error and `fetched_at`; source-level request refs and each fetched candidate's request ref. | Candidate `fetched_at` is now the fetcher's UTC completion time; a cache hit preserves the original response time. Request refs point to local fetch journal events. |
| `scanlib/fetch.py:Fetcher` | Public-address and robots checks, per-host delay, retries/backoff, response limit and total-response deadline. It emits `assemble.activity/v1` request, cache-hit, attempt-start/completion, retry and final-completion observations. | Local scan capture writes metadata-only events in the external run workspace and exact URLs in a separate owner-only map. `activity_ref` groups one request and its attempts; source ID stays in request data. The private `assemble.fetch-article-link/v2` projection joins each request to its exact `research.fetch.requested` event ID, judged article refs and content hashes without URLs or text. Operations has a separate bounded preview/apply intake for the event file; no schedule or automatic upload is enabled. |
| Return and Join packet staging | `news-researcher arrival --fetch-activity-links PATH` validates v2 links against packet run IDs, article refs and content hashes, then places the exact sidecar in the return receipt. `join-service packet stage --fetch-activity-links PATH` maps packet-local article refs to native Join `article_id`s, copies the sidecar into the staged review workspace, and records the source hash in `packet-stage.json`. | Both handoffs are explicit. The sidecar carries request and exact event identities; the complete event journal remains in the private run workspace. It is provenance evidence only and does not make or change digest, record or Join decisions. Its references contain no URL, query text or article text. |
| Native review projection | `join-service records fetch-lineage --review-root PATH` rechecks the sidecar hash, packet hashes, link identity and article mapping, then reports current article, event, claim, relationship, person and new-entity decisions associated with the linked article. | Read-only and status-only: review dispositions retain their native meaning; they do not prove page comprehension or claim truth. The v2 event ID can be looked up in the retained private run journal; that journal is not independently copied into the Join workspace. |
| `services/news_researcher/harness.py` journal | Hash-chained `initialized`, `reserved`, `action-finished`, `checkpoint`, `repair` and `closed` records. The explicit `harness fetch` action uses monotonic time to calculate a rounded-up minute charge. | Journal event time is UTC wall clock; it does not persist monotonic boundaries. The fetch minute value is an estimated/enforced resource charge, not exact elapsed seconds. |
| `services/operations/operations_bridge.py:project_run` | Maps harness reservations and finishes to deterministic `make.*` source observations with journal sequence/hash and `occurred_at`. | This remains the harness projection and still copies `reserved.payload.request`; Q-AB-05 must settle exact request/query retention before enabling it. The separate fetch importer excludes query text and maps request/attempt start/end boundaries into Operations' reconstructed activity intervals for Bundy. |

The relevant source hashes at the reviewed commit are: gather
`f3ed765011f07322b31dcf65839df4baa7ef2026f1003efaeeec90be1911ec6a`, fetch
`35a1e4a23991e0d3e82db0833fcb32a3c2f30fe487f6294b90b5cf1e21950bf4`, runner
`c08aeac5152eeb4ee454d748c045fa25abebf5f04e5b466083cdd873c046a105`, and
Operations bridge
`2ceaaec5155043520c8ba09698e6161325ca3ebcf167be1268f277d2104ccdfd`.

## Bounded implementation sequence

1. Correct the misleading candidate `fetched_at`: use an actual response
   observation time from the fetcher or remove the field until it can be
   measured. Add a no-network synthetic test that proves it is after the
   request began and is not copied from the run-start timestamp.
2. Preserve `AdapterResult.seconds` as a separate provider-process duration.
   Keep the existing shard elapsed interval but name its basis and ensure it
   includes queue/setup/retries only where intended. Add synthetic delayed-slot
   and retry cases so the two durations cannot be conflated.
3. First fetch lifecycle capture now exists with opaque request IDs, run/source
   refs, UTC observation times, monotonic durations, retry outcomes, status and
   byte summaries. MAKE now rebuilds a bounded private mapping from request refs
   to judged article refs and content hashes, and Return/Join staging preserve
   the map into `packet-stage.json`. `join-service records fetch-lineage` now
   gives a read-only projection of current native article and candidate
   decisions against the mapped refs. Next qualify cache, retry, robots and
   recorder-failure cases.
   Bind events to Dispatch/task/action identity where available.
   Keep wall and monotonic clocks distinct; do not infer pauses or useful
   attention from gaps.
4. Project those observations to Operations with stable source-event IDs and
   idempotent receipts. Preserve the native harness journal as the source of
   truth; Operations remains a derived observer and Workwarrior remains an
   optional independent projection.
5. Add a replay test for duplicate delivery, a recorder-unavailable case, and a
   no-content assertion. Do not record response bodies, prompts, tool
   arguments, exact search/query text, credentials or company records. Use only
   opaque request IDs or approved derived features until Q-AB-05 resolves the
   query-retention boundary.

## Distinctions to preserve

- An HTTP fetch is not necessarily a semantic search query. Report each only
  when the source can count it directly; do not infer query totals from pages.
- `started_at`/`finished_at` wall times establish human-readable boundaries;
  monotonic elapsed values establish duration only inside one running process.
- Provider process time, shard wall time, run wall time, fetch latency, retry
  waits and estimated effort are distinct measurements. Keep their method and
  uncertainty labels in the event data and narrative.
- A hash-linked observation can establish which request/action record was
  observed. It cannot establish that an agent read, understood or acted on the
  fetched content.
