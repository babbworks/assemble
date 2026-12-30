"""Reading a board's journal from the Writer."""
from core.outcomes import Stop, refused, unknown

EXPORT_PATH = "/api/writer/export-assemble"


def _export(call, op, body):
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
    return reply


def _records(call, op, board, parse_records, viewer_envelope, store):
    body = {"board": board}
    if viewer_envelope is not None:
        # Private boards export only to the authenticated owner.
        body["viewer_envelope"] = viewer_envelope
    held, last = store.load(board) if store else ([], None)
    if held:
        # ask from the last record held: it must come back unchanged, and
        # each frame names the one before it
        start = len(held) - 1
        reply = _export(call, op, {**body, "from_sequence": start})
        lines = reply["acts_log"].splitlines(True)
        if reply.get("from_sequence") == start:
            if lines and lines[0] == last:
                new = parse_records("".join(lines[1:]), len(held))
                store.append(board, len(held), lines[1:], new)
                return held + new, None
            store.drop(board)
            reply = _export(call, op, body)
        elif reply.get("from_sequence"):
            store.drop(board)
            reply = _export(call, op, body)
    else:
        reply = _export(call, op, body)
    text = reply["acts_log"]
    records = parse_records(text, 0)
    if store:
        store.drop(board)
        store.append(board, 0, text.splitlines(True), records)
    return records, text


def read_board(call, op, board, parse_records, build, viewer_envelope=None,
               store=None):
    """Return (folded, journal_text), or raise Stop with the outcome.

    parse_records(text, start) verifies journal lines from a sequence and
    returns records, raising ValueError or a data-shape error when they do
    not verify. build(records) returns an object with an .owner. journal_text
    is None when saved records were used.
    """
    try:
        records, text = _records(call, op, board, parse_records,
                                 viewer_envelope, store)
        folded = build(records)
    except (ValueError, KeyError, TypeError, AttributeError) as exc:
        raise Stop(unknown(op, f"journal failed verification: {exc}"))
    if folded.owner is None:
        raise Stop(refused(op, "service", f"board {board!r} has no genesis",
                           rule="svc.board-unknown"))
    return folded, text
