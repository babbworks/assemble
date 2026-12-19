"""Structured JSON-lines CLI for the local lab; no network service."""
from __future__ import annotations

import argparse
import base64
import json
import sqlite3
import sys

from .services import Logger, Questions
from .writer import ReferenceWriter


def main(argv=None):
    parser = argparse.ArgumentParser(description="Assemble service lab (not production Stream)")
    parser.add_argument("--db", required=True, help="local synthetic record database")
    parser.add_argument("--kernel", required=True, help="path to pinned Stream reference kernel")
    parser.add_argument("service", choices=("logger", "questions"))
    parser.add_argument("operation", choices=("describe", "capture", "list", "inspect"))
    args = parser.parse_args(argv)
    try:
        request = json.load(sys.stdin)
        writer = ReferenceWriter(args.db, args.kernel)
        service = Logger(writer) if args.service == "logger" else Questions(writer)
        if args.operation == "describe":
            result = service.describe()
        elif args.operation == "capture":
            result = service.capture(caller=request["caller"], request_key=request["request_key"],
                                     source=request["source"], original=base64.b64decode(request["original_base64"], validate=True))
        elif args.operation == "list":
            result = service.list(caller=request["caller"])
        else:
            result = service.inspect(caller=request["caller"], record=request["record"])
            result["original_base64"] = base64.b64encode(result.pop("original")).decode("ascii")
        success = result.get("status") not in ("refused", "request_conflict")
        print(json.dumps({"ok": success, "result": result}, ensure_ascii=False))
        return 0 if success else 2
    except (ValueError, KeyError, TypeError, PermissionError, OSError, RuntimeError, sqlite3.Error) as exc:
        print(json.dumps({"ok": False, "error": {"type": type(exc).__name__, "message": str(exc)}}))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
