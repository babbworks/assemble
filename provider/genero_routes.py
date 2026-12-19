"""Genero provider HTTP routes (Assemble provider contract).

handle({"path": "/api/genero/route", "body": {...}}, service)
Paths: route, list, accept, github_event, return, review, join,
reconcile. plan:true on writes returns exact body to sign (Bonjour
plan-sign-call pattern; Bonjour commands paused per Morgen 2026-12-19).
Unmapped path refuses; service refusals pass through labelled.
"""
ROUTES = {
    "/api/genero/route": "route",
    "/api/genero/accept": "accept",
    "/api/genero/github_event": "github_event",
    "/api/genero/return": "submit_return",
    "/api/genero/review": "review",
    "/api/genero/join": "join",
    "/api/genero/reconcile": "reconcile",
}


def handle(request, service):
    path = request.get("path", "")
    body = dict(request.get("body") or {})
    if path == "/api/genero/list":
        return {"op": "genero.list", "status": "accepted",
                "routes": service.list_routes()}
    method = ROUTES.get(path)
    if method is None:
        return {"op": "genero.unmapped", "status": "refused",
                "rule": "unmapped-path", "layer": "service", "path": path}
    if body.pop("plan", None):
        return {"op": f"genero.{method}", "status": "plan",
                "path": path, "body": body,
                "note": "sign exact body, repeat without plan + identity"}
    if not body.get("request_key"):
        return {"op": f"genero.{method}", "status": "refused",
                "rule": "request-key-required", "layer": "service"}
    return getattr(service, method)(body)
