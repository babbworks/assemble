> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../docs/IMPORT-POLICY.md).

# ABC

A local company architecture and relationship-drafting tool for people and agents. Start with an intention, an opportunity, an existing undertaking or a minute operational detail. Preserve it, browse related starting points, and develop a linked draft company model.

**Working local prototype:** 26 entry families / 260 starting points, exact originals, typed company models, multi-party contracts, nested commentary, twelve script compilers, retained Preparation Bundles, selective agent refinement, local exact-version commitments, checkpoints, dated reports, typed address resolution and a Style B browser workspace. Runtime has no third-party dependencies.

**Operational extension:** optional scoped Workwarrior assignments, attempts, returns and method-qualified inventor lenses; native MAKE frozen-Dispatch inspection; connected Style B Home/MAKE/WORK views. See [operational providers](docs/operational-providers.md) and the [roadmap / dependency matrix](docs/operational-roadmap.md).

**Scope:** internal decisions are explicitly scoped to the local OS principal; external counterpart acceptance remains unconfirmed. Embedded AI, automatic GitHub/Linear synchronization, agent execution, organizational branch/merge and final Mach integration remain pending. Starting-point labels are navigation, not promises that those specialized actions execute.

## Start

Python 3.11+ on a local POSIX filesystem. No installation is required:

```sh
bin/abc
bin/abc entries
bin/abc entries contract
bin/abc entries --all
bin/abc entries --search statistic
bin/abc describe --json
```

In a terminal the opening menu is interactive. With piped/nonterminal input it prints and exits, so agents do not hang. Use `--interactive` to explicitly script the guided menu. Menu numbers do not allocate permanent identities.

## Create a private workspace

Keep data outside this source repository and outside the existing MAKE store. Commands preview before writing:

```sh
bin/abc --workspace /absolute/path/to/company-data init --name 'My company'
bin/abc --workspace /absolute/path/to/company-data init --name 'My company' \
  --apply --plan-sha256 HASH_FROM_PREVIEW
```

Set `ABC123_WORKSPACE` to that directory if desired; no global configuration or shell file needs changing. A workspace is a local namespace with its own sole issuer, independent of existing MAKE IDs.

## Capture original material

```sh
bin/abc --workspace /absolute/path/to/company-data capture \
  --text-file intention.txt --key first-intention
# Inspect the preview, then repeat with --apply --plan-sha256 HASH_FROM_PREVIEW.
```

Use `--entry` with any exact key from `entries`, or leave classification open. Entire UTF-8 originals, CRLF and trailing spaces survive capture. Trust defaults to unresolved. A source/trust label and actor name grant no authority.

## Develop a proposed company

`entity --from FILE` creates a typed draft. `contract --from FILE` creates a relationship among existing objects. `propose --from FILE` creates an entire linked draft arrangement atomically, using descriptive local @keys. All require `--key`; all preview by default.

See the example architecture (`source reference: examples/company-proposal.json`) and [the complete input schemas](docs/agent-protocol.md). The original capture's actual ID can be added to `capture_refs`; no IDs should be invented.

```sh
bin/abc --workspace /absolute/path/to/company-data propose \
  --from examples/company-proposal.json --key first-arrangement --json
bin/abc --workspace /absolute/path/to/company-data architecture --json
```

The example needs no actual provider, partner, employee or budget. Its terms remain proposals. To see capture, linked architecture creation and audit run together in an isolated temporary workspace:

```sh
python3 examples/demo.py
```

## Change and inspect

```sh
bin/abc --workspace /absolute/path/to/company-data list
bin/abc --workspace /absolute/path/to/company-data show ACTUAL_ID
bin/abc --workspace /absolute/path/to/company-data revise \
  --from change.json --key precise-change --expect CURRENT_REVISION
bin/abc --workspace /absolute/path/to/company-data history ACTUAL_ID --json
bin/abc --workspace /absolute/path/to/company-data trace ACTUAL_ID --json
bin/abc --workspace /absolute/path/to/company-data diff ACTUAL_ID \
  --from-revision 1 --to-revision 2 --json
bin/abc --workspace /absolute/path/to/company-data audit --json
```

A change file is `{"id":"ACTUAL_ID","changes":{"title":"A revised title"}}`. Unknown fields, original-text rewrites, stale revisions, unresolved references and changed request payloads are rejected. Definition revisions remain drafts; separate scoped decisions and reports express internal commitment and attributed activity.

## Agents

Structured commands accept `--json`, including errors. `serve` is an explicit foreground process. `describe --json` lists actual operations, schemas, semantic constraints and capability limits. An external reasoning agent can read source captures and submit structured proposals without an embedded model provider.

Export a preview with `--json` and apply that exact plan with `apply --plan-file PLAN.json --plan-sha256 HASH`. Reusing its request key for identical input returns the original receipt; changing input under that key is a conflict. Plans bind dependencies and are revalidated inside the transaction.

## Development

```sh
python3 -m unittest discover -s tests -v
python3 examples/demo.py
```

[Preparation and lifecycle](docs/preparation-and-lifecycle.md) · [Architecture and authority decisions](docs/architecture.md) · [Agent protocol](docs/agent-protocol.md) · [Implementation status](docs/implementation-status.md)

## Prepare, review and follow operations

```sh
bin/abc recipes --json
bin/abc --workspace DATA compile --from recipe.json --json
bin/abc --workspace DATA operating --json
bin/abc --workspace DATA impact ACTUAL_ID --json
bin/abc --workspace DATA resolve 'ABC 1 C 1 B' --json
bin/abc --workspace DATA serve --port 8769
python3 examples/lifecycle_demo.py
```

Route resolution requires prior explicit registration; example codes are not allocated automatically. The synthetic demonstration uses temporary data and makes no actual outward commitments or deliveries. See the preparation/lifecycle guide for exact authority, recipe, freshness and integration boundaries.
