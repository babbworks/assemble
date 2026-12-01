> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../../docs/IMPORT-POLICY.md).

# MAKE activity observation contract

**Status:** design draft. This document defines an observation model; it does not
authorize new execution, external publication, or automated review decisions.

**Implementation checkpoint (2026-11-20):** Mach now records process start/end
with UTC timestamps and a monotonic elapsed value, plus provisional metadata-only
provider adapters for Codex, Claude, Grok and Cursor. Those adapters share one
`assemble.activity/v1` envelope writer; provider parsing remains separate and
unqualified. Raw structured output is held in memory while parsing, and local
private transcript files are capped at 8 MiB. Structured-provider process
completion events now include a content-free stdout receipt span: first/last
collector-observed UTC times, monotonic offsets from process start, reader-segment
count, and UTF-8 byte count after text decoding/newline normalization (Mach
`9be5dad`, with cap-boundary coverage in `11f72a3` and metric naming clarified
in `9209796`). The field is `observed_text_bytes_utf8`; it is not a raw
wire-byte count. These are pipe-reader measurements; they do not give individual
provider-event arrival times, and their gaps do not establish pauses or useful
work. Operations source intervals support explicit start/pause/resume/finish
boundaries and keep elapsed wall time separate from explicitly active segments.
These are local, unpushed changes; provider fixture qualification remains open.

**MAKE fetch timing (2026-11-22):** each private per-run FetchActivity envelope
now records a top-level `collector_elapsed_monotonic` offset from that recorder's
start. A completed request's existing `elapsed_monotonic` remains its measured
duration; the two values are not conflated. Operations validates and retains the
boundary offset so reconstructed fetch intervals can distinguish a UTC rollback
from invalid ordering. Focused synthetic checks pass in scratch for both the
MAKE envelope and Operations intake/projection. The full MAKE suite was started
in scratch but interrupted after host memory pressure was observed; no live
fetches or provider commands were run.

**Claude retry observation (2026-11-21):** Mach now recognizes Claude Code's
`system/api_retry` event and emits `agent.provider.retry` with bounded retry
attempt, maximum retry count, delay, optional HTTP status, and optional
no-response wait measurements. It retains `error` only when it matches Claude's
documented closed error-category enum. Provider UUIDs, session IDs, raw error
text and unrecognized fields are not copied into the shared event. Grok is explicitly
excluded until its retry envelope is confirmed. Operations intake accepts the
same fields with strict integer and range validation. This is fixture-qualified
at the parser and intake boundaries only; no live provider session was run and
the installed Claude CLI's version-specific retry event availability remains
unverified.

## Purpose

Record enough of a MAKE run to reconstruct what happened, when it happened, what
changed direction, and which evidence supported its outputs, while keeping routine
recording out of the agent's prompt and memory burden. The record is operational
evidence, not a transcript of private reasoning and not an approval authority.

## Current baseline

MAKE already has several useful records:

- The regional harness appends hash-linked `reserved`, `action-finished`,
  `checkpoint`, `repair`, and `closed` events to each run journal.
- An applied harness command calls `after_native_command`, which projects current
  journal observations into Operations and retains a pending reconciliation record
  if the Operations write fails.
- Operations already accepts idempotent external source observations and records
  service-side `recorded_at` separately from the source `occurred_at`. External
  producers cannot issue native attempt, assignment, or return events.
- The bounded harness fetch records a page artifact, response metadata, and elapsed
  time. The scan runner records gather/shard/merge/check timings and shard attempts.
- Research packets contain query text, lane, and result-yield fields. Those query
  and yield fields are currently agent-reported; they are not proof that a provider
  executed the query or inspected the reported number of results.

The main gaps are provider-tool events that occur between harness commands,
per-request behavior in the gather fetcher (including retries and cache hits), and
explicit links between query activity, evidence use, analysis output, and later
review outcomes.

### Provider capability check

Local CLI interfaces and vendor documentation confirm that Codex, Claude Code,
Cursor, and Grok can expose machine-readable output. This confirms that provider
adapters are feasible; it does not yet confirm that a common parser can reliably
recover every event or that every interactive session is observable.

| Provider | Structured boundary confirmed | What it can contribute | Adapter status |
|---|---|---|---|
| Codex CLI | `--json` emits JSONL events; thread, turn, and item envelopes are defined in the official SDK event types | Thread reference, turn outcomes, item category and item lifecycle; command text, file paths, reasoning and item content are excluded | Mach has a provisional metadata-only parser for tool-category items and final agent message; sanitized fixture qualification still required |
| Claude Code | Print mode supports `--output-format stream-json`; `--verbose` emits full turn-by-turn output; optional partial-message, hook, and subagent events | Session and message boundaries; tool-use and tool-result blocks; provider does not expose a reliable occurrence timestamp in the normalized CLI records | Mach has a provisional metadata-only parser for complete assistant/user blocks and final result; schema and sanitized fixture qualification still required |
| Cursor CLI | Print mode supports `--output-format stream-json`; documented tool-call `started` and `completed` events carry call IDs | Tool category, call identity, completion/result envelope, and provider timestamps when present | Local Mach parser emits metadata-only started/completed/interrupted/incomplete events; still needs sanitized fixture qualification |
| Grok CLI | Installed 1.0.52 `--help` offers `streaming-messages-json` as NDJSON in Anthropic Messages wire format; native `streaming-json` is ACP session updates | Complete message/tool-use/tool-result blocks through the Messages format; native ACP remains a separate candidate for finer lifecycle coverage | Mach provisionally reuses its metadata-only complete-block parser; exact Grok envelope and sanitized fixture qualification are still required |
| Ollama | Not assessed in this round | To be determined | Explicitly deferred to a later provider-mapping task |

Provider streams can contain prompts, assistant text, file paths, file contents,
shell arguments, and tool results. The collector should parse in memory and emit
only the normalized event category, opaque provider/session/call references, timing,
bounded status/usage fields, and a content hash where needed. Do not persist raw
provider payloads as routine telemetry. When an event stream omits a completion
or disconnects, close the observation as incomplete/interrupted only when the
process or transport gives evidence for that; never infer successful completion.

The local CLI versions checked for this design note were Claude Code 2.1.81,
Cursor CLI 2026.10.16-e3cb207, and Grok CLI 1.0.52. These are a dated local
capability check, not minimum-version requirements. Recheck schemas against the
installed version when implementing each adapter.

Claude's CLI reference documents `--output-format stream-json` and `--verbose`
for full turn-by-turn output. The Agent SDK streaming reference documents
complete assistant content blocks, tool-use/tool-result flow, and the separate
partial-message stream. Mach currently consumes complete blocks only; it does
not request partial messages, hook events, or forwarded subagent text.
References: <https://code.claude.com/docs/en/cli-usage> and
<https://code.claude.com/docs/en/agent-sdk/streaming-output>.

Codex's `codex exec --json` event types are defined in the official SDK source:
<https://github.com/openai/codex/blob/main/sdk/typescript/src/events.ts>.
Mach consumes only the event type, selected item category/status and opaque
thread/item IDs; it does not retain the raw Codex JSONL stream.

Grok's `streaming-messages-json` and native `streaming-json` options were
confirmed from the installed Grok CLI 1.0.52 help output. The former is the
chosen first adapter boundary because it declares Anthropic Messages wire
compatibility; its precise stream envelope remains subject to fixture
qualification before relying on tool timing or lifecycle completeness. Mach
uses the same installed CLI's `plan` permission mode for read-only work and
`acceptEdits` for explicitly writable work.

Operations' source-activity projection now pairs explicit `activity-started`,
`activity-paused`, `activity-resumed`, and `activity-finished` observations.
Elapsed duration spans the full start-to-finish interval, while active duration
is the sum of explicitly observed running segments. Missing or invalid
transitions produce a visible incomplete interval; event gaps are not assumed to
be pauses. This projection is local and unqualified.

**Fetch instrumentation checkpoint (2026-11-21):** The News Researcher
`Fetcher` now emits local observations for logical requests, cache hits, each
network attempt, retries, and completion. During a scan, the runner appends
metadata-only rows to the private run workspace at
`fetch-activity/fetch-events.jsonl`; exact URLs are stored separately in
`request-urls.jsonl` with owner-only file permissions. Events link to the scan
run and source-catalog ID and use the same `assemble.activity/v1` envelope as
Mach. They carry status/reason, observed body bytes, and monotonic elapsed
seconds. Capture ends with an explicit limit event at either
100,000 rows or 7 MiB, keeping the journal within Operations' bounded 8 MiB
intake limit. Recorder failures are recorded as run limitations and do not fail
or repeat a fetch. The fetch journal and private URL map use no-follow,
regular-file opens, and an activity workspace that is itself a symlink is
rejected. Candidate `fetched_at` now comes from the response-completion
wall-clock stamp; a cache hit retains the original response's fetch time. These
records are local, retained with the short-lived run
workspace, and are not copied to the run archive or public repository. The run
record carries content-free fetch counts by event type. Operations has an
explicit bounded importer for the journal, but no automatic or scheduled
transfer is enabled. After merge, MAKE now rebuilds a separate private
`fetch-activity/article-links.jsonl` projection joining opaque request refs to
reviewable article refs, source IDs, content hashes and fetch timestamps. It
also carries the exact `event_id` of each `research.fetch.requested`
observation; the producer resolves it from the same run's bounded
`fetch-events.jsonl` and reports the link projection incomplete if a request
event is missing. The `assemble.fetch-article-link/v2` identity binds that event ID.
It contains no URLs,
query text or article text, has a 2 MiB cap, and is rebuilt
from the private gather inputs on resume. The link projection is not sent to
Operations or copied into the public run record. A non-captured result is
reported as a run limitation. An operator may attach the exact file to
`news-researcher arrival --fetch-activity-links`; arrival verifies each row
against the submitted packet's run, article reference and content hash before
copying it into the private return receipt. When staging that packet,
`join-service packet stage --fetch-activity-links` maps the article reference
to the native Join `article_id` and preserves the source file hash in
`packet-stage.json`. This is provenance only: native digest and per-record Join
decisions remain unchanged. `join-service records fetch-lineage --review-root`
is a read-only projection that validates the staged packet and maps each
request through its native article ID and request event ID to current article,
event, claim, relationship, person and new-entity review decisions from that packet. It does
not assert that a fetched page was read or establish claim truth. Neither end is
qualified by tests. The new module is included in the exact News
Researcher package and service-ownership manifests.

## Event envelope

Every observation should carry:

| Field | Meaning |
|---|---|
| `event_id` | Stable unique identity for idempotent delivery. |
| `event_type` | Versioned, namespaced action such as `agent.process.started` or `research.page.fetch.completed`. |
| `occurred_at` | UTC wall-clock time reported by the source that observed the action; null when unavailable, never replaced with a later parse/receipt time. |
| `collector_observed_at` | Optional UTC time the local reader observed the output bytes for an event whose source occurrence time is unavailable. It is not `occurred_at` and may reflect buffered pipe delivery rather than the provider's event time. |
| `recorded_at` | UTC time the local recorder durably accepted the event. |
| `elapsed_monotonic` | Optional duration measured by one process clock; never computed by subtracting unrelated machine clocks. |
| `collector_elapsed_monotonic` | Optional offset from the provider process start to the collector's observation of an output chunk. It is local monotonic evidence, not provider-reported duration. |
| `actor` | Human, agent, service, or external provider identity, with the basis for attribution. |
| `dispatch_ref`, `run_ref`, `attempt_ref`, `activity_ref` | Native IDs and hashes linking the event to its exact work context. |
| `parent_event` / `causation_ref` | Optional link for nesting, handoff, retry, or direction change. |
| `observation_basis` | One of `system_observed`, `provider_observed`, `collector_observed_output`, `provider_output_parsed`, `agent_reported`, `human_declared`, or `derived`. |
| `data` | Small typed payload; bulky content stays in an artifact referenced by hash and access policy. |

Late or corrected observations append new events. Missing stop events remain missing
until an attributable reconciliation is recorded. A collector must not invent a
successful stop when a process disappears.

The local activity JSONL is append-only and can contain the same stable `event_id`
more than once after replay. A downstream idempotent consumer should keep the
first row canonical, count later rows only when their stable envelopes match,
and quarantine a same-ID row with conflicting stable content. Collector receipt
and durable recording times are excluded from that content comparison. This is
not an exactly-once append guarantee; consumers must preserve the duplicate or
conflict evidence in their own receipts.

## Initial activity vocabulary

| Activity | Start/end or change events | Evidence attached |
|---|---|---|
| MAKE run and work-package attempt | `started`, `paused`, `resumed`, `handed_off`, `completed`, `interrupted` | Dispatch hash, task, actor, executor, provider receipt |
| Agent process and provider tool call | `started`, `completed`, `failed`, `timed_out`, `canceled` | Tool name, process/call ID, exit or provider status, usage if supplied |
| Search query | `submitted`, `results_returned`, `ended` | Query reference, stage/lane, provider, result count and linked result/page references |
| Page access | `requested`, `retrying`, `received`, `cache_hit`, `failed` | Canonical URL or private reference, response status, content hash, byte count, elapsed time |
| Parsing and candidate preparation | `started`, `completed`, `rejected` | Input/output hashes, parser/rule version, bounded reason code |
| Analysis and synthesis | `started`, `completed`, `revised` | Stage (`discover`, `judge`, `digest`, `verify`, etc.), input references, output artifact hash |
| Evidence use | `selected`, `excluded`, `challenged` | Evidence reference, claim/question reference, actor and basis |
| Direction change | `proposed`, `accepted`, `declined` | Before/after plan or query-set hashes, short reason code, decision actor/reference |
| Human review and decision | `opened`, `decided`, `reopened` | Exact reviewed digest/Join reference and native decision identity |

Events describe observable work. They do not claim to expose internal model thought.
Analysis is represented through explicit stage boundaries, tool activity where the
provider exposes it, and the inputs and artifacts produced.

## Query and outcome data

Keyword-to-outcome analysis needs the executed query, not only the final packet's
declared query row. Preserve the exact query in the run's restricted research
evidence when available. The operational event should use a query ID and exact-text
hash, plus normalized keyword/features and search stage/lane. Query text, terms,
provider results, and source content must remain within the configured private
service-data boundary; they do not belong in public code or public exports by
default.

Keep outcome measures distinct:

- Provider result counts and page opens are provider/system observations when
  instrumented; otherwise mark them agent-reported.
- Candidate relevance and query yield from an agent packet remain agent-reported.
- Evidence accepted or rejected in digest/Join review is a separate native human or
  policy decision, linked to the query and evidence references.

### Fetch observation points in the current source

The uninstrumented `services/news_researcher/scanlib/fetch.py` has a clear
observation seam: `Fetcher.get()` can distinguish an in-memory cache hit from a
new logical request; `_get()` owns robots handling and retry/backoff; `_once()`
owns each network attempt, HTTP outcome and response body byte count. The gather
path in `scanlib/gather.py` calls this fetcher for entry pages, feeds, sitemaps
and candidate articles, including from concurrent source workers. The bounded
`harness fetch` path is separate and already journals a reserved action and
sealed artifact.

An implementation should emit one logical `research.page.requested` reference,
then per-attempt `retrying`, `received` or `failed` observations, or an explicit
`cache_hit`. The request reference must connect to the source-catalog row and
resulting candidate/evidence hashes; do not put the URL, page title or body into
the general activity stream. Keep any exact URL in the existing private run
evidence layer. Record robots fetches as their own request references and keep
their relationship to the initiating page fetch. Append concurrency must remain
durable and ordered by sequence/causation, while wall-clock timestamps are
descriptive only and do not establish a global order across worker threads.

This permits later analysis of keyword features against both reported yield and
reviewed evidence without treating the first as ground truth.

## Collection and delivery

Instrument the execution boundaries that MAKE owns: the harness command journal,
the in-process fetcher, and the agent adapter. Provider-specific structured events
may enrich a generic process lifecycle; when unavailable, record the coverage gap
and retain agent-reported rows as such. A local append-only outbox should buffer
events and deliver them idempotently to Operations. Recorder failure must not cause
the agent to repeat research or erase the native MAKE journal.

Keep payloads bounded. Store query text and page bodies only in private run evidence
with hashes and retention rules; do not capture environment variables, credentials,
or private reasoning transcripts as telemetry. Raw provider transcripts, when
already required as evidence, remain separately access-controlled artifacts.

## Implementation sequence

1. Keep the versioned envelope and native harness journal authoritative; connect
   its operation/attempt observations to Operations without changing their
   native meaning. Explicit pause/resume interval projection exists locally but
   still needs qualification.
2. Query observations remain open. Metadata-only page-request observations now
   exist at the News Researcher fetch boundary, including retries and cache hits;
   request references now link privately to resulting article refs and content
   hashes. Next connect those evidence refs to native digest/Join review outcomes
   and qualify the lifecycle. Exact query-text projection remains an owner
   decision; it does not block these fetch observations.
3. Generic Mach process lifecycle observations exist locally. Keep UTC occurrence
   and receipt timestamps distinct and use the shared `elapsed_monotonic` field.
   The structured-output receipt span is aggregate process evidence, not a
   provider-event timeline or pause detector; individual provider records remain
   post-process parsed until a separately bounded streaming-parser design is
   qualified.
4. Qualify Codex, Claude Code, Cursor and Grok adapters against sanitized
   provider fixtures and explicit expected coverage. Current parsers are
   provisional. Ollama provider mapping remains deferred rather than blocking
   the initial Assemble collector.
5. Add derived timing and keyword-yield views only after source events and
   outcome denominators are qualified. Do not treat provider result counts or
   agent-reported yield as reviewed evidence.

The first implementation should not require a separate machine daemon. MAKE's local
recorder/outbox can establish event semantics and recovery behavior first. A
machine-level collector can later consume the same contract to cover additional CLI
agents outside MAKE's own adapter.
