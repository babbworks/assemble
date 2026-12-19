#!/usr/bin/env python3
"""Assemble provider process: Bonjour subprocess contract.

Reads one JSON {path, body} from stdin, answers one JSON receipt
on stdout. Backend is the Writer HTTP service (ASSEMBLE_BACKEND_URL,
ASSEMBLE_BACKEND_TOKEN); Assemble owns service validation/routing,
Stream log remains authority. Unknown paths refuse honestly.

Forwarded paths pass through to the Writer unchanged. The seven
Dispatch / Returns / Review paths are answered by service.py, which
compiles each into separately judged Stream acts (docs/bridges/).
Optional ASSEMBLE_WRITER_WORKSPACE enables local CAS for long returns.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import service  # noqa: E402
from backend import BackendUnavailable, http_call  # noqa: E402

FORWARDED = {
    "/api/writer/submit", "/api/writer/receipt",
    "/api/writer/provision", "/api/writer/status",
    "/api/questions/list", "/api/questions/read",
    "/api/logger/list", "/api/logger/read",
    "/api/registry/list", "/api/registry/describe",
    "/api/registry/verify",
}
ALLOWED = FORWARDED | set(service.ROUTES)


def handle(request, backend=None, cas=None):
    path, body = request.get("path"), request.get("body") or {}
    if path not in ALLOWED:
        return {"status": "refused", "reason": f"unmapped path {path}"}
    call = backend if backend is not None else http_call()
    if path in service.ROUTES:
        return service.route(path, body, call,
                             cas if cas is not None
                             else service.cas_from_env())
    try:
        reply = call(path, body)
    except BackendUnavailable as exc:
        return {"status": "unknown", "reason": f"backend: {exc}"}
    except Exception as exc:  # injected backends may raise anything
        return {"status": "unknown", "reason": f"backend: {exc}"}
    if isinstance(reply, dict) and "_http_status" in reply:
        # The backend answered; its refusal is definite, not unknown.
        return {"status": "refused", "layer": "backend-access",
                "reason": reply.get("error", "backend refused"),
                "http": reply["_http_status"]}
    return reply


def main():
    request = json.load(sys.stdin)
    print(json.dumps(handle(request)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
