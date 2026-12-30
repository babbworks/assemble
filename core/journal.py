"""Reading a board's journal from the Writer."""
from core.outcomes import Stop, refused, unknown

EXPORT_PATH = "/api/writer/export-assemble"


def read_board(call, op, board, parse, viewer_envelope=None):
    """Return (folded, journal_text), or raise Stop with the outcome.

    parse turns journal text into an object with an .owner, and raises
    ValueError (or a data-shape error) when the journal does not verify.
    """
    body = {"board": board}
    if viewer_envelope is not None:
        # Private boards export only to the authenticated owner.
        body["viewer_envelope"] = viewer_envelope
    # The backend module lives with the provider; match its error by name so
    # core does not import a service.
    try:
        reply = call(EXPORT_PATH, body)
    except Exception as exc:
        if type(exc).__name__ != "BackendUnavailable":
            raise
        raise Stop(unknown(op, f"backend: {exc}"))
    if "_http_status" in reply:
        raise Stop(refused(op, "backend-access",
                           reply.get("error", "backend refused the read"),
                           rule=f"http-{reply['_http_status']}"))
    if "acts_log" not in reply:
        raise Stop(unknown(op, "backend export reply has no journal"))
    try:
        folded = parse(reply["acts_log"])
    except (ValueError, KeyError, TypeError, AttributeError) as exc:
        raise Stop(unknown(op, f"journal failed verification: {exc}"))
    if folded.owner is None:
        raise Stop(refused(op, "service", f"board {board!r} has no genesis",
                           rule="svc.board-unknown"))
    return folded, reply["acts_log"]
