"""Dispatch / Returns / Review service layer behind the Bonjour provider.

Compiles seven operations into Stream acts through the Writer backend
(see docs/bridges/). The Stream log is authority: every list is a fold
of the Writer's export journal, nothing here stores state. Every act is
judged and journalled separately by the Writer; this layer adds only
rules the kernel cannot judge (reported acts are record-only) and says
which layer refused.
"""
import hashlib
import json
import os
import pathlib
import re
import tempfile

import fold as foldmod
from backend import BackendUnavailable

NAMED_AGENTS = ("claude", "codex", "muse")
KINDS = ("dispatch", "return", "review", "join")
FACET_KIND = "facet-assertion"
FACET_BRIDGE = "bridge/assemble-facet/1"
MAX_INLINE_BYTES = 1024
DIGEST_RE = re.compile(r"^sha256:[0-9a-f]{64}$")
BOARD_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
CORE_RE = re.compile(r"^[a-z][a-z0-9]*([-_][a-z0-9]+)*$")
TOKEN_RE = CORE_RE

# operation -> (service facet, default topic, bridge id, src, coordinate,
#               stratum, kind)
OPS = {
    "dispatch.assign": ("dispatch", "dispatch", foldmod.B_ASSIGN,
                        "assemble-dispatch", 124, "reported", "dispatch"),
    "returns.submit": ("returns", "dispatch", foldmod.B_RETURN,
                       "assemble-return", 74, "reported", "return"),
    "review.accept": ("review", "review", foldmod.B_ACCEPT,
                      None, 42, "enacted", "review"),
    "review.refuse": ("review", "review", foldmod.B_REFUSE,
                      None, 11, "enacted", "review"),
    "review.join": ("review", "review", foldmod.B_JOIN,
                    None, 10, "enacted", "join"),
}
COMMON = ("board", "request_key", "ingress", "identity", "topic",
          "sensitivity", "plan", "viewer_envelope")
FIELDS = {
    "dispatch.assign": (("capture_digest", "agent", "principal"),
                        ("declare_kinds",)),
    "returns.submit": (("dispatch_digest", "agent", "text"), ()),
    "review.accept": (("return_digest", "reason", "principal"),
                      ("declare_kinds",)),
    "review.refuse": (("return_digest", "reason", "principal"),
                      ("declare_kinds",)),
    "review.join": (("return_digest", "review_digest", "reason",
                     "principal"), ("declare_kinds",)),
}
LIST_FIELDS = {
    "dispatch.list": ("board", "digest", "agent", "status", "topic",
                      "sensitivity", "viewer_envelope"),
    "returns.list": ("board", "digest", "dispatch_digest", "agent",
                     "status", "topic", "sensitivity", "viewer_envelope"),
}


class Stop(Exception):
    """Carries a finished outcome out of validation code."""

    def __init__(self, outcome):
        self.outcome = outcome


# -- helpers --------------------------------------------------------------
def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode()


def tagged_digest(data):
    return "sha256:" + hashlib.sha256(data).hexdigest()


def refused(op, layer, reason, rule=None, code=None, **extra):
    return {"status": "refused", "operation": op, "layer": layer,
            "code": code, "rule": rule, "reason": reason, **extra}


def unknown(op, reason, **extra):
    return {"status": "unknown", "operation": op, "reason": reason,
            "reconcile": "retry with the same request_key; the log is "
                         "consulted before anything is submitted again",
            **extra}


class LocalCas:
    """Content-addressed text store sharing the Writer's on-disk layout
    (<workspace>/.writer/cas/<hex>). Local-only stand-in until Stream
    exposes a CAS endpoint; bytes are verified on every read."""

    def __init__(self, workspace):
        self.root = pathlib.Path(workspace) / ".writer" / "cas"

    def _path(self, digest):
        if not DIGEST_RE.match(digest):
            raise ValueError("material digest must be sha256:<64 hex>")
        return self.root / digest[7:]

    def put(self, data):
        digest = tagged_digest(data)
        if self.status(digest) == "present-verified":
            return digest
        self.root.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(dir=self.root, prefix=".tmp-")
        try:
            with os.fdopen(fd, "wb") as f:
                f.write(data)
                f.flush()
                os.fsync(f.fileno())
            os.chmod(tmp, 0o600)
            os.replace(tmp, self._path(digest))
        finally:
            if os.path.exists(tmp):
                os.unlink(tmp)
        return digest

    def status(self, digest):
        p = self._path(digest)
        if not p.exists():
            return "missing"
        return ("present-verified" if tagged_digest(p.read_bytes()) == digest
                else "corrupt")

    def get(self, digest):
        if self.status(digest) != "present-verified":
            raise ValueError(f"material {self.status(digest)}")
        return self._path(digest).read_bytes()


def cas_from_env():
    ws = os.environ.get("ASSEMBLE_WRITER_WORKSPACE")
    return LocalCas(ws) if ws else None


# -- request validation ---------------------------------------------------
def check_fields(op, body, required, optional):
    allowed = set(required) | set(optional)
    unknown_fields = sorted(set(body) - allowed)
    if unknown_fields:
        raise Stop(refused(op, "service",
                           f"undeclared request fields {unknown_fields}",
                           rule="svc.field-undeclared"))
    for name in required:
        if not isinstance(body.get(name), str) or not body[name]:
            raise Stop(refused(op, "service", f"{name} is required",
                               rule="svc.field-missing"))
    if "viewer_envelope" in body and not isinstance(
            body["viewer_envelope"], dict):
        raise Stop(refused(op, "service",
                           "viewer_envelope must be an object",
                           rule="svc.field-invalid"))
    for name in ("declare_kinds", "plan"):
        if name in body and not isinstance(body[name], bool):
            raise Stop(refused(op, "service", f"{name} must be true/false",
                               rule="svc.field-invalid"))
    for name in ("principal", "topic", "sensitivity", "digest", "agent",
                 "status", "dispatch_digest", "ingress"):
        if name in body and not isinstance(body[name], str):
            raise Stop(refused(op, "service", f"{name} must be text",
                               rule="svc.field-invalid"))
    board = body.get("board")
    if not isinstance(board, str) or not BOARD_RE.match(board) \
            or ".." in board:
        raise Stop(refused(op, "service", "board name is missing or invalid",
                           rule="svc.board-invalid"))


def check_digest(op, body, *names):
    for name in names:
        value = body.get(name)
        if value is not None and not DIGEST_RE.match(value):
            raise Stop(refused(
                op, "bridge-census",
                f"{name} must be exactly sha256:<64 lowercase hex> "
                "(DIGEST-01); bare or uppercase refuses",
                rule="DIGEST-01", code=710))


def load_board(call, op, board, viewer_envelope=None):
    body = {"board": board}
    if viewer_envelope is not None:
        # Private boards export only to authenticated owner (viewer
        # authorization); caller presents signed viewer_envelope.
        body["viewer_envelope"] = viewer_envelope
    try:
        reply = call("/api/writer/export-assemble", body)
    except BackendUnavailable as exc:
        raise Stop(unknown(op, f"backend: {exc}"))
    if "_http_status" in reply:
        raise Stop(refused(op, "backend-access",
                           reply.get("error", "backend refused the read"),
                           rule=f"http-{reply['_http_status']}"))
    if "acts_log" not in reply:
        raise Stop(unknown(op, "backend export reply has no journal"))
    try:
        folded = foldmod.load(reply["acts_log"])
    except (foldmod.JournalError, ValueError, KeyError, TypeError,
            AttributeError) as exc:
        raise Stop(unknown(op, f"journal failed verification: {exc}"))
    if folded.owner is None:
        raise Stop(refused(op, "service", f"board {board!r} has no genesis",
                           rule="svc.board-unknown"))
    return folded, reply["acts_log"]


def vocab(call, op):
    try:
        reply = call("/api/registry/list", {})
    except BackendUnavailable as exc:
        raise Stop(unknown(op, f"backend: {exc}"))
    if "_http_status" in reply:
        raise Stop(refused(op, "backend-access",
                           reply.get("error", "backend refused the read"),
                           rule=f"http-{reply['_http_status']}"))
    return {name: set(v.get("values") or [])
            for name, v in (reply.get("facet_vocabularies") or {}).items()}


def resolve_facets(op, body, call):
    service, default_topic = OPS[op][0], OPS[op][1]
    facets = {"topic": body.get("topic", default_topic), "service": service,
              "sensitivity": body.get("sensitivity", "private")}
    declared = vocab(call, op)
    for name, value in facets.items():
        if value not in declared.get(name, set()):
            raise Stop(refused(
                op, "service",
                f"{name}={value!r} is not in the declared vocabulary",
                rule="svc.facet-undeclared"))
    return facets


# -- act construction -----------------------------------------------------
def bridge_bucket(op):
    return {"assemble": {"operation": op, "bridge": OPS[op][2]}}


def build_act(op, principal, board, cites, m, extra_roles=None):
    service, _, bridge, src, c, stratum, kind = OPS[op]
    act = {"kind": "act", "c": c, "phase": "instant", "stratum": stratum,
           "s": principal, "o": board, "k": kind, "m": m,
           "cites": [typed.removeprefix("sha256:") for typed in cites],
           "data": {"kernel": {}, "bridge": bridge_bucket(op),
                    "provenance": {"source": src or "assemble-review"}}}
    if src:
        act["src"] = src
    act.update(extra_roles or {})
    return act


def envelope(op, board, principal, writer_key, act, facets, identity=None,
             material=None):
    env = {"request_key": writer_key, "board": board,
           "principal": principal, "recorder": principal,
           "operator_stance": "operator",
           "scope_pin": {"board": board, "service": OPS[op][0]},
           "bridge": {"id": OPS[op][2]}, "facets": facets, "act": act}
    if identity is not None:
        env["identity"] = identity
    if material:
        env["material"] = [material]
    return env


def facet_act(board, principal, target, facet, value):
    return {"kind": "act", "c": 74, "phase": "instant",
            "stratum": "reported", "s": target, "o": board,
            "k": FACET_KIND,
            "m": {"type": "text", "value": f"{facet}={value}"},
            "src": "facet-assertion",
            "cites": [target.removeprefix("sha256:")],
            "data": {"kernel": {"facet_assertion": {
                "target_digest": target, "facet": facet, "value": value}},
                "bridge": {"assemble": {"bridge": FACET_BRIDGE}},
                "provenance": {"source": "facet"}}}


# -- settling one act -----------------------------------------------------
def outcome_from_receipt(r, subkey, replayed=False):
    status = r.get("status")
    out = {"subkey": subkey, "status": status,
           "writer_request_key": r.get("request_key"),
           "position": r.get("position"), "act_digest": r.get("act_digest"),
           "authentication": r.get("authentication"),
           "replayed": replayed}
    if status == "refused":
        out.update(layer="kernel" if r.get("code") is not None
                   else "writer-census",
                   code=r.get("code"), reason=r.get("reason"))
    elif status == "unknown":
        out["reason"] = r.get("reason")
    return out


def lookup(call, board, env, subkey):
    """Receipt lookup by request key; never submits. Returns
    (state, outcome): none | settled | conflict | unknown-prior |
    unreachable."""
    key, fingerprint = env["request_key"], tagged_digest(canonical(env))
    try:
        prior = (call("/api/writer/receipt",
                      {"board": board, "request_key": key}) or {}
                 ).get("receipt")
    except BackendUnavailable as exc:
        return "unreachable", {"subkey": subkey, "status": "unknown",
                               "writer_request_key": key,
                               "reason": f"backend: {exc}"}
    if isinstance(prior, dict) and "_http_status" in prior:
        # Private receipt gated by viewer authorization: exact retry
        # submit returns prior receipt, changed envelope conflicts
        # at Writer census. Never treat gated as absent-and-new
        # beyond that submit resolution.
        return "none", None
    if not prior:
        return "none", None
    if prior.get("envelope_digest") not in (None, fingerprint):
        return "conflict", {
            "subkey": subkey, "status": "refused", "layer": "writer-census",
            "rule": "conflict", "code": None, "writer_request_key": key,
            "reason": "request key was used with a different payload; "
                      "nothing written"}
    if prior.get("status") in ("accepted", "refused"):
        return "settled", outcome_from_receipt(prior, subkey, replayed=True)
    return "unknown-prior", None


def settle(call, board, env, subkey):
    """Replay-first; an unknown is never auto-retried here. A prior
    unknown receipt is resolved by the Writer against the log when the
    same envelope is confirmed again (the caller's retry)."""
    key = env["request_key"]
    state, found = lookup(call, board, env, subkey)
    if state != "none" and state != "unknown-prior":
        return found
    for _ in range(3):
        try:
            reply = call("/api/writer/submit", {"envelope": env})
        except BackendUnavailable as exc:
            return {"subkey": subkey, "status": "unknown",
                    "writer_request_key": key,
                    "reason": f"backend: {exc}"}
        if "_http_status" in reply:
            error = reply.get("error", "")
            census = reply["_http_status"] == 400 and reply.get("census")
            return {"subkey": subkey, "status": "refused",
                    "layer": "writer-census" if census else "backend-access",
                    "rule": "conflict" if "different envelope" in error
                    else ("census" if census
                          else f"http-{reply['_http_status']}"),
                    "code": None, "writer_request_key": key,
                    "reason": error}
        if reply.get("status") != "stale":  # stale = nothing written
            return outcome_from_receipt(reply, subkey)
    return {"subkey": subkey, "status": "unknown",
            "writer_request_key": key,
            "reason": "writer log kept moving; nothing confirmed written"}


def declare_missing(call, op, board, owner, folded, identity=None):
    """Owner-only, explicit: one define_kind c18 per missing kind."""
    out = []
    for kind in KINDS + (FACET_KIND,):
        if kind in folded.kinds:
            continue
        act = {"kind": "define_kind", "c": 18,
               "data": {"kernel": {"name": kind, "unit": "assertion",
                                   "axes": None},
                        "bridge": {}, "provenance": {"source": "assemble"}}}
        env = {"request_key": f"assemble-declare-{kind}", "board": board,
               "principal": owner, "recorder": owner,
               "operator_stance": "operator",
               "scope_pin": {"board": board, "service": OPS[op][0]},
               "bridge": {"id": "bridge/assemble-declare/1"},
               "facets": {}, "act": act}
        out.append({"kind": kind, **settle(call, board, env,
                                           f"declare:{kind}")})
    return out


# -- the write pipeline ---------------------------------------------------
def write(op, body, call, cas, plan):
    """plan(folded, body, principal_default) -> dict with principal,
    cites, m, extra_roles, material, cas_bytes, check (callable that
    raises Stop). Everything state-dependent lives in plan.check."""
    try:
        required, optional = FIELDS[op]
        check_fields(op, body, required + COMMON[:2],
                     optional + COMMON[2:])
        for name in ("request_key", "ingress"):
            value = body.get(name, "local")
            if not isinstance(value, str) or not TOKEN_RE.match(
                    value.lower()) or len(value) > 32:
                raise Stop(refused(op, "service",
                                   f"{name} must match core name grammar "
                                   "[a-z][a-z0-9]*([-_][a-z0-9]+)* "
                                   "(1-32 chars, case-folded)",
                                   rule="svc.field-invalid"))
            body[name] = value.lower()
        check_digest(op, body, "capture_digest", "dispatch_digest",
                     "return_digest", "review_digest")
        board = body["board"]
        folded, _ = load_board(call, op, board,
                               body.get("viewer_envelope"))
        facets = resolve_facets(op, body, call)
        spec = plan(folded, body)
        principal = spec["principal"]
        base_key = (f"{op.replace('.', '-')}:"
                    f"{body.get('ingress', 'local')}:{body['request_key']}")
        env = envelope(op, board, principal, f"{base_key}:act", spec["act"],
                       facets, body.get("identity"), spec.get("material"))
        declared, main = None, None
        if body.get("plan"):
            return plan_result(op, call, board, body, env, spec, folded)
        state, pre = lookup(call, board, env, "act")
        if state in ("settled", "conflict"):
            main = pre
        else:
            spec["check"]()
            if spec.get("cas_bytes") is not None:
                if cas is None:
                    raise Stop(refused(
                        op, "service", "long text needs a CAS port and "
                        "none is configured", rule="svc.cas-unavailable"))
                cas.put(spec["cas_bytes"])
            if body.get("declare_kinds"):
                if principal != folded.owner:
                    raise Stop(refused(op, "service",
                                       "only the board owner declares kinds",
                                       rule="svc.not-owner"))
                declared = declare_missing(call, op, board, principal,
                                           folded)
                bad = [d for d in declared if d["status"] != "accepted"]
                if bad:
                    return {"status": "partial" if any(
                        d["status"] == "accepted" for d in declared)
                        else bad[0]["status"], "operation": op,
                        "board": board, "request_key": body["request_key"],
                        "declared_kinds": declared,
                        "reason": "kind declaration did not settle; "
                                  "the act was not submitted"}
            main = settle(call, board, env, "act")
            if main.get("act_digest") in folded.by_digest:
                main["replayed"] = True
        result = {"operation": op, "board": board,
                  "request_key": body["request_key"],
                  "bridge": OPS[op][2], "act": main, "facets": []}
        if declared is not None:
            result["declared_kinds"] = declared
        if main["status"] != "accepted":
            result["status"] = main["status"]
            return result
        for name, value in facets.items():
            fenv = envelope(op, board, principal, f"{base_key}:facet:{name}",
                            facet_act(board, principal, main["act_digest"],
                                      name, value), facets,
                            None)
            fenv["bridge"] = {"id": FACET_BRIDGE}
            outcome = settle(call, board, fenv, f"facet:{name}")
            if outcome.get("act_digest") in folded.by_digest:
                outcome["replayed"] = True
            result["facets"].append(
                {"facet": name, "value": value, **outcome})
        result["status"] = "accepted" if all(
            f["status"] == "accepted" for f in result["facets"]) \
            else "partial"
        result["item"] = fold_item(call, board, main["act_digest"], cas,
                                   body.get("viewer_envelope"))
        return result
    except Stop as stop:
        stop.outcome.setdefault("operation", op)
        if isinstance(body, dict):
            stop.outcome.setdefault("request_key", body.get("request_key"))
        return stop.outcome


# -- plans: state-dependent service rules ---------------------------------
def _require_agent(op, agent):
    if agent not in NAMED_AGENTS:
        raise Stop(refused(op, "service",
                           f"agent must be one of {list(NAMED_AGENTS)}",
                           rule="svc.agent-unnamed"))


def _owner_principal(op, folded, body):
    # Required, never defaulted: absence is not the owner (law 7).
    principal = body["principal"]
    if principal != folded.owner:
        raise Stop(refused(op, "service",
                           f"only the board owner {folded.owner!r} may "
                           f"{op}", rule="svc.not-owner"))
    return principal


def plan_assign(folded, body):
    op, board = "dispatch.assign", body["board"]
    principal = _owner_principal(op, folded, body)
    _require_agent(op, body["agent"])
    cites = [body["capture_digest"]]

    def check():
        if body["agent"] not in folded.members:
            raise Stop(refused(op, "service",
                               f"{body['agent']!r} is not admitted on "
                               f"board {board!r}",
                               rule="svc.agent-not-member"))
        if cites[0] in folded.by_digest and cites[0] not in folded.captures:
            raise Stop(refused(op, "service", "cited act is not a question "
                               "or log-note capture",
                               rule="svc.not-a-capture"))
    return {"principal": principal, "check": check,
            "act": build_act(op, principal, board, cites,
                             {"type": "void"},
                             {"for": body["agent"]})}


def plan_return(folded, body):
    op, board, agent = "returns.submit", body["board"], body["agent"]
    _require_agent(op, agent)
    text = body["text"]
    raw = text.encode()
    material = cas_bytes = None
    if len(raw) > MAX_INLINE_BYTES:
        digest = tagged_digest(raw)
        material = {"digest": digest, "bytes": len(raw),
                    "media_type": "text/plain;charset=utf-8"}
        cas_bytes, m = raw, {"type": "digest", "value": digest}
    else:
        m = {"type": "text", "value": text}
    cites = [body["dispatch_digest"]]

    def check():
        if not text.strip():
            raise Stop(refused(op, "service", "result text is empty",
                               rule="svc.text-empty"))
        target = cites[0]
        if target in folded.by_digest:
            d = folded.dispatches.get(target)
            if d is None:
                raise Stop(refused(op, "service", "cited act is not a "
                                   "valid dispatch",
                                   rule="svc.not-a-dispatch"))
            if d["agent"] != agent:
                raise Stop(refused(
                    op, "service", f"this dispatch is for {d['agent']!r}, "
                    f"not {agent!r}", rule="svc.wrong-agent"))
    return {"principal": agent, "check": check, "material": material,
            "cas_bytes": cas_bytes,
            "act": build_act(op, agent, board, cites, m)}


def _review_target(op, folded, digest):
    """Service view of a cited return digest; may raise Stop."""
    if digest not in folded.by_digest:
        return None  # ghost: the kernel refuses 603 with its own receipt
    ret = folded.returns.get(digest)
    if ret is not None:
        return ret
    d = folded.dispatches.get(digest)
    if d is not None and folded.latest_return(digest) is None:
        raise Stop(refused(op, "service", "dispatch has no return yet; "
                           "nothing to review",
                           rule="svc.dispatch-unreturned"))
    raise Stop(refused(op, "service", "cited act is not a valid return",
                       rule="svc.not-a-return"))


def _reason(op, body):
    if not body["reason"].strip():
        raise Stop(refused(op, "service", "reason is empty",
                           rule="svc.reason-empty"))


def plan_review(op):
    def plan(folded, body):
        principal = _owner_principal(op, folded, body)
        cites = [body["return_digest"]]

        def check():
            _reason(op, body)
            ret = _review_target(op, folded, cites[0])
            if ret and ret["digest"] in folded.joins:
                raise Stop(refused(op, "service", "return is already "
                                   "joined", rule="svc.already-joined"))
        return {"principal": principal, "check": check,
                "act": build_act(op, principal, body["board"], cites,
                                 {"type": "text", "value": body["reason"]})}
    return plan


def plan_join(folded, body):
    op = "review.join"
    principal = _owner_principal(op, folded, body)
    cites = [body["return_digest"], body["review_digest"]]

    def check():
        _reason(op, body)
        ret = _review_target(op, folded, cites[0])
        if ret is None:
            return
        if ret["digest"] in folded.joins:
            raise Stop(refused(op, "service", "return is already joined",
                               rule="svc.already-joined"))
        rev = folded.reviews.get(cites[1])
        if cites[1] in folded.by_digest and (
                rev is None or rev["return"] != ret["digest"]):
            raise Stop(refused(op, "service", "cited act is not a review "
                               "of this return", rule="svc.not-a-review"))
        latest = folded.latest_review(ret["digest"])
        if rev is not None and (latest is None or latest["digest"] !=
                                rev["digest"] or rev["verdict"] != "accept"):
            raise Stop(refused(op, "service", "the return's latest review "
                               "is not this accept", rule="svc.not-accepted"))
    return {"principal": principal, "check": check,
            "act": build_act(op, principal, body["board"], cites,
                             {"type": "text", "value": body["reason"]})}


PLANS = {"dispatch.assign": plan_assign, "returns.submit": plan_return,
         "review.accept": plan_review("review.accept"),
         "review.refuse": plan_review("review.refuse"),
         "review.join": plan_join}


def plan_result(op, call, board, body, env, spec, folded):
    """Dry run: service rules, then the Writer's own preview of the exact
    envelope that would be submitted. Writes nothing. A Bonjour claim
    binds one exact envelope, so the caller signs `envelope`, then calls
    again with the same fields plus `identity` to get a verified receipt
    for the main act. Facet acts cannot be pre-signed (their envelopes
    carry the main act's digest) and stay label-only."""
    spec["check"]()
    try:
        preview = call("/api/writer/preview", {"envelope": env})
    except BackendUnavailable as exc:
        raise Stop(unknown(op, f"backend: {exc}"))
    if "_http_status" in preview:
        preview = {"accepted": False, "code": None,
                   "reason": preview.get("error")}
    return {"status": "planned", "operation": op, "board": board,
            "request_key": body["request_key"], "envelope": env,
            "kernel_preview": {k: preview.get(k) for k in
                               ("accepted", "code", "reason")},
            "missing_kinds": [k for k in KINDS + (FACET_KIND,)
                              if k not in folded.kinds],
            "writes": "nothing",
            "signs": "main act only; facet acts stay label-only"}


def fold_item(call, board, digest, cas, viewer_envelope=None):
    """The act as the log now folds it; None if it cannot be read."""
    try:
        folded, _ = load_board(call, "fold", board, viewer_envelope)
    except Stop:
        return None
    if digest in folded.dispatches:
        return folded.view_dispatch(folded.dispatches[digest], cas)
    if digest in folded.returns:
        return folded.view_return(folded.returns[digest], cas)
    if digest in folded.reviews:
        return folded.reviews[digest]
    return folded.joins_by_digest().get(digest)


# -- lists ------------------------------------------------------------------
def _matches(item, body):
    for name in ("agent", "status"):
        if name in body and item.get(name) != body[name]:
            return False
    for name in ("topic", "sensitivity"):
        if name in body and (item.get("facets") or {}).get(name) != body[name]:
            return False
    return True


def list_op(op, body, call, cas):
    try:
        check_fields(op, body, ("board",),
                     tuple(f for f in LIST_FIELDS[op] if f != "board"))
        check_digest(op, body, "digest", "dispatch_digest")
        folded, _ = load_board(call, op, body["board"],
                               body.get("viewer_envelope"))
    except Stop as stop:
        stop.outcome.setdefault("operation", op)
        return stop.outcome
    if op == "dispatch.list":
        items = [folded.view_dispatch(d, cas)
                 for d in folded.dispatches.values()]
    else:
        items = [folded.view_return(r, cas)
                 for r in folded.returns.values()
                 if "dispatch_digest" not in body
                 or r["dispatch"] == body["dispatch_digest"]]
    if "digest" in body:
        items = [i for i in items if i["digest"] == body["digest"]]
    items = sorted((i for i in items if _matches(i, body)),
                   key=lambda i: i["position"])
    last = folded.records[-1]["digest"] if folded.records else None
    return {"status": "read", "operation": op, "board": body["board"],
            "count": len(items), "items": items,
            "ignored": folded.ignored,
            "fold": {"source": "writer export-assemble",
                     "acts": len(folded.records), "head": last,
                     "derived": True}}


ROUTES = {"/api/dispatch/assign": "dispatch.assign",
          "/api/dispatch/list": "dispatch.list",
          "/api/returns/submit": "returns.submit",
          "/api/returns/list": "returns.list",
          "/api/review/accept": "review.accept",
          "/api/review/refuse": "review.refuse",
          "/api/review/join": "review.join"}


def route(path, body, call, cas=None):
    op = ROUTES[path]
    if not isinstance(body, dict):
        return refused(op, "service", "request body must be an object",
                       rule="svc.field-invalid")
    if op in LIST_FIELDS:
        return list_op(op, body, call, cas)
    return write(op, body, call, cas, PLANS[op])
