> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Operations Service adoption path

Status: ownership transfer complete on local branches, 2026-11-22. WORK owns
the only maintained Operations implementation. Workwarrior retains a
compatibility forwarder; the optional full Workwarrior tool is not a default
Autos organ. No install, push, repository creation, schedule, live-store
migration or publication occurred.

## Current source checkpoint

- WORK package: `f1b0c46816a130b10f40069cffa8d1c28fea3f26`.
- Workwarrior cleanup/forwarder: `b70e308c1e98553fad5d3ddcc98b0dca0a7bf141`.
- Autos code-only deployment recipe: `9c8818778ccb5d5cbe56fd20b3b57e845afe8fcc`.
- WORK integration/source maps pin Operations to the package commit; Autos pins
  the recipe; the optional Workwarrior forwarder pin names its cleanup commit.
  These local branches are not stranger-fetchable until the separately
  approved repository-copy and push review.
- The filtered history retains 31 Operations-related commits from the
  owner-approved Workwarrior source and prunes 172 unrelated commits. The
  [transfer plan](operations-source-transfer-plan.md),
  [receipt](operations-transfer-receipt.md), and
  [commit map](operations-history-map.csv) record the mapping and checks.

## Qualification and limits

The exact WORK package passed 23 service tests, 27 intake/timing/lens/source
projection tests, and three direct executable/help BATS checks in disposable
scratch exports. The Workwarrior forwarder passed two BATS checks in scratch.
Autos static syntax and Example Region manifest validation passed; its test suite,
package install and runtime install were not run. No live provider, real store,
or released record was used.

Operations is a Python standard-library service with a separate SQLite store,
scope, command and record authority. It operates without Workwarrior. The
Workwarrior `ww operations` compatibility command forwards to the installed
`operations-service`; it does not retain another Operations implementation or
store. MAKE's Operations and optional Workwarrior projections have separate
delivery paths. End-to-end live enrollment/return, provider capture and
Workwarrior event correlation remain unqualified. A code-only Workwarrior
projection adapter is future work.

## Adoption sequence

1. Complete the separately approved repository-copy, scrub and push review so
   the pinned WORK and Autos revisions are fetchable by a clean installation.
2. Qualify Autos tests, package closure and installation in a disposable
   system root before any real machine install.
3. Install Operations independently, with external data roots and explicit
   organization/instance/profile scope. Keep Workwarrior optional.
4. Qualify MAKE enrollment, attempt updates, return handoff and replay against
   isolated stores before enabling provider capture or scheduling.
5. If desired, define a code-only Workwarrior adapter package for separately
   configured resource projections and telemetry correlation. Do not give it
   authority over Operations outcomes or Tasktivity status.

Human approval, task status, execution outcome and publication remain distinct
authorities. Operations may report attempt outcomes and agent recommendations;
Tasktivity owns accepted task lifecycle; native MAKE review and Join own their
decisions.
