> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# MAKE service v1

LEGACY-388 · 7 November 2026. MAKE now exposes a small, versioned JSON interface through an independently installed command. Other services can read native records and inspect a frozen Dispatch without importing MAKE's private Python modules or opening its record files directly.

Native records are read-only through this interface. `export` is the one write operation: it writes a bounded private plain-file projection and a verified artifact index to an `--out` directory that must sit outside the native store and outside the source repository. It never mutates native records. Capabilities says so explicitly (`native_read_only: true`, `writes: ["export"]`) instead of claiming the interface as a whole is read-only.

This is a local process boundary under the invoking OS user's authority. It is not an HTTP server, remote-authentication layer, worker executor or new native writer. No daemon, queue or extra database is installed. Source repository, installed code, external configuration, native records and retained artifacts have separate roles.

## Commands

The existing assembly command remains until the owner selects its replacement. The protocol name is independent of that executable name.

```sh
assembly service capabilities
assembly --root "$MAKE_RECORDS" service records --kind question --limit 25
assembly --root "$MAKE_RECORDS" service records --after Q-0001 --limit 25
assembly --root "$MAKE_RECORDS" service record Q-0001
assembly --root "$MAKE_RECORDS" service dispatch DP-0001
assembly --root "$MAKE_RECORDS" service export --out /tmp/make-export --allow-artifact-root /path/to/artifacts
```

Use actual native IDs and an existing absolute record root. Requests create no store or identity. Record reads require an explicitly configured store and refuse the repository-example fallback. Capabilities reads require no native store. Commands must be invoked as argument vectors, never shell fragments assembled from untrusted data.

Root precedence is global --root, Python caller's explicit root, MAKE_DATA_ROOT, legacy ASSEMBLY_ROOT, then the existing .assembly-record-root redirect. Ordinary legacy commands retain their repository fallback; service data reads do not. The installed redirect may point to external configuration. A missing store is an error, distinct from an empty initialized store. Reads never initialize either one.

## Envelope

Every completed service operation emits one JSON object on stdout:

```json
{"protocol":"make-service/v1","service":"make","operation":"record.get","ok":true,"result":{"record":{"id":"Q-0001"}}}
```

The example abbreviates the record. Successful reads retain the actual full native record, including original text, kind, issued ID, draft/review status, history and fields. The service does not reissue or reinterpret it. Operation names are capabilities, record.list, record.get, export and dispatch.inspect. Capabilities describes only these exposed operations; legacy native mutation commands remain separate. Export refuses to write into the native store, the source repository, or an undeclared artifact root, caps the projection (4,000 files / 128 MB), and writes atomically with a manifest (`make-export/v1`).

Errors retain the protocol/service/operation and return ok=false with error.code and error.message. Exit 0 means success; 1 means record not found; 2 means invalid request/configuration, unavailable/corrupt store or invalid frozen Dispatch. Standard argparse usage errors use exit 2/stderr rather than a service envelope. Operational messages avoid echoing raw storage exceptions.

Record lists accept a native kind, an optional native ID cursor and a limit of 1–1000 (default 100). IDs sort lexically; next_after is null when no further page exists. This is a bounded, per-record native read, not an atomic cross-record or pagination snapshot. Concurrent changes can affect later pages; a durable operator snapshot must record its own manifest/time.

Dispatch inspection delegates to pipeline.inspect_dispatch, including its existing artifact/hash checks. The nested native inspection protocol and approval meaning remain intact. It performs no execution, fact acceptance, Join review or publication.

## Service alignment

MAKE's first boundary is production coordination and its native control records. Research/GIS processors produce declared artifacts; Workwarrior records operational attempts/observations; Mach selects/runs machine tools; Join controls exact reviewed integration; target-domain services retain their own authoritative stores; Publish renders declared outputs. ABC owns company intentions/contracts. WORK supplies policy, and Autos supplies setup: neither becomes a parallel business-data writer.

The regional-news research and Join source were migrated from `example-organization/na-research` into `domains/regional_news/`, `services/news_researcher/` and `services/join/` in this repository. The Join package is installed independently; its runtime records and research data remain external. This Join implementation reviews and integrates research records. Industrial Atlas owns geospatial parcel matching, overlays and dossier artifacts; its GIS processor should emit declared, versioned artifacts rather than placing HeavyMap's product code or raw datasets in MAKE. A typed GIS adapter into Join has not been built. This service interface does not claim that migration complete. Mutation APIs and existing named approvals are unchanged.

## Verification

Thirteen focused service tests cover discovery without a store, explicit roots/legacy compatibility, bounded paging, original states, invalid identifiers/filters, missing versus unavailable data, no mutation router and reuse of native Dispatch integrity checks. Thirty existing CLI/draft/Dispatch-inspection tests also pass. Full suites were not repeated for this increment. Tests use isolated synthetic stores; native user data is not test fixtures.
