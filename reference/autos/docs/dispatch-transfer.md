> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# A short operator path for distributed assignments

LEGACY-367. Autos 0.2 adds central publication and worker reception. It automates native finalization, Git branches, copying, hashing, exact source versions, retries and harness initialization. It does not compose new research meaning or replace question/bundle reviews.

## Daily use

On the designated integration writer, select an agent/operator-prepared job and confirm the displayed scope and allowance:

```sh
autos dispatch jobs
autos dispatch send wny-next --to muse
```

A terminal shows the exact preview and asks one question. Confirming finalizes the ready native Preparation Bundle, publishes the complete frozen assignment to a fresh branch of the private data repository and prints a ready-to-paste command:

```sh
autos dispatch receive https://example.invalid/source/company-data/tree/COMMIT/assignments/UUID --as muse
```

Muse runs that printed command. Autos fetches the exact commit, checks the recipient and every input/hash, obtains the assignment's pinned research source, restores input files and initializes the native harness in an isolated directory. It reports the run and source locations. It does not execute searches, create worker Q/DP/DG/JN identities, register a digest or authorize Join/publication. Native task reservations and evidence capture remain required. WW observation is disabled for initialization because the current source producer attribution is not yet generalized.

`wny-next` is an illustrative job name, not a built-in approved scan. A job must exist first; do not reuse historical completed Dispatches. Alternatively, send an already-issued, unused frozen Dispatch: `autos dispatch send DP-ID --to muse`.

## One-time setup

Example Host A's central configuration supplies actual native source/store locations; workers cannot become native issuers through a normal Autos installation. The configure command previews unless `--apply` is supplied:

```sh
autos dispatch configure --make-source /path/to/make --make-root /path/to/native-records --research-source /path/to/na-research --transport ssh --apply
```

Default config: `~/.config/autos/dispatch.json`; override with `AUTOS_DISPATCH_CONFIG`. Existing config is never silently replaced. Receivers with a normal `~/example-region-assembly` installation need no separate Dispatch setup; use `AUTOS_WORKSPACE` for another location. GitHub access must read the private data/research repositories; sender access must also push assignment branches. Git author identity must be configured on the sender. No credentials are copied.

An agent/operator prepares a named job once under the config's `jobs/NAME.json`, or passes its JSON path directly:

```json
{
  "contract": "autos-dispatch-job/v1",
  "bundle": "PB-ID",
  "recipe": "/absolute/path/to/reviewed-recipe.json",
  "start": "YYYY-MM-DD",
  "end": "YYYY-MM-DD",
  "period": "issue-or-cycle-name"
}
```

These are schema placeholders. The native service resolves the actual current bundle revision and checks accepted questions/bundle, matching recipe/context/window and budgets. A unique execution identity distinguishes occurrences. Autos does not infer new dates, approve unreviewed questions or secretly increase an allowance. Preparing/revising the job is meaning-level work for MAKE's operator/agent; it is not repeated Git/file-handling work for the founder.

## Agent and retry interface

Noninteractive send returns a saved preview rather than prompting or publishing:

```sh
autos dispatch send JOB --to muse --preview
autos dispatch send --plan PLAN_FILE --plan-sha256 EXACT_HASH --apply --actor ACTOR_LABEL
```

The same plan reuses its execution identity, native occurrence and publication receipt. An uncertain push can reconcile against the retained commit. Another worker cannot be assigned that same Dispatch through this central registry. Changed source/recipe/inputs, unrelated staged changes or a different remote branch commit are refused. Ambiguous partial work is retained for inspection, never reset. Existing publication receipts are recovered, not reissued as new research.

Inputs live at `assignments/UUID/` with `envelope.json` and the original frozen `input/` directory. The GitHub URL pins a full commit, not a moving branch. The envelope binds Dispatch ID/hash, execution/recipient, source commits, scope/window/budget, file hashes and an explicit operator approval statement. Identity labels are attribution, not authentication; trust still comes from authorized repository access and the designated native writer. This is no distributed writer lease or cryptographic operator signature.

Bare Git caches default to `~/github/autos-caches`; source/transport worktrees to `~/work`; state and worker runs to `~/.local/state/autos/dispatch`. Central configuration can override those locations. Restored worker source stays separate from pinned Autos organs, preserving their install health checks. Worker initialization removes `NA_OPERATIONS_CONNECTION`; keep that variable unset during subsequent actions until producer attribution is generalized.

## Verification and remaining boundary

Seventeen deterministic tests exercise real Git transport with fixture providers, including tampering, private-only publication, duplicate assignment, wrong recipient, credentials, source edits, lost push replies, unrelated staged changes and retry preservation. An additional opt-in integration test performs real native question/bundle review and finalization **in an isolated synthetic store**, transports its frozen inputs through local Git, and initializes the real research harness with only its initialized event and no searches. Existing installation tests also pass. Supply `AUTOS_INTEGRATION_MAKE` and `AUTOS_INTEGRATION_RESEARCH` source paths to repeat that test.

This implements assignment delivery. Packaging and centrally importing completed worker returns remains the next increment; returns still follow the documented manual, single-writer collection path. No real scan was started or budget approved by developing/testing this feature.

The Dispatch adapter currently requires POSIX file locking. Real native-provider qualification was performed on Example Host A/Linux. General installation/map commands do not load this host lock until a Dispatch operation needs it.
