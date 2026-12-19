"""File-first capability discovery. No registry result conveys authority."""
import hashlib
import json
from pathlib import Path


class RegistryError(ValueError):
    pass


def resolve(path, expected_hash):
    if not isinstance(expected_hash, str) or len(expected_hash) != 71 or not expected_hash.startswith("sha256:") or any(c not in "0123456789abcdef" for c in expected_hash[7:]):
        raise RegistryError("expected sha256-tagged digest required")
    try:
        raw = Path(path).read_bytes()
    except FileNotFoundError:
        return {"status": "missing", "authority": "none"}
    actual = "sha256:" + hashlib.sha256(raw).hexdigest()
    if actual != expected_hash:
        return {"status": "stale", "expected_hash": expected_hash, "actual_hash": actual, "authority": "none"}
    try:
        doc = json.loads(raw)
    except (ValueError, UnicodeError) as exc:
        raise RegistryError("invalid registry JSON") from exc
    validate(doc)
    return {"status": "current", "hash": actual, "declaration": doc, "authority": "none"}


def validate(doc):
    if not isinstance(doc, dict) or set(doc) != {"id", "version", "standing", "operations"}:
        raise RegistryError("invalid declaration fields")
    if not all(isinstance(doc[k], str) and doc[k] for k in ("id", "version", "standing")):
        raise RegistryError("declaration identifiers required")
    if doc["standing"] != "lab" or not isinstance(doc["operations"], list) or not doc["operations"]:
        raise RegistryError("lab operations required")
    seen = set()
    for item in doc["operations"]:
        if not isinstance(item, dict) or set(item) != {"name", "input", "outcomes"}:
            raise RegistryError("invalid operation declaration")
        if not isinstance(item["name"], str) or not item["name"] or item["name"] in seen:
            raise RegistryError("unique operation name required")
        if not isinstance(item["input"], list) or not isinstance(item["outcomes"], list) or not item["outcomes"]:
            raise RegistryError("input and outcomes must be lists")
        if any(not isinstance(x, str) or not x or x == "profile" for x in item["input"] + item["outcomes"]):
            raise RegistryError("invalid field or bare profile")
        seen.add(item["name"])
