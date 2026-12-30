#!/usr/bin/env python3
"""Assemble provider process: Bonjour subprocess contract.

Reads one JSON {path, body} from stdin, answers one JSON receipt
on stdout. Backend is the Writer HTTP service (ASSEMBLE_BACKEND_URL,
ASSEMBLE_BACKEND_TOKEN); Assemble owns service validation/routing,
Stream log remains authority. Unknown paths refuse honestly.

Forwarded paths pass through to the Writer unchanged. The seven
Dispatch / Returns / Review paths are answered by service.py, which
compiles each into separately judged Stream acts (docs/bridges/).
The Genero paths (/api/genero/{route,list,accept,github_event,
return,review,join,reconcile}) are answered by genero_routes.py over
a WriterLog on the same backend: sensitivity is folded from the log
(verified-assertor lowering only) before routing, join enforces the
route's declared completeness predicate, and the GitHub lane adapter
is the recorded dry-run qualification adapter -- no real external
writes. Routing rules are declared data: ASSEMBLE_GENERO_RULES (JSON
list) replaces the default internal-lane rules;
ASSEMBLE_GENERO_AUTHORIZED_ASSERTORS (comma list) names principals
authorized to lower sensitivity when identity-verified.
Long returns go through Stream's CAS HTTP on the same backend and token.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import genero  # noqa: E402
from records import service as records_service  # noqa: E402
from jobs import service as jobs_service  # noqa: E402
from money import service as money_service  # noqa: E402
from sync import service as sync_service  # noqa: E402
from preparation import service as preparation_service  # noqa: E402
from register import service as register_service  # noqa: E402
from report import service as report_service  # noqa: E402
import genero_routes  # noqa: E402
import service  # noqa: E402
import tracking  # noqa: E402
import writer_log  # noqa: E402
from publishing import (PublishingFiling, LocalFolderAdapter,  # noqa: E402
                        ROUTES as PUBLISHING_ROUTES)
from backend import BackendUnavailable, http_call  # noqa: E402

FORWARDED = {
    "/api/writer/submit", "/api/writer/receipt",
    "/api/writer/provision", "/api/writer/status",
    "/api/questions/list", "/api/questions/read",
    "/api/logger/list", "/api/logger/read",
    "/api/registry/list", "/api/registry/describe",
    "/api/registry/verify",
}
GENERO_ROUTES = set(genero_routes.ROUTES) | {"/api/genero/list"}
TRACKING_ROUTES = set(tracking.ROUTES)
ALLOWED = (FORWARDED | set(service.ROUTES) | GENERO_ROUTES
           | set(PUBLISHING_ROUTES) | TRACKING_ROUTES
           | set(records_service.ROUTES) | set(jobs_service.ROUTES)
           | set(money_service.ROUTES)
           | set(sync_service.ROUTES)
           | set(preparation_service.ROUTES)
           | set(register_service.ROUTES)
           | set(report_service.ROUTES))
GENERO_KINDS = ("route", "external-event", "return", "review", "join",
                "acceptance")
DEFAULT_GENERO_RULES = [
    {"id": f"genero-{lane}", "version": 1, "match": {}, "lane": lane}
    for lane in ("claude", "codex", "muse", "human", "github")]


def genero_rules():
    raw = os.environ.get("ASSEMBLE_GENERO_RULES")
    if not raw:
        return DEFAULT_GENERO_RULES
    rules = json.loads(raw)
    if not isinstance(rules, list) or not all(
            isinstance(r, dict) and r.get("id") and r.get("lane")
            for r in rules):
        raise ValueError("ASSEMBLE_GENERO_RULES must be a JSON list of "
                         "{id, lane, match?, completeness?} rules")
    return rules


def genero_service(call, body, ensure_kinds=False):
    """Genero over the Writer backend for this one request. The
    provider is one-shot, so all state folds from the log (including
    idempotency); nothing here is stored between processes."""
    board = body.get("board") or "babb-work"
    log = writer_log.WriterLog(
        writer_log.BackendWriter(call, board=board,
                                 viewer_envelope=body.get("viewer_envelope")),
        board=board,
        principal=body.get("principal") or "morgen")
    if ensure_kinds:
        log.ensure_kinds(kinds=GENERO_KINDS)
    assertors = [a for a in os.environ.get(
        "ASSEMBLE_GENERO_AUTHORIZED_ASSERTORS", "").split(",") if a]
    return genero.Genero(
        log, genero_rules(),
        adapters={"github": genero.RecordedGitHubAdapter()},
        authorized_assertors=assertors or None)


def handle(request, backend=None, cas=None):
    path, body = request.get("path"), request.get("body") or {}
    if path not in ALLOWED:
        return {"status": "refused", "reason": f"unmapped path {path}"}
    # These services do not yet compile a signable exact envelope. A
    # preview must never fall through to the existing side-effecting
    # direct-write path, and an identity must not be silently ignored.
    if path in {"/api/publishing/publish", "/api/publishing/retract",
                "/api/filing/file", "/api/filing/move",
                "/api/tracking/decide"} and (body.get("plan") or "identity" in body):
        return {"status": "refused", "operation": path, "layer": "service",
                "rule": "plan-sign-unavailable",
                "reason": "Exact plan/sign is not implemented for this operation; nothing was submitted."}
    call = backend if backend is not None else http_call()
    if path in records_service.ROUTES:
        return records_service.route(path, body, call)
    if path in money_service.ROUTES:
        return money_service.route(path, body, call)
    if path in jobs_service.ROUTES:
        return jobs_service.route(path, body, call)
    if path in sync_service.ROUTES:
        return sync_service.route(path, body, call)
    if path in report_service.ROUTES:
        return report_service.route(path, body, call)
    if path in register_service.ROUTES:
        return register_service.route(path, body, call)
    if path in preparation_service.ROUTES:
        return preparation_service.route(
            path, body, call, lambda request: service.route(
                "/api/dispatch/assign", request, call))
    if path in PUBLISHING_ROUTES:
        board = body.get("board", "babb-work")
        log = writer_log.WriterLog(
            writer_log.BackendWriter(
                call, board, viewer_envelope=body.get("viewer_envelope")),
            board=board, principal=body.get("principal") or "morgen")
        dest = os.environ.get("ASSEMBLE_PUBLISHING_DIR")
        adapters = {}
        if dest:
            try:
                adapters["local-folder"] = LocalFolderAdapter.for_board(
                    dest, board)
            except ValueError as exc:
                return {"status": "refused", "operation": path,
                        "layer": "service", "rule": "board",
                        "reason": str(exc)}
        svc = PublishingFiling(log, adapters)
        method = getattr(svc, PUBLISHING_ROUTES[path])
        try:
            return (method() if path.endswith("/list")
                    else method(body))
        except Exception as exc:
            return {"status": "unknown", "operation": path,
                    "reason": f"backend: {exc}",
                    "reconcile": "retry same request_key"}
    if path in GENERO_ROUTES:
        # plan:true and list write nothing, so they must not declare
        # kinds either; writes declare missing Genero kinds first.
        ensure = path != "/api/genero/list" and not body.get("plan")
        try:
            svc = genero_service(call, body, ensure_kinds=ensure)
            return genero_routes.handle({"path": path, "body": body}, svc)
        except BackendUnavailable as exc:
            return {"status": "unknown", "layer": "backend-access",
                    "reason": f"backend: {exc}",
                    "reconcile": "retry with the same request_key; "
                                 "idempotency folds from the log"}
        except writer_log.WriterRefused as exc:
            return {"status": "refused", "layer": "writer",
                    "code": exc.receipt.get("code"),
                    "reason": exc.receipt.get("reason")}
        except ValueError as exc:  # declared rules misconfigured
            return {"status": "refused", "layer": "service",
                    "rule": "genero-rules-invalid", "reason": str(exc)}
    if path in TRACKING_ROUTES:
        board = body.get("board", "babb-work")
        log = writer_log.WriterLog(
            writer_log.BackendWriter(
                call, board, viewer_envelope=body.get("viewer_envelope")),
            board=board, principal=body.get("principal") or "morgen")
        if path == "/api/tracking/decide" and not body.get("plan"):
            try: log.ensure_kinds(kinds=("decision",))
            except Exception as exc:
                return {"status": "unknown", "operation": path,
                        "reason": f"backend: {exc}",
                        "reconcile": "retry same request_key"}
        svc = tracking.Tracking(log)
        try:
            return tracking.handle(path, body, svc)
        except Exception as exc:
            return {"status": "unknown", "operation": path,
                    "reason": f"backend: {exc}",
                    "reconcile": "retry same request_key"}
    if path in service.ROUTES:
        return service.route(path, body, call, cas)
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
