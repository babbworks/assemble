> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../docs/IMPORT-POLICY.md).

# Cross-repository source archive builder

`scripts/public_source_export.py` builds a deterministic, local tar archive
from an exact Git commit selected by an external manifest. WORK owns this
reusable preparation tool; a repository's selection manifest stays separate so
the same implementation can screen MAKE, Mach, Autos, Workwarrior, WORK, or
another source tree without copying source history.

The command requires four explicit paths: source checkout, manifest, external
private-identifier policy, and new archive and report destinations. The
manifest pins a full 40-character commit and lists file roots, explicit files,
extensions, exclusions, and optional local identifier rules. The policy must
have at least one rule. Archive and report destinations must be new and outside
the source checkout; reports and candidate archives are owner-only files.

Before writing an archive, the builder reads only the selected committed Git
tree, excludes declared paths, refuses selected symlinks and binary/non-UTF-8
files, and scans selected paths and text against the common credential/path
patterns, manifest rules, and external private markers. This catches private
identifiers in filenames and directory names as well as file contents. Any
finding blocks the archive. The private report records paths, rule IDs, match
locations, counts and file hashes but never matched content. Standard output
contains only a summary. Input archive,
entry count, selected file count and selected content have fixed upper bounds:
256 MiB and 100,000 entries for the input archive, then 50,000 selected files
and 128 MiB of selected content.

Example, using a separately reviewed manifest and policy outside the source
checkout:

```sh
python3 /path/to/work/scripts/public_source_export.py \
  --source /path/to/source \
  --manifest /path/to/reviewed-manifest.json \
  --private-identifiers /path/to/private-identifiers.json \
  --output /path/outside/source/candidate.tar \
  --report /path/outside/source/candidate-report.json
```

This screens and archives one selected source tree. It does not scrub Git
history, determine whether a manifest is complete, decide whether selected code
is universal, or create a Git repository or remote. Each candidate still needs
file-level review and a separately approved repository/push action. Keep
historical records, service-data and user-specific fixtures out of the selected
manifest unless their inclusion is explicitly reviewed; a marker-clean archive
alone does not establish that test material is appropriate for release.
