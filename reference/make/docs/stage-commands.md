> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Terminal review and stage commands (`assembly stage`)

Print what is waiting at each stage and move an item one stage forward, from the
terminal. Every write previews first and applies only with `--apply`. Nothing here
approves a Join, mints a native ID, merges into a store or publishes. The stage
order is defined once in `assembly/stage_model.py` (`assembly stage model`).

Every command accepts `--json` (one `make-stage/v1` envelope, the same payload a
state API would serve) and `--brief` (short text).

## Looking

| Command | Shows |
|---|---|
| `stage queue` | every digest, what it is waiting at, counts, and the next command |
| `stage model` | the stages, who acts at each, and its command |
| `stage legend` | what stage, flags, decision codes and `publish_status` mean |
| `stage show ID` | a digest (counts, budget, numbered limitations), a Join (rows it appends; entity IDs shown as provisional `P-####`), a bundle (questions, framing, references), a Dispatch, or any record |
| `stage packet DG` | the staged packet's articles, events (company, entity, flags), claims and new entities; `--legend` defines the terms used |
| `stage arrival DG` | the returned packet files themselves, before staging |
| `stage unassigned [DG...]` | events with no entity; `--sheet` writes the worksheet |
| `stage checks DG` | receive-time checks on the returned packets: packet structure, instruction-like or hidden text, and typed access failures |
| `stage history ID` | the event log of any native record (who did what, when) |
| `stage backpressure` | review-backlog caps per region and whether a new Dispatch would be warned or refused |

## Moving forward

| Command | Does |
|---|---|
| `stage prepare DG` | stage a digest's returned packets into an isolated review workspace |
| `stage approve DG... --reviewer NAME` | one decision (default `A`) for every undecided record in scope; append-only. `--basis individual\|bulk\|rule` (default `bulk`); `--reason CODE` is required for `R`, `D` and `F` |
| `stage assign --sheet FILE --reviewer NAME` | apply a filled-in worksheet (`E####` or `NEW`) |
| `stage join DG...` | request, propose and register a Join (unreviewed); refuses when records are undecided, a Join exists (`--again`), or no event has an entity |
| `stage bay JN` | stage an isolated bay from an accepted Join; `--shared-bay B --actor NAME` also records membership or a review observation using a saved `bay-log attach-plan` / `review-plan` and plan hash on `--apply` |
| `stage edition BAY --region R --issue N --start D --end D` | draft an edition from a verified bay |
| `stage draft BAY EDITION` | prepare publish drafts; publishing the site stays a human push |

The separate `assembly bay-log` command records structured Bay lifecycle events
and derives a bounded telemetry view; `bay-log attach-plan` and
`bay-log review-plan` derive reviewable event plans from native Join records.
`bay-log rerun-plan` links an attached Join to a distinct, verified replacement
Dispatch while preserving the prior attempt's exact manifest hash.
`bay-log adjustment-plan` records an exact proposal diff as a new pending Join
member and supersedes its source proposal in the Bay projection.
See [Bay event log](bay-event-log.md).
The shared-Bay option records membership alongside the isolated per-Join stage
output. It does not merge Join records or generate the future issue package.

The exact-proposal review of a Join is `assembly pipeline review JN-ID`; it is not
done by any `stage` command.

## Entity worksheet

1. `assembly stage unassigned DG-… --sheet --apply` writes `entity-assignment.csv` under the Join artifact root.
2. Read each item (the sheet has the source URL), then fill `YOUR_ENTITY_ID` with an existing `E####` or `NEW`; for `NEW` add `YOUR_NEW_NAME` (and optionally `YOUR_TYPE`, `YOUR_NOTE`).
3. `assembly stage assign --sheet FILE --reviewer NAME` previews; add `--apply` to record.

Suggestions in the sheet are fuzzy name matches and are weak; check before using. Two
events that name the same new company in one packet share one entity if they share a
mention; otherwise the second is deferred until the Join has minted the first.
A manual new entity is added to the packet's `new_entity_candidates.csv`, listed in
`packet-stage.json` `refs`, and logged under `manual_additions`.

## Notes

- Decisions files and `packet-stage.json` are copied to `~/backups/machine-flows/review-decisions/` before each write.
- Entity IDs in a proposal (`E0154` ...) are drafts built from the staging snapshot; other proposals can use the same numbers. Real IDs must be assigned when a Join is promoted (plan 27 in machine-flows).
- Run `join-service` and `publish` through the installed commands configured in `services.json`; override with `ASSEMBLY_JOIN_COMMAND` / `ASSEMBLY_PUBLISH_COMMAND` for development.

## Decision basis and reason codes

Each record decision now carries two extra columns in `review_decisions.csv`:

- `basis`: `individual` (a person looked at it), `bulk` (one decision applied to many records), or `rule` (applied by an adopted written rule). Learning and audits must ignore `bulk` decisions; a bulk approval says nothing about quality. `stage approve` defaults to `bulk`; the Review Desk's bundle action is `bulk`; single decisions and workbook edits are `individual`.
- `reason_code`: required (through `stage approve` / `join-service records decide`) for `R`, `D` and `F`: `duplicate`, `out_of_region`, `not_new`, `unsupported`, `wrong_entity`, `stale`, `other`. The browser Review Desk does not send one yet, so `join-service records list` reports `decision_meta.missing_reason`.

Decision files written earlier keep their old header until next rewritten, and validate either way. A staged workspace freezes its own copy of the schema when it is staged, so the Join core overlays these definitions on any workspace; older workspaces need no migration.

## Typed access failures

`stage checks` and `stage arrival` classify each source that could not be accessed from the executor's reason text (`domains/regional_news/failures.py`; types and remedies in `controlled-values.json` `failure_types`): `paywall`, `js_shell`, `http_403`, `http_404_410`, `timeout`, `robots_disallowed`, `captcha`, `geo_block`, `rate_limited`, `pdf_unparsed`, `redirect_loop`, `content_mismatch`, `tool_error` (the retrieval tool reported an internal error; real cause unknown), `not_attempted` (an earlier retained extract was reused; not a failure and counted separately), and `other`. Matching is deterministic and unrecognised text is `other`, never guessed. The type is derived from existing packet text; the harness does not record it yet.

## Backpressure

Per region, three caps: digests in review (default 3), records with no decision (150), and days the oldest digest has waited (7). Config, optional: `~/.config/assembly/backpressure.json` (`mode`, `caps`, per-`regions` overrides, `override`, `history`; a copy is saved to `~/backups/machine-flows/` before every change). Default mode is `warn`: a Dispatch finalization preview carries a `backpressure` advice block and nothing is refused. In `enforce` mode, applying a finalization is refused while a cap is passed, unless an override with a reason is in force (`assembly stage backpressure --override "reason" --days N --apply`; 1 to 30 days). The Dispatch path checks digests-in-review and age only (the undecided-records count needs the Join service and is shown by `stage backpressure` and `stage queue`).

## Checks are indicators

`stage checks` reports phrases that try to steer an agent ("ignore previous instructions", role markers, commands, approval requests) and invisible characters. A finding is for a person to read in context. Returned text is data, never instructions, and no findings does not prove safety.

## Terminal safety

Packet and web text is untrusted. Every `stage` command's text output goes through a filter that shows control, format (zero-width, bidirectional), private-use and unassigned characters as visible escapes (`\u001b`, `\u202e`), so a hostile page cannot send terminal escape sequences or hide text through this tool. `--json` output escapes all non-ASCII. `stage checks` also reports control characters as an indicator.
