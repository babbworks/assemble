"""Reading a board's journal from the Writer."""
import base64
import hashlib
import json

from core.outcomes import Stop, refused, unknown

EXPORT_PATH = "/api/writer/export-assemble"


class JournalError(ValueError):
    pass


def typed(digest):
    return "sha256:" + digest.removeprefix("sha256:")


def parse_journal(text, start=0):
    """Verify COMMIT markers, sequence and act digests; return records.
    start is the sequence of the first line."""
    data = text.encode() if isinstance(text, str) else text
    if data and not data.endswith(b"\n"):
        raise JournalError("journal has an uncommitted or damaged tail")
    records = []
    for number, line in enumerate(data.splitlines(), start):
        try:
            body, marker, commit = line.rsplit(b"\t", 2)
        except ValueError:
            raise JournalError(f"malformed frame at sequence {number}")
        if marker != b"COMMIT" or \
                hashlib.sha256(body).hexdigest().encode() != commit:
            raise JournalError(f"commit marker mismatch at {number}")
        frame = json.loads(body)
        if frame.get("sequence") != number:
            raise JournalError(f"sequence mismatch at {number}")
        canonical = base64.b64decode(frame["act_base64"], validate=True)
        if hashlib.sha256(canonical).hexdigest() != frame["act_digest"]:
            raise JournalError(f"act digest mismatch at {number}")
        records.append({"position": number + 1,
                        "digest": "sha256:" + frame["act_digest"],
                        "act": json.loads(canonical),
                        "env": frame.get("envelope") or {}})
    return records


def genesis(records):
    """(owner, members, kinds) a board's opening records declare."""
    owner, members, kinds = None, set(), set()
    for rec in records:
        act = rec["act"]
        kind, data = act.get("kind"), act.get("data") or {}
        if kind in ("genesis", "initiate") and owner is None:  # root or child
            owner = data.get("owner") or rec["env"].get("principal")
            kinds |= set((data.get("units") or {}).keys())
        elif kind == "admit" and data.get("member"):
            members.add(data["member"])
        elif kind == "define_kind" and data.get("name"):
            kinds.add(data["name"])
    return owner, members, kinds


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


def _lines(text):
    """Frames as the verifier sees them: only a line feed ends one. (str
    splitting would also break at U+2028 and friends inside a record.)"""
    return [part + "\n" for part in text.split("\n")[:-1]] + \
        ([text.rsplit("\n", 1)[-1]] if not text.endswith("\n") and text else [])


def _newer(call, op, body, parse_records, held, last):
    """(all records, new lines, new records) built on the saved ones, or None
    when the saved ones cannot be built on."""
    start = len(held) - 1
    reply = _export(call, op, {**body, "from_sequence": start})
    # ask from the last record held: it must come back unchanged, and each
    # frame names the one before it
    lines = _lines(reply["acts_log"])
    if reply.get("from_sequence") != start or not lines or lines[0] != last:
        return None
    try:
        new = parse_records("".join(lines[1:]), len(held))
    except (ValueError, KeyError, TypeError, AttributeError):
        return None
    return None if len(new) != len(lines) - 1 else (held + new, lines[1:], new)


def _records(call, op, board, parse_records, viewer_envelope, store):
    body = {"board": board}
    if viewer_envelope is not None:
        # Private boards export only to the authenticated owner.
        body["viewer_envelope"] = viewer_envelope
    held, last = store.load(board) if store else ([], None)
    if held:
        newer = _newer(call, op, body, parse_records, held, last)
        if newer is not None:
            records, lines, new = newer
            store.append(board, len(held), lines, new)
            return records, None
        store.drop(board)
    text = _export(call, op, body)["acts_log"]
    records = parse_records(text, 0)
    if store:
        store.drop(board)
        lines = _lines(text)
        if len(lines) == len(records):
            store.append(board, 0, lines, records)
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
