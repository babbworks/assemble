# Handoff: Assemble, Stream and Bonjour — 18 December 2026

Status: review handoff. The Assemble service code and associated bridge are experimental; none is a production Stream conformance claim. Bonjour is a parallel design effort, not implemented by this branch.

## Materials in this branch

- [Service architecture](ASSEMBLE-SERVICE-ARCHITECTURE.md), [Stream crosswalk](STREAM-SERVICE-CROSSWALK.md), [service contract](SERVICE-CONTRACT-DRAFT.md), and [operation vectors](SERVICE-OPERATIONS-AND-VECTORS.md).
- [Logger and Questions](LOGGER-QUESTIONS-DRAFT.md), [local service foundation](LAB-SERVICE-FOUNDATION.md), and [implementation plan](IMPLEMENTATION-PLAN-DRAFT.md).
- Original experimental code in assemble/ and targeted tests in tests/. The independently maintained Stream kernel is not included.

The prototype uses a reported generic JOURNAL act and a retained artifact digest. Its profile, board and local SQLite persistence are lab-only. Request key, Stream act digest and artifact identity remain separate. Source attribution is not authenticated. A caller label is not an authorization mechanism. Stream acceptance is not proof of external truth.

## Important Stream findings

The adopted gen-spec-2 amendment is in Stream main (PR #145). The pinned reference pack kernel implements secondary handling, and four packaged secondary test methods were run successfully, including the loop over 32 positions. The pack also contains stale contradictory prose. These tests do not establish complete conformance.

A bounded-board probe with accepted genesis and anchor acts demonstrated the reference kernel refusing a reported record at the expired horizon (705), even though adopted §1.6 says record-only acts exit after clause 7 before time. The reference kernel accepts a bare digest value, while the adopted spec calls for an algorithm-tagged digest; the lab adapter states its loss rather than hiding it. Reconcile these issues and run discriminating vectors before relying on this path.

The preliminary Stream kernel audit is a separate effort and has not been merged into this branch. The Stream checkout used during this work was behind the remote and had unrelated local changes. Preserve that work and use a fresh, current worktree for any kernel change.

## Bonjour direction

Bonjour is the intended command-line front door for Babb's work and a reusable open-source product configurable by other organizations. It should have strong support for the integrated Babb tools without hard-coding Babb repositories or identities. Basic setup is intended to establish identity, use local Git and gh, and leave appropriate Stream imprints. A Git author, GitHub account, operating person or agent, and Stream principal are distinct identities that may be mapped but not equated automatically.

Use intent → capability → provider → outcome as a design starting point; exact command names are open. Git, GitHub, Stream and external effects can succeed or fail independently. Return their real individual outcomes and define reconciliation, especially after a lost response. Bonjour discovery or routing grants no Stream authority.

## Evidence and limitations

The Assemble lab was last run with 18/18 focused tests passing on the manifest-pinned reference kernel. The tests exercise exact originals, source attribution, local-process concurrency, retry conflicts, simulated pre-commit failure and known reference divergence. Repository checks validate documentation and imported-source integrity, not Stream conformance, live services or distributed systems. A sanitized [research tracking snapshot](../tracking/research-snapshot/README.md) is included for review. It omits local and private source locations and is not a second live task authority; the source workbook remains a generated view of the local CSVs.
