"""Transport to the Writer backend (Stream's local app server).

`http_call(url, token)` returns call(path, body) -> dict. Transport
failure (no connection, timeout, non-JSON reply) raises
BackendUnavailable: the outcome of anything in flight is then unknown,
never success. A definite HTTP error with a JSON body (the Writer's
census refusals are HTTP 400) is returned as that body plus
`_http_status`, because the backend answered and nothing is unknown.
"""
import json
import os
import urllib.error
import urllib.request


class BackendUnavailable(Exception):
    pass


class CasHttpError(Exception):
    """The backend answered a CAS call with a definite refusal."""


def http_call(url=None, token=None, timeout=30):
    base = (url or os.environ.get("ASSEMBLE_BACKEND_URL",
                                  "http://127.0.0.1:8765")).rstrip("/")
    token = token if token is not None else os.environ.get(
        "ASSEMBLE_BACKEND_TOKEN")

    def call(path, body):
        headers = {"Content-Type": "application/json"}
        if token:
            headers["X-Stream-Token"] = token
        req = urllib.request.Request(
            base + path,
            data=json.dumps(body, ensure_ascii=False).encode("utf-8"),
            headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read())
        except urllib.error.HTTPError as exc:
            try:
                payload = json.loads(exc.read())
            except ValueError:
                raise BackendUnavailable(f"HTTP {exc.code}, no JSON body")
            if not isinstance(payload, dict):
                raise BackendUnavailable(f"HTTP {exc.code}, odd body")
            return {**payload, "_http_status": exc.code}
        except Exception as exc:  # refused, reset, timeout, bad JSON
            raise BackendUnavailable(str(exc)) from exc
    return call
