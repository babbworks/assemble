"""Real Writer adapter for Genero/Genero (staged).

Implements the GeneroGenero log seam (has/append/acts) over a real
Stream Writer: every publish/retract/file/move is an envelope judged by
the gen-spec-2 kernel, appended to the board log, chain-verifiable.
The Writer object is injected (in-process here; Assemble backend HTTP
callable at landing) — this module imports no Stream code.

Coordinates (Verb Table v1, spec Appendix B; traps rejected by name):
- genero.publish: ATTEST c10 enacted, kind `publication`, citing
  source digest. Enacted twin of NOTE c74 (is-relation), §6.2 promotion
  of reported material. Rejected: SHARE c68 (may-relation, grants
  authority — genero grants nothing), SEND c79 (to-relation, book
  quantity), RELEASE c9 (in-relation, membership), ATTEST is join's
  coordinate too — distinguished by kind + bridge record, as GRADE/
  DISPUTE distinguish review accept/refuse.
- genero.retract: DISPUTE c11 enacted, kind `publication`, citing
  publication. Rejected: RETRACT c19 is secondary-reachable only
  (§2.8, direct initiation refuses 600, needs live DECLARE c18
  antecedent) — a trap name; WITHDRAW c75 reported would not cross.
- genero.file / genero.move: NOTE c74 reported, kind `genero`, citing
  source / prior genero. Rejected: SAVE c87 secondary + to-relation;
  SUPERSEDE c3 enacted overclaims (genero is record, not fact).
Kinds `publication`/`genero` declared via define_kind c18 under owner
grant when absent (KIND-01, undeclared refuses 712); provisioning
opening-table declaration is the Stream-side follow-on.
"""
import hashlib

OPS = {
    "genero.route": (124, "reported", "route", "bridge/genero-route/1", "genero"),
    "genero.github_event": (74, "reported", "external-event", "bridge/genero-github-event/1", "genero"),
    "genero.return": (74, "reported", "return", "bridge/genero-return/1", "genero"),
    "genero.review": (42, "enacted", "review", "bridge/genero-review/1", "genero"),
    "genero.join": (10, "enacted", "join", "bridge/genero-join/1", "genero"),
    "genero.accept": (74, "reported", "acceptance", "bridge/genero-accept/1", "genero"),
}
KINDS = ("route", "external-event", "return", "review", "join", "acceptance")
MAX_INLINE_BYTES = 1024


class Conflict(Exception):
    pass


class WriterRefused(Exception):
    def __init__(self, receipt):
        self.receipt = receipt
        super().__init__(receipt.get("reason", "writer refused"))


class WriterLog:
    """Log seam over an injected real Writer (submit/board/cas)."""

    def __init__(self, writer, board="babb-work", principal="morgen"):
        self.writer = writer
        self.board = board
        self.principal = principal
        self.last_receipt = None

    # -- board reads (folds, no stored state) --
    def records(self):
        return self.writer.board(self.board).acts()

    def has(self, digest):
        return any(r.get("act_digest") == digest for r in self.records())

    def verify(self):
        return self.writer.board(self.board).verify()

    def sensitivity_of(self, digest):
        """Latest sensitivity facet assertion on source, else envelope
        facet, else None (service treats missing as private)."""
        sens = None
        for rec in self.records():
            env, act = rec["envelope"], rec["envelope"]["act"]
            if rec.get("act_digest") == digest:
                sens = (env.get("facets") or {}).get("sensitivity", sens)
            kernel = (act.get("data") or {}).get("kernel") or {}
            fa = kernel.get("facet_assertion") or {}
            if (fa.get("target_digest") == digest
                    and fa.get("facet") == "sensitivity"):
                sens = fa.get("value")
        return sens

    def material_of(self, digest):
        """Source material bytes: CAS digest or inline note text."""
        for rec in self.records():
            if rec.get("act_digest") != digest:
                continue
            act = rec["envelope"]["act"]
            bridge = (act.get("data") or {}).get("bridge") or {}
            note = bridge.get("note") or {}
            if note.get("material"):
                return self.writer.cas.get(note["material"]["digest"])
            if note.get("text"):
                return note["text"].encode()
            m = act.get("m") or {}
            if isinstance(m, dict) and m.get("type") == "text":
                v = m.get("value") or ""
                if v.startswith("sha256:"):
                    return self.writer.cas.get(v)
                return v.encode()
        return b""

    def acts(self):
        """Reconstruct service-shaped acts from bridge buckets."""
        out = []
        for rec in self.records():
            act = rec["envelope"]["act"]
            bridge = (act.get("data") or {}).get("bridge") or {}
            recd = bridge.get("genero")
            if isinstance(recd, dict) and recd.get("op"):
                out.append((rec.get("act_digest"),
                            {**recd, "position": rec.get("position")}))
        return out

    # -- kind declaration --
    def declared_kinds(self):
        kinds = set()
        for rec in self.records():
            act = rec["envelope"]["act"]
            kernel = (act.get("data") or {}).get("kernel") or {}
            if act.get("kind") == "genesis":
                kinds |= set((kernel.get("units") or {}).keys())
            if act.get("kind") == "define_kind" and kernel.get("name"):
                kinds.add(kernel["name"])
        return kinds

    def ensure_kinds(self, principal=None):
        principal = principal or self.principal
        receipts = []
        for kind in KINDS:
            if kind in self.declared_kinds():
                continue
            env = self._envelope(
                principal, f"genero-declare-{kind}",
                "bridge/genero-declare/1", "genero", "internal",
                {"kind": "define_kind", "c": 18,
                 "data": {"kernel": {"name": kind, "unit": "assertion",
                                     "axes": None},
                          "bridge": {},
                          "provenance": {"source": "genero"}}})
            receipts.append(self._submit(env))
        return receipts

    # -- append --
    def _envelope(self, principal, request_key, bridge_id, service,
                  sensitivity, act, material=None):
        env = {"request_key": request_key, "board": self.board,
               "principal": principal, "recorder": principal,
               "operator_stance": "operator",
               "scope_pin": {"board": self.board, "service": service},
               "bridge": {"id": bridge_id},
               "facets": {"topic": service, "service": service,
                          "sensitivity": sensitivity},
               "act": act}
        if material:
            env["material"] = [material]
        return env

    def _submit(self, env):
        try:
            receipt = self.writer.submit(env)
        except Exception as exc:  # EnvelopeError: key reused changed
            if "different envelope" in str(exc):
                raise Conflict(str(exc)) from exc
            raise
        self.last_receipt = receipt
        if receipt["status"] != "accepted":
            raise WriterRefused(receipt)
        return receipt

    def append(self, act):
        """Service act dict -> judged envelope; returns act_digest.
        act carries op/request_key/principal/sensitivity/material."""
        op = act["op"]
        c, stratum, kind, bridge_id, service = OPS[op]
        if op == "genero.review" and act.get("verdict") == "refuse": c = 11  # DISPUTE
        principal = act.get("principal") or self.principal
        sensitivity = act.get("sensitivity") or "private"
        material_bytes = act.pop("_material", b"") or b""
        material = None
        if material_bytes and (sensitivity == "private"
                               or len(material_bytes) > MAX_INLINE_BYTES):
            material = {"digest": self.writer.cas.put(material_bytes),
                        "media_type": "text/plain;charset=utf-8",
                        "bytes": len(material_bytes)}
        cites = [act[k].removeprefix("sha256:")
                 for k in ("source_digest", "publication_digest",
                           "genero_digest", "route_digest") if act.get(k)]
        m_value = (material["digest"] if material else
                   act.get("external_id") or act.get("lane")
                   or act.get("reason") or op)
        bucket = "genero"
        envelope_act = {
            "kind": "act", "c": c, "phase": "instant",
            "stratum": stratum, "s": principal, "o": self.board,
            "k": kind, "m": ({"type": "void"} if c == 124 else {"type": "text", "value": str(m_value)}),
            "cites": cites,
            "data": {"kernel": {},
                     "bridge": {bucket: {k: v for k, v in act.items()
                                         if k != "sensitivity"}},
                     "provenance": {"source": service}}}
        if stratum == "reported":
            envelope_act["src"] = f"assemble-{service}"
        env = self._envelope(principal, act["request_key"], bridge_id,
                             service, sensitivity, envelope_act, material)
        receipt = self._submit(env)
        return receipt["act_digest"]


    def append_facets(self, target_digest, facets, principal, request_key):
        """Facet assertion acts: NOTE c74 kind facet-assertion,
        subject s = target capture digest, citing that same digest
        (s=actor refuses 712). Partial honest per facet."""
        out = {}
        for facet, value in facets.items():
            if value is None:
                continue
            act = {"kind": "act", "c": 74, "phase": "instant",
                   "stratum": "reported", "s": target_digest,
                   "o": self.board, "k": "facet-assertion",
                   "m": {"type": "text", "value": f"{facet}={value}"},
                   "src": "facet-assertion",
                   "cites": [target_digest.removeprefix("sha256:")],
                   "data": {"kernel": {"facet_assertion": {
                       "target_digest": target_digest, "facet": facet,
                       "value": value}},
                            "bridge": {},
                            "provenance": {"source": "genero"}}}
            env = self._envelope(principal, f"{request_key}:facet:{facet}",
                                 "bridge/genero-facet/1", "genero",
                                 facets.get("sensitivity") or "private", act)
            try:
                receipt = self._submit(env)
                out[facet] = {"status": "accepted",
                              "act_digest": receipt["act_digest"]}
            except WriterRefused as exc:
                rec = exc.receipt
                out[facet] = {"status": "refused",
                              "code": rec.get("code"),
                              "reason": str(exc)}
            except Exception as exc:
                out[facet] = {"status": "unknown", "reason": str(exc)}
        return out


class _BackendBoard:
    def __init__(self, records, verify_result):
        self._records, self._verify = records, verify_result
    def acts(self):
        return self._records
    def verify(self):
        return self._verify


class _BackendCAS:
    def __init__(self, call):
        self._call = call
    def put(self, data):
        return self._call("/api/writer/cas/put",
                          {"text": data.decode()})["digest"]
    def get(self, digest):
        return (self._call("/api/writer/cas/read",
                           {"digest": digest}).get("text") or "").encode()


class BackendWriter:
    """Writer seam over backend callable(path, body)->dict, matching
    Stream Writer HTTP routes. No Stream code imported."""
    def __init__(self, call, board="babb-work"):
        self._call, self._board, self.cas = call, board, _BackendCAS(call)
    def submit(self, envelope):
        return self._call("/api/writer/submit", envelope)
    def board(self, name=None):
        name = name or self._board
        records = self._call("/api/writer/board", {"board": name}).get("records", [])
        verify = self._call("/api/writer/verify", {"board": name})
        return _BackendBoard(records, verify)
