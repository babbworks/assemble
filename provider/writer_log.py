"""Real Writer adapter for Publishing/Filing and Genero.

Union writer log: Publishing/Filing and Genero ops/kinds/buckets/
cites all live here; neither service may overwrite the other.
Service acts bind their effective sensitivity in the bridge bucket.

Implements the service log seam (has/append/acts) over a real Stream
Writer: every publish/retract/file/move and genero act is an envelope
judged by the gen-spec-2 kernel, appended to the board log,
chain-verifiable. The Writer object is injected (in-process here;
Assemble backend HTTP callable at landing) -- this module imports no
Stream code.

Coordinates (Verb Table v1, spec Appendix B; traps rejected by name):
- publishing.publish: ATTEST c10 enacted, kind `publication`, citing
  source digest. Enacted twin of NOTE c74 (is-relation), section 6.2
  promotion of reported material. Rejected: SHARE c68 (may-relation,
  grants authority -- publishing grants nothing), SEND c79
  (to-relation, book quantity), RELEASE c9 (in-relation, membership).
  ATTEST is also join's coordinate; kind + bridge distinguish.
- publishing.retract: DISPUTE c11 enacted, kind `publication`, citing
  publication. Rejected: RETRACT c19 is secondary-reachable only
  (direct initiation refuses 600); WITHDRAW c75 reported would not
  cross.
- filing.file / filing.move: NOTE c74 reported, kind `filing`, citing
  source / prior filing. Rejected: SAVE c87 secondary + to-relation;
  SUPERSEDE c3 enacted overclaims (filing is record, not fact).
- genero.*: route ASSIGN c124 reported, github_event/return/accept
  NOTE c74 reported, review GRADE c42 / DISPUTE c11 enacted, join
  ATTEST c10 enacted.
Kinds declared via define_kind c18 under owner grant when absent
(KIND-01, undeclared refuses 712).

Sensitivity fold (privacy rule, fail-closed): classification starts
private. An assertion (source envelope facet, then sensitivity facet
assertions in log order) that would LOWER it (private -> internal ->
public) counts only from an authorized assertor -- board owner
(genesis), source author, a grant holder whose grant explicitly
names a facet/sensitivity action, or an explicitly configured
authorized assertor -- AND only when that record carries verified
identity (identity_verification/authentication status "verified",
written by the Writer after checking a signed Bonjour claim).
Label-only or claimed-unverified assertions never lower, whoever
they label themselves; a principal label is a claim, not proof.
An assertion that RAISES sensitivity (more private) is accepted
from any assertor, verified or not: it can only restrict, never
reveal; worst case it blocks a publish until an authorized verified
assertor re-lowers. Missing classification, or unverified-only
assertions, fold to private. Current board grants name
note/journal/declare/post/issue, not facet/sensitivity, so they do
not by themselves authorize lowering; pass authorized_assertors for
grant holders until the grant vocabulary names the action.
"""
import hashlib
import pathlib
import sys

sys.path.append(str(pathlib.Path(__file__).resolve().parent.parent))
from genero import core  # noqa: E402

OPS = {  # op -> (coordinate, stratum, kind, bridge id, service facet)
    "publishing.publish": (10, "enacted", "publication",
                           "bridge/publishing-publish/1", "publishing"),
    "publishing.retract": (11, "enacted", "publication",
                           "bridge/publishing-retract/1", "publishing"),
    "filing.file": (74, "reported", "filing",
                    "bridge/filing-file/1", "filing"),
    "filing.move": (74, "reported", "filing",
                    "bridge/filing-move/1", "filing"),
    "genero.route": (124, "reported", "route", "bridge/genero-route/1", "genero"),
    "genero.github_event": (74, "reported", "external-event", "bridge/genero-github-event/1", "genero"),
    "genero.return": (74, "reported", "return", "bridge/genero-return/1", "genero"),
    "genero.review": (42, "enacted", "review", "bridge/genero-review/1", "genero"),
    "genero.join": (10, "enacted", "join", "bridge/genero-join/1", "genero"),
    "genero.accept": (74, "reported", "acceptance", "bridge/genero-accept/1", "genero"),
    # tracking.decide: ATTEST c10 enacted kind decision citing subject;
    # decision is recorded promotion, traps ACCEPT c6 book act,
    # DECIDE/APPROVE not verbs, GRADE c42 is review of work not decision.
    "tracking.decide": (10, "enacted", "decision",
                        "bridge/tracking-decide/1", "tracking"),
}
KINDS = ("publication", "filing", "route", "external-event", "return",
         "review", "join", "acceptance", "decision")
# More private = higher. Lowering = moving to a smaller number.
SENSITIVITY_LEVELS = {"public": 0, "internal": 1, "private": 2}
# Grant actions that authorize sensitivity lowering. Deliberately
# explicit: broad note/post grants do not name this authority.
SENSITIVITY_GRANT_ACTIONS = {"facet", "facet-assertion", "sensitivity",
                             "classify", "declassify"}
MAX_INLINE_BYTES = 1024


# the router's bridges, and the states each step may give
ROUTED = {f"bridge/genero-{step}/1": step
          for step in ("route", "sent", "ack", "withdraw")}
ROUTED_STATES = {"sent": ("sent", "unknown", "failed"),
                 "ack": core.ACK_STATES, "withdraw": ("withdrawn",)}

class Conflict(Exception):
    pass


class WriterRefused(Exception):
    def __init__(self, receipt):
        self.receipt = receipt
        super().__init__(receipt.get("reason", "writer refused"))


class WriterLog:
    """Log seam over an injected real Writer (submit/board/cas)."""

    def __init__(self, writer, board="babb-work", principal="morgen",
                 authorized_assertors=None):
        self.writer = writer
        self.board = board
        self.principal = principal
        # Principals (e.g. grant holders) authorized to lower
        # sensitivity when their assertion is identity-verified.
        self.authorized_assertors = set(authorized_assertors or ())
        self.last_receipt = None

    # -- board reads (folds, no stored state) --
    def records(self):
        return self.writer.board(self.board).acts()

    def has(self, digest):
        return any(r.get("act_digest") == digest for r in self.records())

    def verify(self):
        return self.writer.board(self.board).verify()

    # -- sensitivity fold: authorized + verified lowering only --
    @staticmethod
    def _env_act(rec):
        env = rec.get("envelope") or rec.get("env") or {}
        act = env.get("act") or rec.get("act") or {}
        return env, act

    @classmethod
    def _kernel(cls, act):
        data = act.get("data") or {}
        kernel = data.get("kernel")
        return kernel if isinstance(kernel, dict) else data

    @staticmethod
    def _verified(rec, env):
        """True only when the Writer recorded verified identity for
        this record. A present-but-unverified identity claim, or no
        claim at all (label-only), is not verification."""
        for holder in (rec, env):
            for key in ("identity_verification", "authentication"):
                auth = holder.get(key)
                if isinstance(auth, dict) and \
                        auth.get("status") == "verified":
                    return True
        return False

    def _board_owner(self, records):
        for rec in records:
            env, act = self._env_act(rec)
            if act.get("kind") in ("genesis", "initiate"):
                return (self._kernel(act).get("owner")
                        or env.get("principal"))
        return None

    def _grant_holders(self, records):
        """Holders of grants explicitly naming a facet/sensitivity
        action for this board. Grants without an OPEN expiry are not
        counted (expiry/revocation semantics are not in this seam);
        neither are broad note/post grants."""
        holders = set()
        for rec in records:
            env, act = self._env_act(rec)
            if act.get("kind") != "grant":
                continue
            kernel = self._kernel(act)
            actions = kernel.get("actions") or []
            if not SENSITIVITY_GRANT_ACTIONS.intersection(actions):
                continue
            scope = kernel.get("scope") or {}
            if scope.get("boundary") not in (None, "OPEN", self.board):
                continue
            if scope.get("kind") not in (None, "OPEN", "facet-assertion",
                                         "sensitivity"):
                continue
            if kernel.get("expiry", scope.get("expiry", "OPEN")) != "OPEN":
                continue
            holder = kernel.get("holder") or (act.get("roles") or {}).get("for")
            if holder:
                holders.add(holder)
        return holders

    def sensitivity_of(self, digest, authorized_assertors=None):
        """Folded sensitivity of source, fail-closed.

        Returns None only when the source record itself is absent
        (ghost source; the service refuses that separately). A
        present source with no counted classification is "private":
        missing = private, unverified-only = private. Lowering
        assertions count only from an authorized assertor (board
        owner, source author, explicit sensitivity grant holder, or
        authorized_assertors) on an identity-verified record;
        raising assertions count from anyone (restrict-only)."""
        records = self.records()
        source = None
        for rec in records:
            if rec.get("act_digest") == digest or \
                    rec.get("digest") == digest:
                source = rec
                break
        if source is None:
            return None
        env, _act = self._env_act(source)
        authorized = {self._board_owner(records), env.get("principal")}
        authorized |= self._grant_holders(records)
        authorized |= self.authorized_assertors
        authorized |= set(authorized_assertors or ())
        authorized.discard(None)

        level = SENSITIVITY_LEVELS["private"]

        def apply(value, assertor, verified):
            nonlocal level
            if value not in SENSITIVITY_LEVELS:
                return  # undeclared value never changes classification
            new = SENSITIVITY_LEVELS[value]
            if new >= level:
                level = new  # raising: restrict-only, any assertor
            elif verified and assertor in authorized:
                level = new  # lowering: authorized + verified only
            # else: unverified/unauthorized lowering is ignored;
            # the more private classification stands.

        # Baseline: the source envelope's own sensitivity facet is an
        # assertion by the source author, under the same rule.
        apply((env.get("facets") or {}).get("sensitivity"),
              env.get("principal"), self._verified(source, env))
        # Then sensitivity facet assertions in log order.
        for rec in records:
            renv, ract = self._env_act(rec)
            fa = self._kernel(ract).get("facet_assertion") or {}
            if (fa.get("target_digest") == digest
                    and fa.get("facet") == "sensitivity"):
                apply(fa.get("value"), renv.get("principal"),
                      self._verified(rec, renv))
        return next(name for name, n in SENSITIVITY_LEVELS.items()
                    if n == level)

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
        out, records = [], self.records()
        routes = {}  # route digest -> [what it routes, state]
        owner = self._board_owner(records)
        for rec in records:
            act = rec["envelope"]["act"]
            routed = self._routed(rec, act, owner, routes)
            if routed:
                out.append((rec.get("act_digest"), routed))
                continue
            # on the router's bridges, only the owner's older-shaped
            # records may go on to the general reading below
            envelope = rec["envelope"]
            if str((envelope.get("bridge") or {}).get("id")) in ROUTED and (
                    envelope.get("principal") != owner
                    or "genero" in (act.get("data") or {})
                    or "genero" in ((act.get("data") or {}).get("kernel")
                                    or {})):
                continue
            bridge = (act.get("data") or {}).get("bridge") or {}
            recd = None
            for bucket in ("publishing", "filing", "genero", "tracking"):
                if isinstance(bridge.get(bucket), dict) and \
                        bridge[bucket].get("op"):
                    recd = bridge[bucket]
                    break
            # an op counts only when written through its own bridge
            entry = OPS.get(str(recd.get("op"))) if recd else None
            written = (rec["envelope"].get("bridge") or {}).get("id")
            if entry is not None and written == entry[3]:
                sens = recd.get("sensitivity") or (
                    rec["envelope"].get("facets") or {}).get("sensitivity")
                out.append((rec.get("act_digest"),
                            {**recd, "sensitivity": sens,
                             "position": rec.get("position")}))
        return out

    @staticmethod
    def _routed(rec, act, owner, routes):
        """One of the router's records, shaped as tracking reads them. It
        counts on the router's own terms: written by the board owner, whole,
        and a step its route can take."""
        env = rec["envelope"]
        step = ROUTED.get(str((env.get("bridge") or {}).get("id")))
        data = act.get("data")
        if step is None or env.get("principal") != owner \
                or act.get("kind") != "act" or not isinstance(data, dict):
            return None
        record = data.get("genero")
        if record is None and isinstance(data.get("kernel"), dict):
            record = data["kernel"].get("genero")
        if not isinstance(record, dict):
            return None
        digest = rec.get("act_digest")
        if step == "route":
            item = record.get("item") or digest
            if not isinstance(item, str):
                return None
            routes[digest], event = [item, "routed"], "route"
            found = routes[digest]
        else:
            ident = record.get("route")
            found = routes.get(ident) if isinstance(ident, str) else None
            event = "withdrawn" if step == "withdraw" else record.get("state")
            if found is None or event not in ROUTED_STATES[step] \
                    or not core.step(found[1], event):
                return None
            found[1] = event
        return {"op": f"genero.{event}", "subject_digest": found[0],
                "sensitivity": (env.get("facets") or {}).get("sensitivity"),
                "position": rec.get("position")}

    # -- kind declaration --
    def declared_kinds(self):
        kinds = set()
        for rec in self.records():
            act = rec["envelope"]["act"]
            kernel = (act.get("data") or {}).get("kernel") or {}
            if act.get("kind") in ("genesis", "initiate"):
                kinds |= set((kernel.get("units") or {}).keys())
            if act.get("kind") == "define_kind" and kernel.get("name"):
                kinds.add(kernel["name"])
        return kinds

    def ensure_kinds(self, principal=None, kinds=None):
        """Declare missing kinds (default: all service kinds; pass
        kinds=(...) to declare only one service's)."""
        principal = principal or self.principal
        receipts = []
        for kind in (kinds or KINDS):
            if kind in self.declared_kinds():
                continue
            service = ("publishing" if kind in ("publication", "filing")
                       else "tracking" if kind == "decision" else "genero")
            env = self._envelope(
                principal, f"{service}-declare-{kind}",
                f"bridge/{service}-declare/1", service, "internal",
                {"kind": "define_kind", "c": 18,
                 "data": {"kernel": {"name": kind, "unit": "assertion",
                                     "axes": None},
                          "bridge": {},
                          "provenance": {"source": service}}})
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
        # Fresh-instance idempotency: Writer same-act identity may
        # return prior receipt for changed bridge data (title etc);
        # service act dict is authority for conflict here.
        for digest, prior in self.acts():
            if prior.get("op") == op and \
                    prior.get("request_key") == act.get("request_key") and \
                    prior.get("principal") == act.get("principal"):
                comparable = {k: v for k, v in act.items()
                              if not k.startswith("_") and k != "sensitivity"}
                prior_c = {k: prior.get(k) for k in comparable}
                if comparable != prior_c:
                    raise Conflict(
                        "request_key reused with changed payload")
                self.last_receipt = {"status": "accepted",
                                     "act_digest": digest,
                                     "position": prior.get("position"),
                                     "request_key": act.get("request_key")}
                return digest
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
                           "filing_digest", "genero_digest",
                           "route_digest", "subject_digest") if act.get(k)]
        m_value = (material["digest"] if material else
                   act.get("external_id") or act.get("collection")
                   or act.get("lane") or act.get("reason") or op)
        bucket = service
        envelope_act = {
            "kind": "act", "c": c, "phase": "instant",
            "stratum": stratum, "s": principal, "o": self.board,
            "k": kind, "m": ({"type": "void"} if c == 124 else {"type": "text", "value": str(m_value)}),
            "cites": cites,
            "data": {"kernel": {},
                     # Bucket binds full service act incl sensitivity:
                     # folds/idempotency see bound classification.
                     "bridge": {bucket: dict(act)},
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
        (s=actor refuses 712). Partial honest per facet. These acts
        are label-only (no signed identity in this seam), so a
        sensitivity facet written here can raise classification but
        never lower it; lowering needs a verified assertion."""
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
            except Exception as exc:
                rec = getattr(exc, "receipt", None) or {}
                out[facet] = {"status": "refused",
                              "code": rec.get("code"),
                              "reason": str(exc)}
        return out


class _BackendBoard:
    def __init__(self, records, verify_result):
        self._records, self._verify = records, verify_result
    def acts(self):
        return self._records
    def verify(self):
        return self._verify


class _BackendCAS:
    def __init__(self, call, viewer_envelope=None):
        self._call = call
        self.viewer_envelope = viewer_envelope
    def put(self, data):
        return self._call("/api/writer/cas/put",
                          {"text": data.decode()})["digest"]
    def get(self, digest):
        body = {"digest": digest}
        if self.viewer_envelope is not None:
            body["viewer_envelope"] = self.viewer_envelope
        return (self._call("/api/writer/cas/read", body)
                .get("text") or "").encode()


class BackendWriter:
    """Writer seam over backend callable(path, body)->dict, matching
    Stream Writer HTTP routes. No Stream code imported. Private
    board export/CAS read need caller viewer_envelope (owner signed);
    pass it through, never fabricate."""
    def __init__(self, call, board="babb-work", viewer_envelope=None):
        self._call, self._board = call, board
        self.viewer_envelope = viewer_envelope
        self.cas = _BackendCAS(call, viewer_envelope)
    def submit(self, envelope):
        reply = self._call("/api/writer/submit", {"envelope": envelope})
        if isinstance(reply, dict) and "_http_status" in reply:
            raise ValueError(reply.get("error", "backend refused"))
        return reply
    def board(self, name=None):
        import base64, json as _json
        name = name or self._board
        body = {"board": name}
        if self.viewer_envelope is not None:
            body["viewer_envelope"] = self.viewer_envelope
        reply = self._call("/api/writer/export-assemble", body)
        if isinstance(reply, dict) and "_http_status" in reply:
            raise ValueError(reply.get("error", "backend refused export"))
        records = []
        # only a line feed ends a frame; a record may hold U+2028 and friends
        for line in filter(None, (reply.get("acts_log") or "").split("\n")):
            frame = _json.loads(line.rsplit("\t", 2)[0])
            canonical = base64.b64decode(frame["act_base64"])
            act = _json.loads(canonical)
            env = dict(frame.get("envelope") or {})
            # Canonical act carries roles/data; reconstruct envelope
            # act shape WriterLog folds expect.
            roles = act.get("roles") or {}
            env["act"] = {"kind": act.get("kind"), "c": act.get("c"),
                          "phase": act.get("phase"),
                          "stratum": act.get("stratum"),
                          **roles, "cites": act.get("cites") or [],
                          "data": act.get("data") or {}}
            records.append({"position": frame["sequence"] + 1,
                            "act_digest": "sha256:" + frame["act_digest"],
                            "envelope": env,
                            "identity_verification":
                                frame.get("identity_verification")})
        verify = self._call("/api/writer/verify", {"board": name})
        return _BackendBoard(records, verify)
