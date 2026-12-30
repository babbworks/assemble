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

import cocause
from backend import BackendUnavailable, CasHttpError

CAPTURE_BRIDGES = {"bridge/questions-capture/1": "question",
                   "bridge/logger-capture/1": "log-note"}
B_ASSIGN = "bridge/dispatch-assign/1"
B_RETURN = "bridge/returns-submit/1"
B_ACCEPT = "bridge/review-accept/1"
B_REFUSE = "bridge/review-refuse/1"
B_JOIN = "bridge/review-join/2"
B_JOIN_V1 = "bridge/review-join/1"  # first slice: cites [return, review]
C_ASSIGN, C_NOTE, C_GRADE, C_DISPUTE, C_ATTEST, C_JOURNAL = (
    124, 74, 42, 11, 10, 66)
DIGEST_RE = re.compile(r"^sha256:[0-9a-f]{64}$")
FACETS = ("topic", "service", "sensitivity")


class JournalError(ValueError):
    pass


def typed(digest):
    return "sha256:" + digest.removeprefix("sha256:")


def parse_journal(text, start=0):
    """Verify COMMIT markers, sequence and act digests; return records.
    start is the sequence of the first line."""
    data = text.encode() if isinstance(text, str) else text
    if data and not data.endswith(b"\n"):
        raise JournalError("journal has an uncommitted or damaged tail")
    records = []
    for number, line in enumerate(data.splitlines(), start):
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
        self.cocause = {}  # return digest -> dispatch it was joined under
        self.later_v1 = {}  # return digest -> its own later v1 join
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
            elif bridge in (B_JOIN, B_JOIN_V1):
                self._join(rec, c, bridge)
        for rec in self.records:
            fa = (rec["act"].get("data") or {}).get("facet_assertion")
            if isinstance(fa, dict):
                self._facet(rec, fa)

    def _capture(self, rec, bridge):
        m = _m(rec)
        if rec["act"].get("c") not in (C_JOURNAL, C_NOTE) or \
                not _typed_ok(m, ("text", "digest")):
            return self._ignore(rec, "capture shape")
        mats = [x.get("digest") for x in rec["env"].get("material") or []
                if isinstance(x, dict)]
        in_cas = m["type"] == "digest" or m["value"] in mats
        self.captures[rec["digest"]] = {
            "digest": rec["digest"], "position": rec["position"],
            "kind": CAPTURE_BRIDGES[bridge],
            "text": m["value"] if m["type"] == "text" and not
                    DIGEST_RE.match(m["value"]) and not in_cas else None,
            "material": m["value"] if m["type"] == "digest" or in_cas or
                    (m["type"] == "text" and
                     DIGEST_RE.match(m["value"])) else None}

    def _assign(self, rec, c):
        r, cites, env = _roles(rec), _cites(rec), rec["env"]
        data = rec["act"].get("data") or {}
        if c != C_ASSIGN or r.get("k") != "dispatch" or \
                rec["act"].get("stratum") != "reported" or \
                set(data) - {"predicate"}:
            return self._ignore(rec, "dispatch shape")
        if env.get("principal") != self.owner:
            return self._ignore(rec, "assigner is not the board owner")
        if r.get("for") not in self.members:
            return self._ignore(rec, "agent is not a board member")
        if len(cites) != 1 or cites[0] not in self.captures:
            return self._ignore(rec, "does not cite a recorded capture")
        explicit = "predicate" in data
        if explicit:
            problems = cocause.validate(data["predicate"], self.owner,
                                        self.members)
            if problems:
                return self._ignore(
                    rec, "predicate invalid: " + problems[0]["path"] + " "
                    + problems[0]["reason"])
            pred = data["predicate"]
            if r["for"] not in {a for s_ in pred["roles"].values()
                                for a in s_["agents"]}:
                return self._ignore(rec, "lead agent is in no role")
        else:
            pred = cocause.implicit(r["for"])
        self.dispatches[rec["digest"]] = {
            "digest": rec["digest"], "position": rec["position"],
            "agent": r["for"], "capture": cites[0],
            "predicate": pred, "implicit": not explicit,
            "principal": env.get("principal"),
            "request_key": env.get("request_key"),
            "authentication": _auth(rec), "rival_joins": []}

    def _return(self, rec, c):
        r, cites, env = _roles(rec), _cites(rec), rec["env"]
        m, data = _m(rec), rec["act"].get("data") or {}
        if c != C_NOTE or r.get("k") != "return" or \
                rec["act"].get("stratum") != "reported" or \
                not _typed_ok(m, ("text", "digest")) or \
                not (data == {} or (set(data) == {"role"}
                                    and isinstance(data["role"], str))):
            return self._ignore(rec, "return shape")
        d = self.dispatches.get(cites[0]) if len(cites) == 1 else None
        if d is None:
            return self._ignore(rec, "does not cite a recorded dispatch")
        agent, role = env.get("principal"), data.get("role")
        if r.get("s") != agent:
            return self._ignore(rec, "wrong agent for this dispatch")
        if d["implicit"]:
            if role is not None or agent != d["agent"]:
                return self._ignore(rec, "wrong agent for this dispatch"
                                    if role is None else
                                    "role given for a dispatch with no "
                                    "predicate")
        else:
            spec = d["predicate"]["roles"].get(role)
            if spec is None:
                return self._ignore(rec, "wrong role for this predicate")
            if agent not in spec["agents"]:
                return self._ignore(rec, "wrong agent for this role")
        self.returns[rec["digest"]] = {
            "digest": rec["digest"], "position": rec["position"],
            "dispatch": d["digest"], "agent": agent, "role": role,
            "late": d["digest"] in self.joins,
            "text": m["value"] if m["type"] == "text" and not
                    DIGEST_RE.match(m["value"]) else None,
            "material": m["value"] if m["type"] == "digest" or
                    (m["type"] == "text" and
                     DIGEST_RE.match(m["value"])) else None,
            "principal": agent, "request_key": env.get("request_key"),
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

    def _join(self, rec, c, bridge=B_JOIN):
        env, m, cites = rec["env"], _m(rec), _cites(rec)
        if bridge == B_JOIN_V1:
            return self._join_v1(rec, c)
        if c != C_ATTEST or _roles(rec).get("k") != "join" or \
                rec["act"].get("stratum") != "enacted" or \
                not _typed_ok(m, ("text",)) or len(cites) < 2 or \
                (rec["act"].get("data") or {}) != {}:
            return self._ignore(rec, "join shape")
        if env.get("principal") != self.owner:
            return self._ignore(rec, "joiner is not the board owner")
        d = self.dispatches.get(cites[0])
        if d is None:
            return self._ignore(rec, "does not cite a recorded dispatch")
        rets = [c_ for c_ in cites[1:] if c_ in self.returns]
        revs = [c_ for c_ in cites[1:] if c_ in self.reviews]
        if len(rets) + len(revs) != len(cites) - 1 or \
                len(set(cites)) != len(cites):
            return self._ignore(rec, "cites something that is not a "
                                "return or review of this dispatch, or "
                                "cites it twice")
        if any(self.returns[x]["dispatch"] != d["digest"] for x in rets):
            return self._ignore(rec, "returns from a different dispatch")
        reason = self._cocause_problem(d, rets, revs)
        if reason:
            return self._ignore(rec, reason)
        if d["digest"] in self.joins:
            d["rival_joins"].append(rec["digest"])
            return self._ignore(rec, "rival join: dispatch already joined "
                                "by " + self.joins[d["digest"]]["digest"])
        self.joins[d["digest"]] = {
            "digest": rec["digest"], "position": rec["position"],
            "dispatch": d["digest"], "returns": rets, "reviews": revs,
            "reason": m["value"], "request_key": env.get("request_key"),
            "principal": env.get("principal")}
        for x in rets:
            self.cocause[x] = d["digest"]

    def _join_v1(self, rec, c):
        """A first-slice join, [return, accept review], judged by the rule
        it was written under: it joins that return whether or not it is the
        latest, and one dispatch may hold several."""
        env, m, cites = rec["env"], _m(rec), _cites(rec)
        if c != C_ATTEST or _roles(rec).get("k") != "join" or \
                rec["act"].get("stratum") != "enacted" or \
                not _typed_ok(m, ("text",)) or len(cites) != 2:
            return self._ignore(rec, "join v1 shape")
        if env.get("principal") != self.owner:
            return self._ignore(rec, "joiner is not the board owner")
        ret, rev = cites
        review = self.reviews.get(rev)
        if ret not in self.returns or review is None or \
                review["return"] != ret or review["verdict"] != "accept":
            return self._ignore(rec, "join v1 does not cite a recognised "
                                "return and its accept review")
        if ret in self.cocause:
            return  # already joined: the first join stands
        if self.latest_review(ret)["digest"] != rev:
            return self._ignore(rec, "join v1 cites a superseded accept")
        d = self.returns[ret]["dispatch"]
        if not self.dispatches[d]["implicit"]:
            return self._ignore(rec, "join v1 cannot join a dispatch with "
                                "a declared predicate")
        join = {"digest": rec["digest"], "position": rec["position"],
                "dispatch": d, "returns": [ret], "reviews": [rev],
                "reason": m["value"], "request_key": env.get("request_key"),
                "principal": env.get("principal")}
        if d in self.joins:
            self.later_v1[ret] = join
        else:
            self.joins[d] = join
        self.cocause[ret] = d

    def cocause_problem(self, d, rets, revs):
        """Public: why this cited set cannot be joined now, else None."""
        return self._cocause_problem(d, rets, revs)

    def _cocause_problem(self, d, rets, revs):
        pred, accepted = d["predicate"], d["predicate"].get(
            "counts", "accepted") == "accepted"
        pairs = [(self.returns[x]["role"] or cocause.IMPLICIT_ROLE,
                  self.returns[x]["agent"]) for x in rets]
        if len(set(pairs)) != len(pairs):
            return "two returns for one role and agent"
        for x in rets:
            if self.latest_counting(d["digest"], x) != x:
                return "return is not the latest for its role and agent"
        if accepted:
            if len(revs) != len(rets):
                return "an accept review is required for each return"
            for x, v in zip(rets, revs):
                rv = self.reviews[v]
                latest = self.latest_review(x)
                if rv["return"] != x or latest is None or \
                        latest["digest"] != v or rv["verdict"] != "accept":
                    return "review is not that return's latest accept"
        elif revs:
            return "predicate counts returns, but reviews are cited"
        sf = cocause.satisfy(pred, [
            {"role": self.returns[x]["role"] or cocause.IMPLICIT_ROLE,
             "agent": self.returns[x]["agent"],
             "review": "accept" if accepted else None} for x in rets])
        return None if sf is None else \
            "predicate unsatisfied by cited set: " + cocause.render(sf)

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
        return {j["digest"]: j for j in
                [*self.joins.values(), *self.later_v1.values()]}

    # -- derived views -----------------------------------------------
    def dispatch_returns(self, dispatch_digest):
        return sorted((r for r in self.returns.values()
                       if r["dispatch"] == dispatch_digest),
                      key=lambda r: r["position"])

    def latest_counting(self, dispatch_digest, return_digest):
        """Digest of the latest return for this return's (role, agent)."""
        me = self.returns[return_digest]
        mine = [r for r in self.dispatch_returns(dispatch_digest)
                if (r["role"], r["agent"]) == (me["role"], me["agent"])]
        return mine[-1]["digest"] if mine else None

    def latest_review(self, return_digest):
        revs = [r for r in self.reviews.values()
                if r["return"] == return_digest]
        return max(revs, key=lambda r: r["position"]) if revs else None

    def evaluate_dispatch(self, d):
        """(satisfied, shortfall, counted digests) over everything
        returned so far, as the log stands now."""
        rets = self.dispatch_returns(d["digest"])
        inputs = []
        for r in rets:
            rv = self.latest_review(r["digest"])
            inputs.append({"role": r["role"] or cocause.IMPLICIT_ROLE,
                           "agent": r["agent"],
                           "review": rv["verdict"] if rv else None})
        sf = cocause.satisfy(d["predicate"], inputs)
        counted = []
        for r in rets:
            if self.latest_counting(d["digest"], r["digest"]) == r["digest"]:
                counted.append(r["digest"])
        return sf is None, sf, counted

    def return_status(self, ret):
        if ret["digest"] in self.cocause:
            return "joined"
        if ret["late"]:
            return "late"
        rev = self.latest_review(ret["digest"])
        if rev is None:
            return "returned"
        return "accepted" if rev["verdict"] == "accept" else "refused"

    def dispatch_status(self, d):
        if d["digest"] in self.joins:
            return "joined"
        if not self.dispatch_returns(d["digest"]):
            return "assigned"
        return "satisfied" if self.evaluate_dispatch(d)[0] else "returned"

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
        ok, sf, counted = self.evaluate_dispatch(d)
        rets = self.dispatch_returns(d["digest"])
        join = self.joins.get(d["digest"])
        return {**d, "board_owner": self.owner,
                "status": self.dispatch_status(d),
                "satisfied": ok, "shortfall": sf, "counted": counted,
                "join": join,
                "capture": self.view_capture(d["capture"], cas),
                "returns": len(rets),
                "latest_return": rets[-1]["digest"] if rets else None,
                "facets": self.facets.get(d["digest"], {})}

    def view_return(self, ret, cas=None):
        rev = self.latest_review(ret["digest"])
        d = self.dispatches[ret["dispatch"]]
        counted = self.latest_counting(d["digest"], ret["digest"]) == \
            ret["digest"]
        out = {**ret, "status": self.return_status(ret),
               "counted": counted, "latest_for_dispatch": counted,
               "review": rev,
               "reviews": sum(1 for r in self.reviews.values()
                              if r["return"] == ret["digest"]),
               "join": self.later_v1.get(ret["digest"]) or
               (self.joins.get(ret["dispatch"])
                if ret["digest"] in self.cocause else None),
               "facets": self.facets.get(ret["digest"], {})}
        if ret["material"]:
            out["material_state"], out["text"] = _material(
                ret["material"], cas)
        return out

    def view_review(self, rv):
        ret = self.returns[rv["return"]]
        latest = self.latest_review(rv["return"])
        return {**rv, "dispatch": ret["dispatch"],
                "latest": latest["digest"] == rv["digest"],
                "facets": self.facets.get(rv["digest"], {})}


def _material(digest, cas):
    """(state, text). Total: a bad store entry or an unreachable store
    degrades to a state, never raises into a list."""
    if cas is None:
        return "unchecked", None
    try:
        state, data = cas.read(digest)
        return state, (data.decode() if data is not None else None)
    except BackendUnavailable:
        return "unavailable", None
    except CasHttpError:
        return "refused", None
    except (ValueError, OSError):  # UnicodeDecodeError is a ValueError
        return "unreadable", None


def load(journal_text):
    return Board(parse_journal(journal_text))
