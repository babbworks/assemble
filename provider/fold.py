"""Folds over the Writer's `export-assemble` journal.

The Stream log is the authority. This module reads one board's journal
(the Assemble frame form: canonical act bytes plus envelope context) and
derives dispatch / return / review / join state. Nothing here is stored;
delete every cache and the fold rebuilds from the log.

Only acts that carry this vertical's bridge id AND the right shape AND
the right principal are recognised. The kernel accepts reported acts
from anyone, so anything else that merely looks similar is listed under
`ignored` with a reason and never counted.
"""
import base64
import hashlib
import json
import re

CAPTURE_BRIDGES = {"bridge/questions-capture/1": "question",
                   "bridge/logger-capture/1": "log-note"}
B_ASSIGN = "bridge/dispatch-assign/1"
B_RETURN = "bridge/returns-submit/1"
B_ACCEPT = "bridge/review-accept/1"
B_REFUSE = "bridge/review-refuse/1"
B_JOIN = "bridge/review-join/1"
C_ASSIGN, C_NOTE, C_GRADE, C_DISPUTE, C_ATTEST, C_JOURNAL = (
    124, 74, 42, 11, 10, 66)
DIGEST_RE = re.compile(r"^sha256:[0-9a-f]{64}$")
FACETS = ("topic", "service", "sensitivity")


class JournalError(ValueError):
    pass


def typed(digest):
    return "sha256:" + digest.removeprefix("sha256:")


def parse_journal(text):
    """Verify COMMIT markers, sequence and act digests; return records."""
    data = text.encode() if isinstance(text, str) else text
    if data and not data.endswith(b"\n"):
        raise JournalError("journal has an uncommitted or damaged tail")
    records = []
    for number, line in enumerate(data.splitlines()):
        try:
            body, marker, commit = line.rsplit(b"\t", 2)
        except ValueError:
            raise JournalError(f"malformed frame at sequence {number}")
        if marker != b"COMMIT" or \
                hashlib.sha256(body).hexdigest().encode() != commit:
            raise JournalError(f"commit marker mismatch at {number}")
        frame = json.loads(body)
        if frame.get("sequence") != number:
            raise JournalError(f"sequence mismatch at {number}")
        canonical = base64.b64decode(frame["act_base64"], validate=True)
        if hashlib.sha256(canonical).hexdigest() != frame["act_digest"]:
            raise JournalError(f"act digest mismatch at {number}")
        records.append({"position": number + 1,
                        "digest": "sha256:" + frame["act_digest"],
                        "act": json.loads(canonical),
                        "env": frame.get("envelope") or {}})
    return records


def _roles(rec):
    return rec["act"].get("roles") or {}


def _cites(rec):
    return [typed(c) for c in rec["act"].get("cites") or []]


def _bridge(rec):
    return (rec["env"].get("bridge") or {}).get("id")


def _m(rec):
    m = _roles(rec).get("m")
    return m if isinstance(m, dict) else {}


def _typed_ok(m, types):
    """m is a typed value of an allowed type with a well-formed value;
    anything else is never folded (the kernel refuses it, but the fold
    does not rely on that)."""
    t, v = m.get("type"), m.get("value")
    if t not in types:
        return False
    if t == "digest":
        return isinstance(v, str) and bool(DIGEST_RE.match(v))
    return t == "text" and isinstance(v, str) and bool(v)


def _auth(rec):
    return "claimed-unverified" if rec["env"].get("identity") \
        else "label-only"


class Board:
    def __init__(self, records):
        self.records = records
        self.by_digest = {r["digest"]: r for r in records}
        self.owner = None
        self.members, self.kinds = set(), set()
        self.captures, self.dispatches, self.returns = {}, {}, {}
        self.reviews, self.joins, self.ignored = {}, {}, []
        self.facets, self.facet_by = {}, {}
        self._fold()

    # -- recognition -------------------------------------------------
    def _ignore(self, rec, reason):
        self.ignored.append({"digest": rec["digest"],
                             "position": rec["position"],
                             "bridge": _bridge(rec), "reason": reason})

    def _fold(self):
        for rec in self.records:
            act, env = rec["act"], rec["env"]
            kind, data = act.get("kind"), act.get("data") or {}
            if kind == "genesis" and self.owner is None:
                self.owner = data.get("owner") or env.get("principal")
                self.kinds |= set((data.get("units") or {}).keys())
            elif kind == "admit" and data.get("member"):
                self.members.add(data["member"])
            elif kind == "define_kind" and data.get("name"):
                self.kinds.add(data["name"])
        for rec in self.records:  # position order: latest predominates
            if rec["act"].get("kind") != "act":
                continue
            bridge, c = _bridge(rec), rec["act"].get("c")
            if bridge in CAPTURE_BRIDGES:
                self._capture(rec, bridge)
            elif bridge == B_ASSIGN:
                self._assign(rec, c)
            elif bridge == B_RETURN:
                self._return(rec, c)
            elif bridge in (B_ACCEPT, B_REFUSE):
                self._review(rec, c, bridge)
            elif bridge == B_JOIN:
                self._join(rec, c)
        for rec in self.records:
            fa = (rec["act"].get("data") or {}).get("facet_assertion")
            if isinstance(fa, dict):
                self._facet(rec, fa)

    def _capture(self, rec, bridge):
        m = _m(rec)
        if rec["act"].get("c") not in (C_JOURNAL, C_NOTE) or \
                not _typed_ok(m, ("text", "digest")):
            return self._ignore(rec, "capture shape")
        self.captures[rec["digest"]] = {
            "digest": rec["digest"], "position": rec["position"],
            "kind": CAPTURE_BRIDGES[bridge],
            "text": m["value"] if m["type"] == "text" and not
                    DIGEST_RE.match(m["value"]) else None,
            "material": m["value"] if m["type"] == "digest" or
                    (m["type"] == "text" and
                     DIGEST_RE.match(m["value"])) else None}

    def _assign(self, rec, c):
        r, cites, env = _roles(rec), _cites(rec), rec["env"]
        if c != C_ASSIGN or r.get("k") != "dispatch" or \
                rec["act"].get("stratum") != "reported":
            return self._ignore(rec, "dispatch shape")
        if env.get("principal") != self.owner:
            return self._ignore(rec, "assigner is not the board owner")
        if r.get("for") not in self.members:
            return self._ignore(rec, "agent is not a board member")
        if len(cites) != 1 or cites[0] not in self.captures:
            return self._ignore(rec, "does not cite a recorded capture")
        self.dispatches[rec["digest"]] = {
            "digest": rec["digest"], "position": rec["position"],
            "agent": r["for"], "capture": cites[0],
            "principal": env.get("principal"),
            "request_key": env.get("request_key"),
            "authentication": _auth(rec)}

    def _return(self, rec, c):
        r, cites, env = _roles(rec), _cites(rec), rec["env"]
        m = _m(rec)
        if c != C_NOTE or r.get("k") != "return" or \
                rec["act"].get("stratum") != "reported" or \
                not _typed_ok(m, ("text", "digest")):
            return self._ignore(rec, "return shape")
        d = self.dispatches.get(cites[0]) if len(cites) == 1 else None
        if d is None:
            return self._ignore(rec, "does not cite a recorded dispatch")
        if env.get("principal") != d["agent"] or r.get("s") != d["agent"]:
            return self._ignore(rec, "wrong agent for this dispatch")
        self.returns[rec["digest"]] = {
            "digest": rec["digest"], "position": rec["position"],
            "dispatch": d["digest"], "agent": d["agent"],
            "text": m["value"] if m["type"] == "text" and not
                    DIGEST_RE.match(m["value"]) else None,
            "material": m["value"] if m["type"] == "digest" or
                    (m["type"] == "text" and
                     DIGEST_RE.match(m["value"])) else None,
            "principal": env.get("principal"),
            "request_key": env.get("request_key"),
            "authentication": _auth(rec)}

    def _review(self, rec, c, bridge):
        env, m, cites = rec["env"], _m(rec), _cites(rec)
        want = C_GRADE if bridge == B_ACCEPT else C_DISPUTE
        if c != want or _roles(rec).get("k") != "review" or \
                rec["act"].get("stratum") != "enacted" or \
                not _typed_ok(m, ("text",)):
            return self._ignore(rec, "review shape")
        if env.get("principal") != self.owner:
            return self._ignore(rec, "reviewer is not the board owner")
        if len(cites) != 1 or cites[0] not in self.returns:
            return self._ignore(rec, "does not cite a recorded return")
        self.reviews[rec["digest"]] = {
            "digest": rec["digest"], "position": rec["position"],
            "return": cites[0],
            "verdict": "accept" if bridge == B_ACCEPT else "refuse",
            "reason": m["value"], "request_key": env.get("request_key")}

    def _join(self, rec, c):
        env, m, cites = rec["env"], _m(rec), _cites(rec)
        if c != C_ATTEST or _roles(rec).get("k") != "join" or \
                rec["act"].get("stratum") != "enacted" or \
                not _typed_ok(m, ("text",)) or len(cites) != 2:
            return self._ignore(rec, "join shape")
        if env.get("principal") != self.owner:
            return self._ignore(rec, "joiner is not the board owner")
        ret, rev = cites
        review = self.reviews.get(rev)
        if ret not in self.returns or review is None or \
                review["return"] != ret or review["verdict"] != "accept":
            return self._ignore(
                rec, "does not cite a return and its accept review")
        self.joins.setdefault(ret, {
            "digest": rec["digest"], "position": rec["position"],
            "return": ret, "review": rev, "reason": m["value"],
            "request_key": env.get("request_key")})

    def _facet(self, rec, fa):
        act = rec["act"]
        if act.get("c") != C_NOTE or act.get("stratum") != "reported" or \
                _roles(rec).get("k") != "facet-assertion":
            return self._ignore(rec, "facet assertion shape")
        target, facet, value = (fa.get("target_digest"), fa.get("facet"),
                                fa.get("value"))
        if not (isinstance(target, str) and isinstance(facet, str)
                and isinstance(value, str)) or facet not in FACETS or \
                _cites(rec) != [target]:
            return self._ignore(rec, "facet assertion shape")
        item = (self.dispatches.get(target) or self.returns.get(target)
                or self.reviews.get(target)
                or self.joins_by_digest().get(target))
        if item is None:
            return  # facet on something this fold does not track
        asserter = rec["env"].get("principal")
        target_principal = item.get("principal") or self.owner
        if asserter not in (self.owner, target_principal):
            return self._ignore(rec, "facet asserted by a third party")
        held = self.facet_by.setdefault(target, {})
        if held.get(facet) == self.owner and asserter != self.owner:
            return self._ignore(rec, "non-owner cannot override the "
                                     "owner's facet value")
        held[facet] = asserter
        self.facets.setdefault(target, {})[facet] = value

    def joins_by_digest(self):
        return {j["digest"]: j for j in self.joins.values()}

    # -- derived views -----------------------------------------------
    def latest_return(self, dispatch_digest):
        rets = [r for r in self.returns.values()
                if r["dispatch"] == dispatch_digest]
        return max(rets, key=lambda r: r["position"]) if rets else None

    def latest_review(self, return_digest):
        revs = [r for r in self.reviews.values()
                if r["return"] == return_digest]
        return max(revs, key=lambda r: r["position"]) if revs else None

    def return_status(self, ret):
        if ret["digest"] in self.joins:
            return "joined"
        rev = self.latest_review(ret["digest"])
        if rev is None:
            return "returned"
        return "accepted" if rev["verdict"] == "accept" else "refused"

    def dispatch_status(self, d):
        ret = self.latest_return(d["digest"])
        return "assigned" if ret is None else self.return_status(ret)

    def view_capture(self, digest, cas=None):
        cap = self.captures.get(digest)
        if cap is None:
            return {"digest": digest, "state": "not-a-recorded-capture"}
        out = dict(cap)
        if cap["material"]:
            out["material_state"], out["text"] = _material(
                cap["material"], cas)
        return out

    def view_dispatch(self, d, cas=None):
        ret = self.latest_return(d["digest"])
        n = sum(1 for r in self.returns.values()
                if r["dispatch"] == d["digest"])
        return {**d, "board_owner": self.owner,
                "status": self.dispatch_status(d),
                "capture": self.view_capture(d["capture"], cas),
                "returns": n,
                "latest_return": ret["digest"] if ret else None,
                "facets": self.facets.get(d["digest"], {})}

    def view_return(self, ret, cas=None):
        rev = self.latest_review(ret["digest"])
        out = {**ret, "status": self.return_status(ret),
               "latest_for_dispatch":
                   (self.latest_return(ret["dispatch"]) or {}).get(
                       "digest") == ret["digest"],
               "review": rev,
               "reviews": sum(1 for r in self.reviews.values()
                              if r["return"] == ret["digest"]),
               "join": self.joins.get(ret["digest"]),
               "facets": self.facets.get(ret["digest"], {})}
        if ret["material"]:
            out["material_state"], out["text"] = _material(
                ret["material"], cas)
        return out


def _material(digest, cas):
    """(state, text). Total: a bad store entry degrades to a state,
    never raises into a list."""
    if cas is None:
        return "unchecked", None
    try:
        state = cas.status(digest)
        if state != "present-verified":
            return state, None
        return state, cas.get(digest).decode()
    except (ValueError, OSError):  # UnicodeDecodeError is a ValueError
        return "unreadable", None


def load(journal_text):
    return Board(parse_journal(journal_text))
