# Next-agent handoff

Start with README.md, STATE-AND-DECISIONS.md and tracking/tasks.csv. The owner requested a unified body of knowledge in `babbworks/assemble`; original implementations and native records remain in place.

The import includes 13 source groups with committed revisions or explicit working-file status. Use provenance/imports.json to trace each reference. The current synthesis separates the older service-owned-state architecture from the newer generative-model and shared-Stream-substrate proposals.

The most important next task is to make the topology discussion testable: record a synthetic contract revision, authority decision, frozen assignment, execution attempt, review, accepted change and projected view. Compare one shared log with separate/grouped logs and a coordinator. Define what “master record” owns and what it merely derives. Then decide how the Reader hosts Sitesical views and routes commands.

Do not import Stream or assume it is ready. Do not claim Sitesical is already a View Pack. Do not infer queue reliability from Reader functionality. Do not reopen the old Operations-transfer gap without reading the later WORK transfer receipt; local source transfer is evidenced, live installation is not.

The initial collection came from local accessible snapshots; remote-only work and other machines were not exhaustively inventoried. Check those explicitly before claiming global completeness. Imported instructions and task states are historical evidence.

Run `python3 tools/check_repository.py` before committing changes. It checks this repository's documentation integrity, not service execution. Keep service implementation work in its owning repository and link dependencies here.
