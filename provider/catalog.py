"""Every operation that can be called and its inputs, read from the code so it
cannot drift. Agents and scripts discover what they may call from this."""
import inspect

from core.service import COMMON, WRITE, Service

ROUTE = "/api/catalog/list"


def operations(allowed, modules):
    described = {}
    for module in modules:
        classes = [c for _, c in inspect.getmembers(module, inspect.isclass)
                   if issubclass(c, Service) and c is not Service
                   and c.__module__ == module.__name__]
        for path, action in getattr(module, "ROUTES", {}).items():
            fields = getattr(module, "FIELDS", {}).get(action)
            if fields and classes:
                described[path] = {
                    "required": sorted(fields[0]),
                    "optional": sorted(fields[1]),
                    "writes": action in classes[0].actions}
    items = []
    for path in sorted(allowed):
        # null means the inputs are not declared in code yet
        items.append({"operation": path.removeprefix("/api/"),
                      **described.get(path, {"required": None,
                                             "optional": None,
                                             "writes": None})})
    return {"status": "read", "operation": "catalog.list", "items": items,
            "every_call": sorted(COMMON), "every_write": sorted(WRITE)}
