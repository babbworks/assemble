"""The shape every record-writing service shares: check the request, fold the
board, plan one act, submit it so that a retry is safe."""
from core.journal import parse_journal, read_board
from core.outcomes import Stop, refused, unknown
from core.submit import has_own_act, lookup, settle
from core.views import store_from_env

COMMON = {"board", "viewer_envelope"}
WRITE = COMMON | {"principal", "request_key", "identity", "declare_kinds"}


class Service:
    name = act_kind = None
    actions = ()      # names that write
    fields = {}       # action -> (required, optional)
    state = None      # class folded from the board's records

    def __init__(self, call):
        self.call = call

    # -- hooks ---------------------------------------------------------
    def authorize(self, op, action, state, body):
        if body["principal"] != state.owner:
            self.refuse(op, "not-owner", "only the board owner records this")

    def plan(self, op, action, state, body):
        """(text, cited digests, data, check) for the act to write."""
        raise NotImplementedError

    def result(self, action, state, body, main, data):
        return {}

    def read(self, op, action, state, body):
        raise NotImplementedError

    # -- shared --------------------------------------------------------
    def refuse(self, op, rule, reason):
        raise Stop(refused(op, "service", reason,
                           rule=f"{self.name}.{rule}"))

    def load(self, op, body):
        state, _ = read_board(self.call, op, body["board"], parse_journal,
                              self.state, body.get("viewer_envelope"),
                              store_from_env())
        return state

    def check_fields(self, op, action, body):
        required, optional = self.fields[action]
        writes = action in self.actions
        allowed = required | optional | (WRITE if writes else COMMON)
        needed = required | {"board"} | (
            {"principal", "request_key"} if writes else set())
        if set(body) - allowed:
            self.refuse(op, "field-undeclared",
                        f"undeclared fields {sorted(set(body) - allowed)}")
        for name in sorted(needed):
            if body.get(name) in (None, "", []):
                self.refuse(op, "field-missing", f"{name} is required")

    def envelope(self, op, action, body, key, text, cites, data):
        bridge = f"bridge/{self.name}-{action}/1"
        principal, board = body["principal"], body["board"]
        act = {"kind": "act", "c": 74, "phase": "instant",
               "stratum": "reported", "s": principal, "o": board,
               "k": self.act_kind, "src": self.name,
               "m": {"type": "text", "value": text},
               "cites": [c.removeprefix("sha256:") for c in cites],
               "data": {"kernel": {self.act_kind: data},
                        "bridge": {"assemble": {"operation": op,
                                                "bridge": bridge}},
                        "provenance": {"source": self.name}}}
        env = {"request_key": key, "board": board, "principal": principal,
               "recorder": principal, "operator_stance": "operator",
               "scope_pin": {"board": board, "service": self.name},
               "bridge": {"id": bridge}, "facets": {}, "act": act}
        if body.get("identity") is not None:
            env["identity"] = body["identity"]
        return env

    def declare(self, op, state, body):
        if self.act_kind in state.kinds or not body.get("declare_kinds"):
            return
        owner, board = state.owner, body["board"]
        env = {"request_key": f"assemble-declare-{self.act_kind}",
               "board": board, "principal": owner, "recorder": owner,
               "operator_stance": "operator",
               "scope_pin": {"board": board, "service": self.name},
               "bridge": {"id": "bridge/assemble-declare/1"}, "facets": {},
               "act": {"kind": "define_kind", "c": 18, "data": {
                   "kernel": {"name": self.act_kind, "unit": "assertion",
                              "axes": None},
                   "bridge": {}, "provenance": {"source": "assemble"}}}}
        result = settle(self.call, board, env, "declare")
        if result["status"] != "accepted":
            raise Stop({**result, "operation": op})

    def write(self, op, action, body):
        state = self.load(op, body)
        self.authorize(op, action, state, body)
        text, cites, data, check = self.plan(op, action, state, body)
        key = f"{self.name}-{action}:local:{body['request_key']}:act"
        # the key keeps two identical entries, or a repeated change, distinct
        env = self.envelope(op, action, body, key, text, cites,
                            {**data, "key": key})
        outcome, prior = lookup(self.call, body["board"], env, "act")
        if outcome in ("settled", "conflict"):
            main = prior
        else:
            # an exact repeat must not be judged against its own act
            if not has_own_act(state, env):
                if state.closed:
                    self.refuse(op, "board-closed", "this board was replaced "
                                f"by {state.closed}")
                check()
            self.declare(op, state, body)
            main = settle(self.call, body["board"], env, "act")
        result = {"status": main["status"], "operation": op, "act": main,
                  "board": body["board"], "request_key": body["request_key"]}
        if main["status"] != "accepted":
            result.update(rule=main.get("rule"), reason=main.get("reason"))
        else:
            result.update(self.result(action, state, body, main, data))
        return result

    def run(self, action, body):
        if action in self.actions:
            return self.write(f"{self.name}.{action}", action, body)
        op = f"{self.name}.{action}"
        return self.read(op, action, self.load(op, body), body)

    def route(self, action, body):
        op = f"{self.name}.{action}"
        if not isinstance(body, dict):
            return refused(op, "service", "request body must be an object",
                           rule=f"{self.name}.field-missing")
        try:
            self.check_fields(op, action, body)
            return self.run(action, body)
        except Stop as stop:
            return stop.outcome
        except Exception as exc:
            if type(exc).__name__ != "BackendUnavailable":
                raise
            return unknown(op, f"backend: {exc}")
