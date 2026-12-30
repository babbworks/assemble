"""Submitting one act to the Writer, safely repeatable."""
import hashlib
import json


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode()


def tagged_digest(data):
    return "sha256:" + hashlib.sha256(data).hexdigest()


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
    except Exception as exc:
        if type(exc).__name__ != "BackendUnavailable":
            raise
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
        except Exception as exc:
            if type(exc).__name__ != "BackendUnavailable":
                raise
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


def _caller(env):
    """Stream namespaces request keys by signed operator, else principal."""
    claim = env.get("identity") or {}
    return str(claim.get("operator") or env.get("principal") or "").casefold()


def has_own_act(folded, env):
    """Whether this caller already has an act in the log under this key."""
    key, caller = env["request_key"].casefold(), _caller(env)
    return any(r["env"].get("request_key", "").casefold() == key
               and _caller(r["env"]) == caller for r in folded.records)
