#!/usr/bin/env python3
"""Assemble provider process: Bonjour subprocess contract.

Reads one JSON {path, body} from stdin, answers one JSON receipt
on stdout. Backend is the Writer HTTP service (ASSEMBLE_BACKEND_URL,
ASSEMBLE_BACKEND_TOKEN); Assemble owns service validation/routing,
Stream log remains authority. Unknown paths refuse honestly.
"""
import json
import os
import sys
import urllib.request

ALLOWED = {
    "/api/writer/submit", "/api/writer/receipt",
    "/api/writer/provision", "/api/writer/status",
    "/api/questions/list", "/api/questions/read",
    "/api/logger/list", "/api/logger/read",
    "/api/registry/list", "/api/registry/describe",
    "/api/registry/verify",
}


def handle(request, backend=None):
    path, body = request.get("path"), request.get("body") or {}
    if path not in ALLOWED:
        return {"status": "refused", "reason": f"unmapped path {path}"}
    if backend is not None:
        return backend(path, body)
    url = os.environ.get("ASSEMBLE_BACKEND_URL",
                         "http://127.0.0.1:8765").rstrip("/") + path
    headers = {"Content-Type": "application/json"}
    token = os.environ.get("ASSEMBLE_BACKEND_TOKEN")
    if token:
        headers["X-Stream-Token"] = token
    req = urllib.request.Request(url, data=json.dumps(body).encode(),
                                 headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read())
    except Exception as exc:
        return {"status": "unknown", "reason": f"backend: {exc}"}


def main():
    request = json.load(sys.stdin)
    print(json.dumps(handle(request)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
