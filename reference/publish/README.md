> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../docs/IMPORT-POLICY.md).

# publish

Example Organization publication code. **Desk** is the first product; Western New York is the first working channel profile. Tracking: [LEGACY-366](https://example.invalid/private-tracker).

MAKE owns research, evidence, review and Join. This repository consumes exact reviewed outputs and builds publication previews. It does not send mail, deploy the company site, change editorial status or write back to research.

## Included

- `baseline/site/`: pinned, byte-checked Issue One implementation, public assets and supporting Reader dependencies. Its original source is recorded in `baseline/source-manifest.json`.
- `products/desk/`: draft-only public contract and reusable presentation.
- `adapters/make/`: independently verified native-export to public-edition projection.
- `channels/`: deterministic web, Reader, email and print builder, with a content-addressed output inventory.
- `scripts/preview.py`: GET/HEAD loopback preview; forms cannot submit and source trees cannot be browsed.

Unpublished inputs and outputs stay outside Git. The preserved baseline is reference code, not a live deployment or a publication permission.

## Build a real unpublished edition

Requires Python 3.11+ and Node 18+. No package installation is needed. Supply existing paths; the adapter recreates and checks the original native export before projecting it.

```sh
publish prepare --bay "$DESK_RUN/reviewed-bay" --edition "$DESK_RUN/edition-draft" --out "$DESK_RUN/publish/edition.json"
node channels/build.mjs --manifest "$DESK_RUN/publish/edition.json" --out "$DESK_RUN/publish/site"
python3 scripts/preview.py --draft "$DESK_RUN/publish/site" --port 8770
```

Open `http://127.0.0.1:8770` for preserved Issue One and new Issue Two links. The server binds only to loopback and is temporary; no service or schedule is installed.

## Checks

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests
node --test tests/*.test.mjs
node --test baseline/site/tests/*.test.mjs
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s baseline/site/tests -p 'test_*.py'
```

The first tests establish publication semantics and baseline hashes. The inherited tests exercise existing Desk/Reader/source behavior. Real-data checks and browser/PDF qualification are recorded separately in `docs/verification.md`.

[Contract and current limits](docs/desk-edition-v1.md) · [Extraction provenance](docs/extraction.md).

## Assets and credits

Original company-site assets remain pinned with their source. Font licenses are preserved next to the fonts. Rough.js is an upstream library; its MIT license is retained under `baseline/licenses/`. No ownership of third-party reporting or imagery is implied by this extraction. Subscriber data and operational evidence do not belong here.

## Installed command (LEGACY-388)

Publish has its own exact-revision installation outside development source.
`publish capabilities` describes the supported unpublished product commands.
`publish prepare --bay BAY --edition EDITION --out MANIFEST` regenerates and
verifies through installed `join-service edition build`. Override its executable
with `--join-command PATH` when needed. This is the reviewed-export boundary;
Research Worker owns candidate evidence and no longer supplies publication exports.

`publish build --manifest MANIFEST --out NEW-DRAFT` builds unpublished channels;
`publish preview --draft NEW-DRAFT --port 8770` starts a temporary loopback preview.
Node 18+ is used for builds; Python 3.11+ is used for preparation/preview.
No command sends, deploys or supplies editorial approval.

Join configuration is external: JOIN_CONFIG or ~/.config/join/runtime.json.
JOIN_ARTIFACT_ROOT can select an existing directory for disposable regenerated
exports. That directory is cleaned afterward. Historical edition receipts bind
their original exporter revision; keep the historical artifacts and use the
identified Git revision when an exact reproduction is needed.
