"""Records service: create, name and merge the things work is about."""
from core.identity import verify_record
from core.ids import origin_id
from core.journal import parse_journal, read_board
from core.outcomes import Stop, refused, unknown
from core.submit import has_own_act, lookup, settle
from core.views import store_from_env
from records.fold import ACTIONS, BRIDGE, Things

KINDS = ("company", "customer", "place", "person", "device", "project")
ACT_KIND = "record"
MAX_NAME_BYTES = 200
COMMON = {"board", "viewer_envelope"}
WRITE = COMMON | {"principal", "request_key", "identity", "declare_kinds"}
FIELDS = {  # action -> (required, optional)
    "create": ({"kind", "name"}, {"origin", "signature"}),
    "pair": ({"thing", "holder", "public_key"}, set()),
    "unpair": ({"pairing", "last_counter"}, set()),
    "rename": ({"thing", "name"}, set()),
    "alias": ({"thing", "name"}, set()),
    "same": ({"thing", "into"}, set()),
    "unsame": ({"same"}, set()),
    "list": (set(), {"kind"}),
    "get": ({"thing"}, set()),
}
ROUTES = {f"/api/records/{action}": action for action in FIELDS}


def _refuse(op, rule, reason):
    raise Stop(refused(op, "service", reason, rule=rule))


def _load(call, op, body):
    folded, _ = read_board(call, op, body["board"], parse_journal, Things,
                           body.get("viewer_envelope"), store_from_env())
    return folded


def _check_fields(op, action, body):
    required, optional = FIELDS[action]
    allowed = required | optional | (WRITE if action in ACTIONS else COMMON)
    needed = required | {"board"} | (
        {"principal", "request_key"} if action in ACTIONS else set())
    if set(body) - allowed:
        _refuse(op, "records.field-undeclared",
                f"undeclared fields {sorted(set(body) - allowed)}")
    for name in sorted(needed):
        if body.get(name) in (None, ""):
            _refuse(op, "records.field-missing", f"{name} is required")


def _name(op, body):
    name = body["name"].strip() if isinstance(body["name"], str) else ""
    if not name or len(name.encode()) > MAX_NAME_BYTES:
        _refuse(op, "records.name",
                f"a name is 1 to {MAX_NAME_BYTES} bytes of text")
    return name


def _known(op, things, ident):
    if ident not in things.things:
        _refuse(op, "records.thing-unknown", f"no thing {ident}")
    return things.things[ident]


def _plan(op, action, things, body):
    """(text, cites, data, check) for the act this request would write."""
    if action == "create":
        if body["kind"] not in KINDS:
            _refuse(op, "records.kind-unknown", f"kinds are {list(KINDS)}")
        name, data = _name(op, body), {"kind": body["kind"]}
        ident = None
        if body.get("origin") is not None:
            try:
                ident = origin_id(body["origin"])
            except ValueError as exc:
                _refuse(op, "records.origin", str(exc))
            data["origin"] = body["origin"]
        if body.get("signature") is not None:
            data["signature"] = body["signature"]

        def check():
            if "signature" in data:
                pairing = ident and things.pairing_for(data["origin"])
                if not pairing or not verify_record(
                        things.pairings[pairing]["public_key"],
                        data["origin"], data["signature"]):
                    _refuse(op, "records.signature",
                            "not signed by a device paired for this record")
            if ident in things.things:
                _refuse(op, "records.already-recorded",
                        f"that device record is already {ident}")
        return name, [], data, check
    if action == "unsame":
        return "not the same", [body["same"]], {}, lambda: (
            body["same"] in things.links or
            _refuse(op, "records.not-joined", "no such joining in force"))
    if action == "unpair":
        if type(body["last_counter"]) is not int or body["last_counter"] < 0:
            _refuse(op, "records.pairing",
                    "last_counter is the last record still accepted")

        def check():
            held = things.pairings.get(body["pairing"])
            if held is None or held["last_counter"] is not None:
                _refuse(op, "records.pairing", "no such pairing in force")
        return ("unpair", [body["pairing"]],
                {"pairing": body["pairing"],
                 "last_counter": body["last_counter"]}, check)
    thing = _known(op, things, body["thing"])
    if action == "pair":
        holder = _known(op, things, body["holder"])
        key = body["public_key"]
        if thing["kind"] != "device" or holder["kind"] != "person" or \
                not isinstance(key, str) or len(key) != 64 or \
                any(c not in "0123456789abcdef" for c in key):
            _refuse(op, "records.pairing",
                    "pair a device with a person, giving its public key")
        return ("paired", [thing["created"], holder["created"]],
                {"thing": body["thing"], "holder": body["holder"],
                 "public_key": key}, lambda: None)
    if action in ("rename", "alias"):
        return (_name(op, body), [thing["created"]],
                {"thing": body["thing"]}, lambda: None)
    into = _known(op, things, body["into"])

    def check():
        if things.root(body["thing"]) == things.root(body["into"]):
            _refuse(op, "records.same-loop", "they are already the same")
    return ("same as", [thing["created"], into["created"]],
            {"thing": body["thing"], "into": body["into"]}, check)


def _envelope(op, action, body, key, text, cites, data):
    bridge = BRIDGE.format(action)
    principal, board = body["principal"], body["board"]
    act = {"kind": "act", "c": 74, "phase": "instant", "stratum": "reported",
           "s": principal, "o": board, "k": ACT_KIND, "src": "records",
           "m": {"type": "text", "value": text},
           "cites": [c.removeprefix("sha256:") for c in cites],
           "data": {"kernel": {"record": data},
                    "bridge": {"assemble": {"operation": op,
                                            "bridge": bridge}},
                    "provenance": {"source": "records"}}}
    env = {"request_key": key, "board": board, "principal": principal,
           "recorder": principal, "operator_stance": "operator",
           "scope_pin": {"board": board, "service": "records"},
           "bridge": {"id": bridge}, "facets": {}, "act": act}
    if body.get("identity") is not None:
        env["identity"] = body["identity"]
    return env


def _declare(call, op, things, body):
    if ACT_KIND in things.kinds or not body.get("declare_kinds"):
        return
    owner, board = things.owner, body["board"]
    env = {"request_key": f"assemble-declare-{ACT_KIND}", "board": board,
           "principal": owner, "recorder": owner,
           "operator_stance": "operator",
           "scope_pin": {"board": board, "service": "records"},
           "bridge": {"id": "bridge/assemble-declare/1"}, "facets": {},
           "act": {"kind": "define_kind", "c": 18, "data": {
               "kernel": {"name": ACT_KIND, "unit": "assertion",
                          "axes": None},
               "bridge": {}, "provenance": {"source": "assemble"}}}}
    result = settle(call, board, env, "declare")
    if result["status"] != "accepted":
        raise Stop({**result, "operation": op})


def _write(call, op, action, body):
    things = _load(call, op, body)
    if body["principal"] != things.owner:
        _refuse(op, "records.not-owner", "only the board owner records things")
    text, cites, data, check = _plan(op, action, things, body)
    key = f"records-{action}:local:{body['request_key']}:act"
    # the key keeps two identical entries, or a repeated rename, distinct acts
    env = _envelope(op, action, body, key, text, cites, {**data, "key": key})
    state, prior = lookup(call, body["board"], env, "act")
    if state in ("settled", "conflict"):
        main = prior
    else:
        # an exact repeat must not be judged against its own act
        if not has_own_act(things, env):
            check()
        _declare(call, op, things, body)
        main = settle(call, body["board"], env, "act")
    result = {"status": main["status"], "operation": op, "act": main,
              "board": body["board"], "request_key": body["request_key"]}
    if main["status"] != "accepted":
        result.update(rule=main.get("rule"), reason=main.get("reason"))
    elif action == "create":
        result["thing"] = origin_id(body["origin"]) if body.get("origin") \
            else main["act_digest"]
    return result


def route(path, body, call):
    action = ROUTES[path]
    op = "records." + action
    if not isinstance(body, dict):
        return refused(op, "service", "request body must be an object",
                       rule="records.field-missing")
    try:
        _check_fields(op, action, body)
        if action in ACTIONS:
            return _write(call, op, action, body)
        things = _load(call, op, body)
        if action == "list":
            return {"status": "read", "operation": op,
                    "items": things.views(body.get("kind"))}
        _known(op, things, body["thing"])
        item = things.view(body["thing"])
        held = things.things[item["id"]]
        # checked again here, so reading one thing does not rest on the writer
        item["proven"] = bool(held["signed_by"]) and verify_record(
            things.pairings[held["signed_by"]]["public_key"],
            held["origin"], held["signature"])
        return {"status": "read", "operation": op, "item": item}
    except Stop as stop:
        return stop.outcome
    except Exception as exc:
        if type(exc).__name__ != "BackendUnavailable":
            raise
        return unknown(op, f"backend: {exc}")
