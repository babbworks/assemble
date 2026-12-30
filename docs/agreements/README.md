# Service agreements

One page per service: what it offers, what it answers, how to retry and what it
leaves out. These describe the code as it is, not as proposed; the proposal for a
common form is in [SERVICE-AGREEMENT-DRAFT.md](../SERVICE-AGREEMENT-DRAFT.md).

- [Dispatch, returns and review](provider.md)
- [Publishing and filing](publishing.md)
- [Tracking](tracking.md)
- [Genero routing](genero.md)

All run behind the one-shot provider process (`provider/provider.py`): one
`{path, body}` in, one receipt out. The Stream log is the authority. No service
grants authority; Stream judges membership and grants.
