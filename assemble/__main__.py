"""Structured JSON-lines CLI for the local lab; no network service."""
from __future__ import annotations

import argparse
import base64
import json
import sqlite3
import sys

from .services import Logger, Questions
from .journal import JournalError
from .identity import Ingress
from .frames import decode_frame
from .writer import ReferenceWriter


def _unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description="Assemble service lab (not production Stream)")
    parser.add_argument("--db", required=True, help="local synthetic record database")
    parser.add_argument("--kernel", required=True, help="path to pinned Stream reference kernel")
    parser.add_argument("--board", help="explicit synthetic shared-board label")
    parser.add_argument("service", choices=("logger", "questions"))
    parser.add_argument("operation", choices=("describe", "capture", "capture_frame", "capture_json_frame", "list", "inspect"))
    args = parser.parse_args(argv)
    try:
        request = json.load(sys.stdin, object_pairs_hook=_unique_pairs)
        if not isinstance(request, dict):
            raise ValueError("request must be an object")
        required = {"describe": set(), "capture": {"caller", "request_key", "source", "original_base64"},
                    "capture_frame": {"caller", "request_key", "source", "original_base64", "facets"},
                    "capture_json_frame": {"frame_base64"},
                    "list": {"caller"}, "inspect": {"caller", "record"}}[args.operation]
        optional = {"sensitivity", "rights", "target_owner", "ingress"} if args.operation in ("capture", "capture_frame") else set()
        if args.operation == "capture_frame":
            optional.add("atomic")
        if not required <= set(request) or set(request) - required - optional:
            raise ValueError("missing or undeclared request field")
        frame_input = None
        if args.operation == "capture_json_frame":
            raw_frame = base64.b64decode(request["frame_base64"], validate=True)
            if base64.b64encode(raw_frame).decode('ascii') != request["frame_base64"]:
                raise ValueError("noncanonical frame base64")
            frame_input = decode_frame(raw_frame)
        writer = ReferenceWriter(args.db, args.kernel, board=args.board)
        service = Logger(writer) if args.service == "logger" else Questions(writer)
        ingress = None
        if "ingress" in request:
            if not isinstance(request["ingress"], dict):
                raise ValueError("ingress must be an object")
            ingress = Ingress(**request["ingress"])
        if args.operation == "describe":
            result = service.describe()
        elif args.operation == "capture":
            result = service.capture(caller=request["caller"], request_key=request["request_key"],
                                     source=request["source"], original=base64.b64decode(request["original_base64"], validate=True),
                                     sensitivity=request.get("sensitivity", "unknown"),
                                     rights=request.get("rights", "unknown"), target_owner=request.get("target_owner"), ingress=ingress)
        elif args.operation == "capture_frame":
            result = service.capture_frame(caller=request["caller"], request_key=request["request_key"],
                                           source=request["source"], original=base64.b64decode(request["original_base64"], validate=True),
                                           facets=request["facets"], sensitivity=request.get("sensitivity", "unknown"),
                                           rights=request.get("rights", "unknown"), target_owner=request.get("target_owner"),
                                           atomic=request.get("atomic", False), ingress=ingress)
        elif args.operation == "capture_json_frame":
            result = service.capture_frame(**frame_input)
        elif args.operation == "list":
            result = service.list(caller=request["caller"])
        else:
            result = service.inspect(caller=request["caller"], record=request["record"])
            if "original" in result:
                result["original_base64"] = base64.b64encode(result.pop("original")).decode("ascii")
        success = result.get("status") not in ("refused", "request_conflict", "unknown", "partial")
        print(json.dumps({"ok": success, "result": result}, ensure_ascii=False))
        return 0 if success else 2
    except JournalError as exc:
        print(json.dumps({"ok": False, "result": {"status": "unknown", "stage": "journal",
                                                   "recovery": "inspect durable journals before retry"},
                          "error": {"type": type(exc).__name__, "message": str(exc)}}))
        return 2
    except (ValueError, KeyError, TypeError, PermissionError, OSError, RuntimeError, sqlite3.Error) as exc:
        print(json.dumps({"ok": False, "error": {"type": type(exc).__name__, "message": str(exc)}}))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
