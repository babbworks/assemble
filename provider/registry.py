#!/usr/bin/env python3
"""Local registry declarations for the Dispatch / Returns / Review services.

Same schema and hash rule as Stream's registry_service (registry/
declarations/v1; sha256 of the canonical JSON of a declaration without
its `hash`), so Stream can adopt these declarations unchanged. Discovery
grants nothing: every declaration is `authority: none`, and describe is
neither an act nor an authorization.

    python3 provider/registry.py list | describe <id> | verify | seal
"""
import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cocause  # noqa: E402
import fold  # noqa: E402
import service  # noqa: E402

DECLARATIONS = HERE / "registry" / "declarations.json"
BRIDGE_DOCS = HERE.parent / "docs" / "bridges"
STATUSES = ("available", "partial", "unmapped")
# declaration id -> {operation name: (route op, bridge id or None)}
BUILT = {
    "service/dispatch": {
        "assign": ("dispatch.assign", fold.B_ASSIGN),
        "list": ("dispatch.list", None)},
    "service/returns": {
        "submit": ("returns.submit", fold.B_RETURN),
        "list": ("returns.list", None)},
    "service/review": {
        "accept": ("review.accept", fold.B_ACCEPT),
        "refuse": ("review.refuse", fold.B_REFUSE),
        "join": ("review.join", fold.B_JOIN),
        "list": ("review.list", None)},
}


class RegistryError(ValueError):
    pass


def declaration_hash(declaration):
    body = {k: v for k, v in declaration.items() if k != "hash"}
    return "sha256:" + hashlib.sha256(json.dumps(
        body, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def load(path=DECLARATIONS):
    data = json.loads(pathlib.Path(path).read_text())
    if data.get("schema") != "registry/declarations/v1":
        raise RegistryError("registry declarations schema mismatch")
    return data


def seal(path=DECLARATIONS):
    data = load(path)
    for decl in data["declarations"]:
        decl["hash"] = declaration_hash(decl)
    pathlib.Path(path).write_text(
        json.dumps(data, indent=2, sort_keys=True) + "\n")
    return data


def verify(path=DECLARATIONS):
    """Hash, authority, status vocabulary, and staleness: what is
    declared available/partial must be exactly what is routed and have
    its bridge record; unmapped must name no bridge."""
    data, problems, seen = load(path), [], set()
    routed = {op for op in service.ROUTES.values()}
    declared_routed = set()
    for decl in data["declarations"]:
        ident = decl.get("id")
        if ident in seen:
            problems.append(f"duplicate id {ident}")
        seen.add(ident)
        if decl.get("hash") != declaration_hash(decl):
            problems.append(f"hash mismatch {ident}")
        if decl.get("authority") != "none":
            problems.append(f"authority not none {ident}")
        if ident == "grammar/cocause":
            for key, want in (("forms", list(cocause.FORMS)),
                              ("counts_modes", list(cocause.COUNTS_MODES)),
                              ("limits", cocause.LIMITS),
                              ("grammar", cocause.GRAMMAR)):
                if decl.get(key) != want:
                    problems.append(f"stale grammar {key}")
            continue
        built = BUILT.get(ident, {})
        for op in decl.get("operations", []):
            name, status = op.get("name"), op.get("status")
            if status not in STATUSES:
                problems.append(f"bad status {ident}.{name}")
            if name == "facet-assert":
                if op.get("bridge") != service.FACET_BRIDGE:
                    problems.append(f"stale facet bridge {ident}")
                continue
            if status == "unmapped":
                if op.get("bridge") is not None or name in built:
                    problems.append(f"unmapped but built {ident}.{name}")
                continue
            if name not in built:
                problems.append(f"declared but not built {ident}.{name}")
                continue
            route_op, bridge = built[name]
            declared_routed.add(route_op)
            if op.get("bridge") != bridge:
                problems.append(f"stale bridge {ident}.{name}")
            if not (BRIDGE_DOCS / f"{route_op}.md").is_file():
                problems.append(f"no bridge record for {route_op}")
        names = {o["name"] for o in decl.get("operations", [])}
        for name in built:
            if name not in names:
                problems.append(f"built but undeclared {ident}.{name}")
    if declared_routed != routed:
        problems.append("routed operations differ from declared: "
                        f"{sorted(routed ^ declared_routed)}")
    return {"ok": not problems, "problems": problems,
            "declarations": len(data["declarations"]),
            "authority": "none", "discovery_grants": "nothing"}


def list_declarations(path=DECLARATIONS):
    data = load(path)
    return {"schema": data["schema"], "authority": "none",
            "discovery_grants": "nothing",
            "declarations": [
                {"id": d["id"], "version": d["version"], "hash": d["hash"],
                 "status": d["status"],
                 "operations": [{"name": o["name"], "status": o["status"]}
                                for o in d["operations"]]}
                for d in data["declarations"]]}


def describe(ident, path=DECLARATIONS):
    for decl in load(path)["declarations"]:
        if decl["id"] == ident:
            return {**decl, "authority": "none", "discovery_grants": "nothing",
                    "hash_verified": decl["hash"] == declaration_hash(decl)}
    raise RegistryError(f"undeclared registry id {ident!r}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    try:
        out = {"list": list_declarations, "verify": verify, "seal": seal}.get(
            cmd, lambda: describe(sys.argv[2]))()
    except (RegistryError, IndexError) as exc:
        sys.exit(f"registry: {exc}")
    print(json.dumps(out, indent=2, sort_keys=True))
    sys.exit(0 if out.get("ok", True) else 1)
