# Service agreements

One page per service: what it offers, what it answers, how to retry and what it
leaves out. These describe the code as it is, not as proposed; the proposal for a
common form is in [SERVICE-AGREEMENT-DRAFT.md](../SERVICE-AGREEMENT-DRAFT.md).

- [Dispatch, returns and review](provider.md)
- [Publishing and filing](publishing.md)
- [Tracking](tracking.md)
- [Genero, the router](genero.md)
- [Records](records.md)
- [Jobs](jobs.md)
- [Money](money.md)
- [Sync](sync.md)
- [Preparation](preparation.md)
- [Register](register.md)
- [Report](report.md)

All run behind the one-shot provider process (`provider/provider.py`): one
`{path, body}` in, one receipt out. The Stream log is the authority. No service
grants authority; Stream judges membership and grants.

**Saved views** (optional, `ASSEMBLE_VIEW_DIR`): records already read and checked
are kept in SQLite, readable by the owner of the files only. Every read still asks
the Writer, which decides who may see the board; state is folded from the records
each time. Deleting the directory is always safe. A Stream that cannot send a
journal from a given sequence is read in full.
